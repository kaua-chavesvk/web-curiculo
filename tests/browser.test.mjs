import { after, before, test } from "node:test";
import assert from "node:assert/strict";
import { createServer } from "node:http";
import { readFile, stat } from "node:fs/promises";
import { resolve, extname, sep } from "node:path";
import { createRequire } from "node:module";
import { chromium } from "playwright-core";
import { HtmlValidate } from "html-validate";

const require = createRequire(import.meta.url);
const pages = [
  "index.html",
  "evidencias.html",
  ...["agendafacil", "processo-seletivo", "equipedesk"].map(
    (slug) => "casos/" + slug + ".html",
  ),
];
const types = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css",
  ".js": "application/javascript",
  ".svg": "image/svg+xml",
  ".webp": "image/webp",
  ".pdf": "application/pdf",
  ".jpg": "image/jpeg",
};
const root = resolve(".");
let server, browser, base;
before(async () => {
  server = createServer(async (req, res) => {
    try {
      const pathname = decodeURIComponent(
        new URL(req.url, "http://localhost").pathname,
      );
      if (!pathname.startsWith("/web-curiculo/")) throw Error();
      let file = resolve(root, pathname.slice("/web-curiculo/".length) || ".");
      if (file !== root && !file.startsWith(root + sep)) throw Error();
      if ((await stat(file)).isDirectory()) file = resolve(file, "index.html");
      const data = await readFile(file);
      res.writeHead(200, {
        "Content-Type": types[extname(file)] || "application/octet-stream",
      });
      res.end(data);
    } catch {
      res.writeHead(404);
      res.end();
    }
  });
  await new Promise((ok) => server.listen(0, "127.0.0.1", ok));
  base = "http://127.0.0.1:" + server.address().port + "/web-curiculo/";
  browser = await chromium.launch({
    executablePath: process.env.CHROME_PATH || undefined,
  });
});
after(async () => {
  await browser?.close();
  server?.closeAllConnections();
  await new Promise((ok) => server.close(ok));
});

test("HTML, local links, fragments, assets and responsive geometry", async () => {
  const page = await browser.newPage();
  const validator = new HtmlValidate({
    extends: ["html-validate:recommended"],
    rules: {
      "no-inline-style": "off",
      "no-trailing-whitespace": "off",
      "void-style": "off",
      "attr-quotes": "off",
      "no-raw-characters": "off",
      "no-implicit-button-type": "off",
      "long-title": "off",
      "wcag/h37": "off",
      "attribute-boolean-style": "off",
    },
  });
  const checked = new Map();
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  for (const lang of ["", "en/"])
    for (const file of pages) {
      const path = lang + file;
      const report = await validator.validateString(
        await readFile(path, "utf8"),
      );
      assert.ok(
        report.valid,
        JSON.stringify(report.results[0]?.messages?.slice(0, 8)),
      );
      await page.goto(base + path);
      const urls = await page
        .locator("a[href],img[src],link[rel=stylesheet],script[src]")
        .evaluateAll((els) => els.map((el) => el.href || el.src));
      for (const value of urls) {
        const url = new URL(value);
        if (!url.href.startsWith(base)) continue;
        const id = decodeURIComponent(url.hash.slice(1));
        url.hash = "";
        if (!checked.has(url.href)) {
          const response = await fetch(url);
          assert.equal(response.status, 200, url.href);
          checked.set(
            url.href,
            response.headers.get("content-type").startsWith("text/html")
              ? await response.text()
              : "",
          );
        }
        if (id)
          assert.ok(checked.get(url.href).includes('id="' + id + '"'), value);
      }
      for (const width of [320, 375, 390, 768, 1024, 1440, 1920]) {
        await page.setViewportSize({ width, height: 900 });
        assert.ok(
          await page.evaluate(
            () => document.documentElement.scrollWidth <= innerWidth,
          ),
          path + " overflow at " + width,
        );
      }
    }
  assert.deepEqual(errors, []);
  await page.close();
});

test("keyboard, language, evidence filter, theme, accessibility and PDF", async () => {
  const page = await browser.newPage({
    viewport: { width: 390, height: 844 },
    reducedMotion: "reduce",
  });
  for (const lang of ["", "en/"]) {
    await page.goto(base + lang);
    await page.keyboard.press("Tab");
    assert.ok(
      await page
        .locator(".skip")
        .evaluate((el) => el === document.activeElement),
    );
    await page.keyboard.press("Enter");
    assert.ok(page.url().endsWith("#main"));
    for (const option of await page
      .locator("#skill option")
      .allTextContents()) {
      await page.selectOption("#skill", option);
      assert.ok(await page.locator(".result:visible").count(), option);
    }
    await page.selectOption("#skill", "PostgreSQL");
    assert.deepEqual(
      await page.locator(".result:visible b").allTextContents(),
      ["AgendaFácil", "Trilha", "EquipeDesk"],
    );
    for (const light of [false, true]) {
      if (
        (await page.locator(".theme").getAttribute("aria-pressed")) !==
        String(light)
      )
        await page.locator(".theme").click();
      await page.addScriptTag({ path: require.resolve("axe-core/axe.min.js") });
      const failures = await page.evaluate(async () =>
        (
          await axe.run(document, {
            runOnly: {
              type: "tag",
              values: ["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"],
            },
          })
        ).violations.map((v) => [v.id, v.nodes[0].target]),
      );
      assert.deepEqual(failures, []);
    }
    const download = page.waitForEvent("download");
    await page.locator("a[download]").click();
    const file = await download;
    assert.match(file.suggestedFilename(), /\.pdf$/);
    const bytes = await readFile(await file.path());
    assert.equal(bytes.subarray(0, 5).toString(), "%PDF-");
    await page.locator(".case-link").first().click();
    const original = page.url();
    await page.locator(".lang").click();
    assert.notEqual(page.url(), original);
    assert.equal(
      await page.locator("html").getAttribute("lang"),
      lang ? "pt-BR" : "en",
    );
    await page.locator(".lang").click();
    assert.equal(page.url(), original);
  }
  await page.close();
});
