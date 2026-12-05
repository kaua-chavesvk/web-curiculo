"""Generate the bilingual static site, evidence matrix and ATS résumés."""

import json
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from markupsafe import Markup

from resume import write_pdf

ROOT = Path(__file__).resolve().parents[1]
ENV = Environment(
    loader=FileSystemLoader(ROOT / "templates"),
    autoescape=select_autoescape(("html", "svg")),
    undefined=StrictUndefined,
    trim_blocks=True,
    lstrip_blocks=True,
)


def read(name):
    return json.loads(
        (ROOT / "data" / (name + ".json")).read_text(encoding="utf-8-sig")
    )


def save(path, text):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


PROFILE, PROJECTS, ACTIVITY = read("profile"), read("projects"), read("activity")
GITHUB = "https://github.com/" + PROFILE["owner"]
SLUGS = [p["repo"] for p in PROJECTS[:3]]


def source(project, evidence):
    return f"{GITHUB}/{project['repo']}/blob/{project['revision']}/{quote(evidence['path'], safe='/')}"


def icon(name):
    # Only trusted, versioned SVG fragments enter the template.
    return Markup(
        f'<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


ICONS = read("icons")
LABELS = {
    "problem": ("Contexto e objetivo", "Context and goal"),
    "flow": ("Fluxo de uso", "User journey"),
    "data": ("Modelo de dados", "Data model"),
    "choice": ("Decisão e trade-off", "Decision and trade-off"),
    "safety": ("Segurança e autorização", "Security and authorization"),
    "tests": ("Testes e implantação", "Testing and deployment"),
    "next": ("Aprendizados e próximos passos", "Lessons and next steps"),
}
GROUPS = [
    ("Linguagens", "Languages", "Java|Java 21|JavaScript|TypeScript|SQL"),
    (
        "Back-end",
        "Back end",
        "Spring Boot|Spring Security|APIs REST|JPA|Maven|MapStruct|JWT|Node.js",
    ),
    (
        "Front-end",
        "Front end",
        "React|Next.js|HTML5|CSS3|Tailwind CSS|Material UI|TanStack Query|Internacionalização",
    ),
    ("Dados", "Data", "PostgreSQL|Supabase|Neon|Redis|Flyway"),
    ("DevOps", "DevOps", "Docker|Docker Compose|GitHub Actions|CI/CD|Nginx|Vercel"),
    (
        "Qualidade",
        "Quality",
        "Testes de domínio|Testes de integração|MockMvc|Testcontainers|Vitest|ESLint|Prettier",
    ),
    ("Segurança", "Security", "RLS|RBAC|Cookies|Rate limiting"),
    ("Engenharia", "Engineering", "Modelagem de domínio|Transações|Concorrência"),
    ("IA e automação", "AI and automation", "Codex"),
]
TRANSLATIONS = {
    "Testes de domínio": "Domain tests",
    "Testes de integração": "Integration tests",
    "Internacionalização": "Internationalization",
    "Modelagem de domínio": "Domain modeling",
    "Transações": "Transactions",
    "Concorrência": "Concurrency",
    "APIs REST": "REST APIs",
}
PRACTICES = [
    (
        0,
        6,
        "Arquitetura de aplicações",
        "Application architecture",
        "No AgendaFácil, o cliente React consulta uma API Java. Reservas e disponibilidade compartilham as regras de horário no servidor.",
        "AgendaFácil’s React client calls a Java API. Bookings and availability share scheduling rules on the server.",
    ),
    (
        2,
        0,
        "Segurança e autorização",
        "Security and authorization",
        "No EquipeDesk, a associação à empresa e o papel do usuário limitam quais chamados uma consulta devolve.",
        "In EquipeDesk, organization membership and role limit the tickets returned by a query.",
    ),
    (
        1,
        6,
        "Qualidade e testes",
        "Quality and testing",
        "No Trilha, uma tabela de resultados esperados verifica as transições do funil independentemente da implementação.",
        "Trilha uses an independent table of expected outcomes to test pipeline transitions.",
    ),
    (
        1,
        0,
        "Banco e transações",
        "Database transactions",
        "O Trilha grava a nova etapa e o evento de histórico juntos. Uma falha reverte a operação inteira.",
        "Trilha writes the new stage and history event together. A failure rolls back the whole operation.",
    ),
    (
        0,
        11,
        "Automação e CI/CD",
        "Automation and CI/CD",
        "O AgendaFácil exige verificações de infraestrutura, API e interface antes de publicar a main.",
        "AgendaFácil requires infrastructure, API and frontend checks before deploying main.",
    ),
    (
        1,
        8,
        "IA no desenvolvimento",
        "AI-assisted development",
        "O README do Trilha atribui ao Codex refatorações, testes, documentação e a captura da demo. A revisão humana das regras e a execução dos testes orientam a validação das sugestões.",
        "Trilha’s README credits Codex with refactoring, tests, documentation and recording the demo. Human review of business rules and running the tests guide the validation of suggestions.",
    ),
]


def render_language(lang):
    en = lang == "en"
    t = lambda pt, english: english if en else pt
    local = lambda pair: pair[lang]
    translate = lambda s: TRANSLATIONS.get(s, s) if en else s
    prefix = "en/" if en else ""
    pdf = "kaua-chaves-en.pdf" if en else "kaua-chaves.pdf"
    write_pdf(ROOT / "assets" / pdf, PROFILE, PROJECTS, lang)
    groups = [
        (t(pt, eng), [translate(s) for s in skills.split("|")])
        for pt, eng, skills in GROUPS
    ]
    for p in PROJECTS:
        for e in p["evidence"]:
            e["display"] = [translate(s) for s in e["skills"]]
    practices = [
        (
            t(pt, eng),
            t(body, translation),
            source(PROJECTS[i], PROJECTS[i]["evidence"][j]),
        )
        for i, j, pt, eng, body, translation in PRACTICES
    ]
    paths = []
    for case in [None, *PROJECTS[:3]]:
        slug = "casos/" + case["repo"] + ".html" if case else "index.html"
        path = prefix + slug
        root = "../" * path.count("/")
        home = "../index.html" if case else ""
        title = (
            local(case["caseTitle"]) + " | " + case["name"]
            if case
            else t(
                "Kauã Chaves | Desenvolvedor Full-Stack e Engenharia de Software",
                "Kauã Chaves | Full-Stack Developer and Software Engineering",
            )
        )
        description = local(case["description"] if case else PROFILE["summary"])
        url = PROFILE["site"] + (slug if case else "")
        canonical = PROFILE["site"] + prefix + (slug if case else "")
        person = {
            "@type": "Person",
            "name": PROFILE["name"],
            "url": PROFILE["site"],
            "jobTitle": local(PROFILE["role"]),
            **(
                {"worksFor": {"@type": "Organization", "name": PROFILE["employer"]}}
                if PROFILE["employer"]
                else {}
            ),
            "sameAs": [GITHUB, PROFILE["instagram"]],
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Fortaleza",
                "addressRegion": "CE",
                "addressCountry": "BR",
            },
        }
        schema = {
            "@context": "https://schema.org",
            **(
                {
                    "@type": "TechArticle",
                    "headline": title,
                    "description": description,
                    "url": canonical,
                    "inLanguage": lang,
                    "author": person,
                    "about": {
                        "@type": "SoftwareSourceCode",
                        "name": case["name"],
                        "codeRepository": GITHUB + "/" + case["repo"],
                    },
                }
                if case
                else person
            ),
        }
        context = dict(
            profile=PROFILE,
            projects=PROJECTS,
            case=case,
            github=GITHUB,
            root=root,
            home=home,
            pdf=pdf,
            lang=lang,
            t=t,
            local=local,
            icon=icon,
            source=source,
            groups=groups,
            practices=practices,
            headings={k: t(*v) for k, v in LABELS.items()},
            activity=sorted(
                (a for a in ACTIVITY if a["name"] in {p["repo"] for p in PROJECTS}),
                key=lambda a: a["pushed_at"],
                reverse=True,
            ),
            title=title,
            description=description,
            schema=schema,
            canonical=canonical,
            pt_url=url,
            en_url=PROFILE["site"] + "en/" + (slug if case else ""),
            alternate=root + ("" if en else "en/") + slug,
            cases=["casos/" + s + ".html" for s in SLUGS],
            audit_ref="portfolio/revisao-tecnica-2026",
        )
        save(
            path,
            ENV.get_template("case.html" if case else "home.html").render(**context),
        )
        paths.append(canonical)
    matrix_path = prefix + "evidencias.html"
    context.update(
        case=None,
        root="../" if en else "",
        home="index.html",
        title=t("Matriz de evidências", "Evidence matrix") + " | Kauã Chaves",
        description=t(
            "Tecnologias e arquivos verificados nos projetos de Kauã Chaves.",
            "Technologies and verified source files in Kauã Chaves’s projects.",
        ),
        schema={
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "url": PROFILE["site"] + matrix_path,
        },
        alternate="../evidencias.html" if en else "en/evidencias.html",
        canonical=PROFILE["site"] + matrix_path,
        pt_url=PROFILE["site"] + "evidencias.html",
        en_url=PROFILE["site"] + "en/evidencias.html",
    )
    save(matrix_path, ENV.get_template("matrix.html").render(**context))
    return paths + [PROFILE["site"] + matrix_path]


def matrix():
    lines = [
        "# Matriz de evidências",
        "",
        "Auditoria estática dos repositórios públicos nas revisões indicadas. A localização de um teste no código comprova sua implementação. A execução das suítes desses outros projetos ficou fora desta revisão.",
        "",
        "| Competência | Projeto | Arquivo | Funcionalidade | Verificação |",
        "|---|---|---|---|---|",
    ]
    for p in PROJECTS:
        for e in p["evidence"]:
            status = (
                "Documentado pelo autor"
                if e["kind"] == "documentation"
                else "Verificado no código ou configuração"
            )
            lines.append(
                f"| {', '.join(e['skills'])} | {p['name']} | [`{e['path']}`]({source(p, e)}) | {e['feature']['pt']} | {status} |"
            )
    save("docs/evidencias.md", "\n".join(lines))


if __name__ == "__main__":
    urls = render_language("pt") + render_language("en")
    matrix()
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for url in urls:
        ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = url
    save("sitemap.xml", ET.tostring(sitemap, encoding="unicode"))
    save(
        "robots.txt",
        "User-agent: *\nAllow: /\nSitemap: " + PROFILE["site"] + "sitemap.xml",
    )
