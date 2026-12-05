"""A selectable, one-column résumé with plain-text and clickable contact details."""

from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer


def write_pdf(path, profile, projects, lang):
    en = lang == "en"
    t = lambda pt, english: english if en else pt
    local = lambda item: escape(item[lang])
    github = "https://github.com/" + profile["owner"]
    doc = SimpleDocTemplate(
        str(path),
        pagesize=A4,
        rightMargin=43,
        leftMargin=43,
        topMargin=48,
        bottomMargin=32,
        title=profile["name"] + " — " + t("Currículo", "Résumé"),
        author=profile["name"],
        invariant=1,
    )
    story = []

    def line(text, size=11, bold=False, after=5, color="#23332e"):
        style = ParagraphStyle(
            "resume",
            fontName="Helvetica-Bold" if bold else "Helvetica",
            fontSize=size,
            leading=size * 1.38,
            textColor=colors.HexColor(color),
            spaceAfter=after,
        )
        story.append(Paragraph(text, style))

    def heading(text):
        story.append(Spacer(1, 10))
        line(text, 13, True, 5, "#175438")

    def link(url, label):
        return f'<a color="#175438" href="{escape(url)}"><u>{escape(label)}</u></a>'

    line(profile["name"], 23, True)
    line(local(profile["title"]), 10, True)
    line(
        local(profile["location"])
        + " · "
        + link("mailto:" + profile["email"], profile["email"])
        + " · "
        + link(profile["whatsapp"], profile["phone"]),
        9,
    )
    line(
        link(github, "github.com/" + profile["owner"])
        + " · "
        + link(profile["site"], profile["site"].removeprefix("https://")),
        9,
    )
    if profile.get("linkedin"):
        line(link(profile["linkedin"], "LinkedIn"), 9)
    heading(t("Objetivo e resumo", "Objective and profile"))
    line(local(profile["objective"]))
    line(local(profile["summary"]))
    heading(t("Experiência profissional", "Professional experience"))
    role = local(profile["role"])
    if profile["employer"]:
        role += " · " + escape(profile["employer"])
    line(role, 11, True, 2)
    period = local(profile["start"]) + " – " if profile["start"] else ""
    line(period + t("Atual", "Present"), 10, after=4)
    for item in profile["duties"] + profile["outcomes"]:
        line("• " + local(item), 10, after=3)
    heading(t("Formação acadêmica", "Education"))
    line(
        local(profile["degree"])
        + " · "
        + t("Graduação em andamento", "Undergraduate degree in progress"),
        10,
        True,
    )
    line(escape(profile["school"]))
    heading(t("Competências aplicadas em projetos", "Skills applied in projects"))
    line(
        " · ".join(dict.fromkeys(s for p in projects[:3] for s in p["stack"]))
        + " · Docker · GitHub Actions"
    )
    heading(t("Projetos pessoais selecionados", "Selected personal projects"))
    for p in projects[:3]:
        line(
            link(github + "/" + p["repo"], p["name"]) + " · " + local(p["category"]),
            10,
            True,
        )
        line(local(p["description"]), 11, False, 6)
    for key, heading_text in [
        ("certifications", t("Certificações", "Certifications")),
        ("spokenLanguages", t("Idiomas", "Languages")),
    ]:
        if profile[key]:
            heading(heading_text)
            for item in profile[key]:
                line(local(item))
    doc.build(story)
