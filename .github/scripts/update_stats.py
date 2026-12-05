#!/usr/bin/env python3
"""Generate a lightweight SVG summary from the account's public repositories."""
from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

OWNER = "vantacorehq"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
API = "https://api.github.com"
HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "VantaCore-Engineering-Stats",
}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


def get_json(url: str):
    request = urllib.request.Request(url, headers=HEADERS)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return json.load(response)
        except (urllib.error.URLError, TimeoutError):
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def main() -> None:
    repos = []
    page = 1
    while True:
        batch = get_json(f"{API}/users/{OWNER}/repos?type=owner&per_page=100&page={page}")
        if not batch:
            break
        repos.extend(r for r in batch if not r.get("fork"))
        page += 1

    languages = Counter()
    stars = 0
    for repo in repos:
        stars += repo.get("stargazers_count", 0)
        for language, size in get_json(repo["languages_url"]).items():
            languages[language] += size

    total = sum(languages.values())
    ranked = languages.most_common(8)
    width = 720
    bar_x, bar_y, bar_w = 28, 108, 664
    palette = ["#e6b450", "#b8c0cc", "#8f9bad", "#65758b", "#c28f58", "#8b806e", "#6e7d91", "#4e5968"]
    bars = []
    cursor = bar_x
    for index, (name, size) in enumerate(ranked):
        segment = bar_w * size / total if total else 0
        bars.append(f'<rect x="{cursor:.2f}" y="{bar_y}" width="{max(segment, 1):.2f}" height="12" fill="{palette[index]}"/>')
        cursor += segment

    rows = []
    for index, (name, size) in enumerate(ranked):
        y = 158 + index * 27
        pct = (size / total * 100) if total else 0
        rows.append(
            f'<circle cx="34" cy="{y - 5}" r="4" fill="{palette[index]}"/>'
            f'<text x="48" y="{y}" class="label">{escape(name)}</text>'
            f'<text x="692" y="{y}" text-anchor="end" class="value">{pct:.1f}%</text>'
        )

    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="390" viewBox="0 0 {width} 390" role="img" aria-labelledby="title desc">
<title id="title">VantaCore engineering activity</title>
<desc id="desc">Public repository and language statistics, refreshed daily.</desc>
<rect width="720" height="390" rx="14" fill="#111318" stroke="#343a45"/>
<text x="28" y="38" class="heading">ENGINEERING ACTIVITY</text>
<text x="28" y="62" class="muted">PUBLIC REPOSITORIES · LIVE LANGUAGE DISTRIBUTION</text>
<text x="28" y="91" class="metric">{len(repos)}</text>
<text x="94" y="91" class="muted">repositories</text>
<text x="280" y="91" class="metric">{stars}</text>
<text x="333" y="91" class="muted">stars</text>
{''.join(bars)}
{''.join(rows)}
<text x="28" y="365" class="foot">Updated {updated} · Source: GitHub public repository metadata</text>
<style>
.heading {{font:700 15px system-ui,sans-serif;letter-spacing:2px;fill:#e8ebf0}}
.muted {{font:11px system-ui,sans-serif;fill:#8d96a5;letter-spacing:1px}}
.metric {{font:700 25px system-ui,sans-serif;fill:#e6b450}}
.label {{font:13px system-ui,sans-serif;fill:#dce1e8}}
.value {{font:12px ui-monospace,monospace;fill:#aeb7c4}}
.foot {{font:10px system-ui,sans-serif;fill:#727d8c}}
</style>
</svg>'''
    output = Path("assets/engineering-stats.svg")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
