#!/usr/bin/env python3
"""Generate deterministic portfolio and language statistics from GitHub's public API."""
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
    "User-Agent": "VantaCore-Portfolio-Stats/2.0",
}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"

PALETTE = (
    "#e6b450", "#c4cbd4", "#91a0b2", "#70849a",
    "#c28f58", "#8b806e", "#718c87", "#566576",
)


def rate_limit_delay(headers, attempt: int, now: datetime | None = None) -> int:
    """Return a bounded retry delay for GitHub rate-limit responses."""
    retry_after = headers.get("Retry-After")
    if retry_after:
        try:
            return max(1, int(retry_after))
        except (TypeError, ValueError):
            try:
                from email.utils import parsedate_to_datetime

                retry_at = parsedate_to_datetime(retry_after)
                if retry_at.tzinfo is None:
                    retry_at = retry_at.replace(tzinfo=timezone.utc)
                current = now or datetime.now(timezone.utc)
                return max(1, int((retry_at - current).total_seconds()))
            except (TypeError, ValueError, OverflowError):
                pass

    reset_at = headers.get("X-RateLimit-Reset")
    if reset_at:
        try:
            current = now or datetime.now(timezone.utc)
            return max(1, int(reset_at) - int(current.timestamp()) + 1)
        except (TypeError, ValueError, OverflowError):
            pass
    return 2 ** attempt


def get_json(url: str):
    """Fetch JSON with bounded retries and GitHub rate-limit awareness."""
    request = urllib.request.Request(url, headers=HEADERS)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            retry_after = error.headers.get("Retry-After")
            remaining = error.headers.get("X-RateLimit-Remaining")
            reset_at = error.headers.get("X-RateLimit-Reset")
            if error.code in (403, 429) and (remaining == "0" or retry_after):
                delay = rate_limit_delay(error.headers, attempt)
                if delay > 30 or attempt == 3:
                    raise RuntimeError(
                        f"GitHub API rate limit prevents fetching {url}; retry after {delay}s"
                    ) from error
                time.sleep(delay)
                continue
            if error.code >= 500 and attempt < 3:
                time.sleep(2 ** attempt)
                continue
            raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)
    raise RuntimeError(f"Unable to fetch GitHub API resource: {url}")


def fetch_repositories() -> list[dict]:
    repositories: list[dict] = []
    page = 1
    while True:
        batch = get_json(
            f"{API}/users/{OWNER}/repos?type=owner&per_page=100&page={page}&sort=updated"
        )
        if not isinstance(batch, list):
            raise RuntimeError("GitHub repository endpoint returned an unexpected response")
        if not batch:
            break
        repositories.extend(
            repository for repository in batch
            if not repository.get("fork") and not repository.get("archived")
        )
        page += 1
    return repositories


def collect_statistics(repositories: list[dict]) -> tuple[Counter, int]:
    languages: Counter = Counter()
    stars = 0
    for repository in repositories:
        stars += int(repository.get("stargazers_count", 0))
        language_url = repository.get("languages_url")
        if not language_url:
            continue
        language_sizes = get_json(language_url)
        if not isinstance(language_sizes, dict):
            raise RuntimeError(
                f"Unexpected language response for {repository.get('full_name', 'unknown')}"
            )
        for language, byte_count in language_sizes.items():
            if isinstance(byte_count, int) and byte_count > 0:
                languages[language] += byte_count
    return languages, stars


def render_svg(repository_count: int, stars: int, languages: Counter) -> str:
    total_bytes = sum(languages.values())
    ranked = languages.most_common(max(0, len(PALETTE) - 1))
    remainder = total_bytes - sum(byte_count for _, byte_count in ranked)
    if remainder > 0:
        ranked.append(("Other", remainder))
    bar_x, bar_y, bar_width = 28.0, 112, 664.0

    segments: list[str] = []
    rows: list[str] = []
    cursor = bar_x
    for index, (name, byte_count) in enumerate(ranked):
        share = byte_count / total_bytes if total_bytes else 0.0
        segment_width = bar_width * share
        if segment_width > 0:
            segments.append(
                f'<rect x="{cursor:.2f}" y="{bar_y}" width="{segment_width:.2f}" '
                f'height="12" fill="{PALETTE[index]}"/>'
            )
            cursor += segment_width

        y = 160 + index * 26
        rows.append(
            f'<circle cx="34" cy="{y - 5}" r="4" fill="{PALETTE[index]}"/>'
            f'<text x="48" y="{y}" class="label">{escape(name)}</text>'
            f'<text x="692" y="{y}" text-anchor="end" class="value">{share * 100:.1f}%</text>'
        )

    if not ranked:
        rows.append(
            '<text x="28" y="166" class="label">No language data available for this portfolio.</text>'
        )

    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="720" height="390" viewBox="0 0 720 390" role="img" aria-labelledby="title desc">
<title id="title">VantaCore public portfolio statistics</title>
<desc id="desc">Non-fork, non-archived public repository count, aggregate stars, and language distribution by bytes reported by GitHub. Refreshed daily.</desc>
<rect width="720" height="390" rx="14" fill="#111318" stroke="#343a45"/>
<text x="28" y="38" class="heading">PORTFOLIO / ENGINEERING ACTIVITY</text>
<text x="28" y="62" class="muted">PUBLIC NON-FORK REPOSITORIES · LANGUAGE DISTRIBUTION BY BYTES</text>
<text x="28" y="94" class="metric">{repository_count}</text>
<text x="94" y="94" class="muted">repositories</text>
<text x="280" y="94" class="metric">{stars}</text>
<text x="333" y="94" class="muted">stars</text>
<rect x="28" y="112" width="664" height="12" rx="2" fill="#242a32"/>
{''.join(segments)}
{''.join(rows)}
<text x="28" y="365" class="foot">Updated {updated} · Source: GitHub public repository and language APIs</text>
<style>
.heading {{font:700 14px system-ui,sans-serif;letter-spacing:1.8px;fill:#e8ebf0}}
.muted {{font:10px system-ui,sans-serif;fill:#8d96a5;letter-spacing:.8px}}
.metric {{font:700 25px system-ui,sans-serif;fill:#e6b450}}
.label {{font:12px system-ui,sans-serif;fill:#dce1e8}}
.value {{font:11px ui-monospace,monospace;fill:#aeb7c4}}
.foot {{font:9px system-ui,sans-serif;fill:#727d8c}}
</style>
</svg>'''


def main() -> None:
    repositories = fetch_repositories()
    languages, stars = collect_statistics(repositories)
    output = Path("assets/engineering-stats.svg")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        render_svg(len(repositories), stars, languages),
        encoding="utf-8",
    )
    print(
        f"Updated {output}: {len(repositories)} repositories, "
        f"{stars} stars, {len(languages)} languages."
    )


if __name__ == "__main__":
    main()
