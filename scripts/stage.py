"""Prepare a clean GitHub Pages artifact containing public assets only."""

from pathlib import Path
from shutil import copy2

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / ".reports/site"
for name in (
    "*.html",
    "styles.css",
    "script.js",
    "sitemap.xml",
    "robots.txt",
    "en/**/*.html",
    "casos/*.html",
    "assets/*.pdf",
    "assets/*.webp",
    "assets/favicon.svg",
    "assets/social.jpg",
):
    for source in ROOT.glob(name):
        target = DEST / source.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        copy2(source, target)
(DEST / ".nojekyll").touch()
