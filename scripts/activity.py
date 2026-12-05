"""Refresh only explicitly selected public GitHub repositories, or keep the last snapshot."""

import json
import sys
import urllib.request
from pathlib import Path
from urllib.error import URLError

ROOT = Path(__file__).resolve().parents[1]
snapshot = ROOT / "data/activity.json"
previous = json.loads(snapshot.read_text(encoding="utf-8-sig"))
owner = json.loads((ROOT / "data/profile.json").read_text(encoding="utf-8"))["owner"]
allowed = {
    p["repo"]
    for p in json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))
} | {owner}
try:
    with urllib.request.urlopen(
        f"https://api.github.com/users/{owner}/repos?per_page=100", timeout=12
    ) as response:
        result = json.load(response)
    rows = [
        {
            k: r[k]
            for k in ("name", "created_at", "pushed_at", "language", "fork", "archived")
        }
        for r in result
        if r["name"] in allowed and not r["private"] and r["owner"]["login"] == owner
    ]
    if {r["name"] for r in rows} != allowed:
        raise ValueError("Incomplete public snapshot")
except (OSError, URLError, ValueError, KeyError) as error:
    if not previous:
        raise
    print(f"::warning::Snapshot preserved ({type(error).__name__}).", file=sys.stderr)
else:
    temporary = snapshot.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(sorted(rows, key=lambda r: r["name"]), indent=2) + "\n",
        encoding="utf-8",
    )
    temporary.replace(snapshot)
