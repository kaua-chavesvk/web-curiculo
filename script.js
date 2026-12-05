const themeButton = document.querySelector(".theme");
function applyTheme(light) {
  document.documentElement.dataset.theme = light ? "light" : "dark";
  themeButton.setAttribute("aria-pressed", String(light));
}
let light = false;
try {
  light = localStorage.getItem("portfolio-theme") === "light";
} catch {}
applyTheme(light);
themeButton.hidden = false;
themeButton.addEventListener("click", () => {
  const next = document.documentElement.dataset.theme !== "light";
  applyTheme(next);
  try {
    localStorage.setItem("portfolio-theme", next ? "light" : "dark");
  } catch {}
});
const skill = document.querySelector("#skill");
if (skill) {
  const rows = document.querySelectorAll("[data-skills]");
  function filterEvidence() {
    for (const row of rows)
      row.hidden = !row.dataset.skills.split("|").includes(skill.value);
  }
  skill.addEventListener("change", filterEvidence);
  filterEvidence();
}
const languageLink = document.querySelector(".lang");
if (languageLink && location.hash) languageLink.hash = location.hash;
