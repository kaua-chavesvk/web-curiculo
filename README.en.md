# Kauã Chaves · Résumé and portfolio

[Português](README.md) · **English**

A bilingual portfolio for an IT intern and Systems Analysis and Development student in Fortaleza, Brazil. The site covers work experience, education, technical skills with supporting evidence, and three personal project case studies.

[English résumé](https://kaua-chavesvk.github.io/web-curiculo/en/) · [Project review](docs/auditoria.md) · [Evidence matrix](docs/evidencias.md) · [Local validation](docs/validacao.md)

![Portuguese home page on desktop](docs/desktop.webp)

[Mobile screenshot](docs/mobile.webp)

## Architecture

Python and Jinja generate complete HTML pages in Portuguese and English at build time. ReportLab uses the same data to create both A4 résumés. Browser JavaScript handles theme selection and skill filtering. Navigation, case studies, the full evidence matrix, and downloads work with JavaScript disabled.

Internal links are relative. Each case study has its own HTML file. Canonical URLs, the sitemap, and social metadata use the deployment prefix `/web-curiculo/`. A static file server is sufficient.

| Path | Contents |
|---|---|
| `data/profile.json` | Personal details, contact information, education, experience, and optional fields |
| `data/projects.json` | Bilingual project descriptions, case studies, and source files pinned to commits |
| `data/activity.json` | Snapshot of selected public repositories from the GitHub API |
| `templates/`, `data/icons.json` | Jinja components, interface copy, and SVG diagrams |
| `scripts/` | HTML, sitemap, PDF, activity, and deployment package generation |
| `assets/` | Graphics, screenshots, portrait, and PDFs |
| `casos/`, `en/`, `index.html`, `evidencias.html` | Generated static files tracked in Git |
| `tests/`, `.github/workflows/` | Browser checks and Pages artifact preparation |

## Preview the site

Run this command in the repository root or the extracted site package.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open the [English home page](http://localhost:8000/en/) or the [Portuguese home page](http://localhost:8000/). To reproduce the production prefix, start the server in the parent folder and visit `/web-curiculo/`.

## Update the job title

Edit both translations of `role` and `title` in `data/profile.json`. Review the summary, run `python scripts/build.py`, and check both PDFs and home pages. Commit the generated files with the source changes.

To reproduce CI, run `python -m pip install --require-hashes -r requirements.lock`. When changing dependencies, update the lock file with transitive versions and hashes from PyPI.

## Edit and rebuild

Use Python 3.13 or 3.14 and Node.js 24.

```sh
python -m venv .venv
# PowerShell: .\.venv\Scripts\Activate.ps1
# Bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/build.py
npm ci
npx playwright-core install chromium
npm run lint
npm test
```

Set `CHROME_PATH` to an existing Chrome executable to test with that browser. Regenerate static files and PDFs after changing JSON or templates.

**Work experience.** The portfolio owner confirmed the IT internship at Metroman starting in May 2026. In `data/profile.json`, use `employer` for the company, `start` for the localized month and year, `duties` for responsibilities, and `outcomes` for confirmed results. Localized fields use `pt` and `en`. The LinkedIn URL awaits confirmation. Certifications and language proficiency are unspecified. The previous résumé lists Python as a skill in progress.

**Repository activity.** Run `python scripts/activity.py` before building. The script queries GitHub at build time and keeps the previous snapshot if the response is incomplete or the request fails. Visitors receive static HTML.

**Evidence.** Each feature points to a file and commit SHA. Check the implementation at that revision, update both languages, and rebuild. Trilha’s authorship notes identify where Codex assisted.

## Images and publishing

The screenshots come from `agendafacil/docs/agenda.png`, `processo-seletivo/docs/funil.png`, and `equipedesk/artifacts/workspace-kanban-dark-desktop.png`. They show demo environments and were converted to WebP. The avatar uses the public résumé portrait.

CI checks dependencies, renders the site, runs tests, and prepares a GitHub Pages artifact. Run `python scripts/stage.py` to reproduce the output in `.reports/site/`. The workflow has read access and stops after packaging. Merging to production and publishing require the owner’s authorization.
