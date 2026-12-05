"""Check that every public HTML page has one matching sitemap entry."""
import json
from pathlib import Path
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
base = json.loads((root / "data/profile.json").read_text("utf8"))["site"]
pages = [*root.glob("*.html"), *(root / "en").rglob("*.html"), *(root / "casos").rglob("*.html")]
expected = {base + page.relative_to(root).as_posix().removesuffix("index.html") for page in pages}
urls = [node.text for node in ET.parse(root / "sitemap.xml").findall(".//{*}loc")]
if len(urls) != len(expected) or set(urls) != expected:
    raise SystemExit(f"Sitemap mismatch: {sorted(expected.symmetric_difference(urls))} ({len(urls)} entries)")

