"""Refresh the auto-generated parts of the profile README.

* assets/stats.svg: a light/dark-aware stats card built from the public GitHub API
* README.md: the block between <!-- ACTIVITY:START --> and <!-- ACTIVITY:END -->

Standard library only. Runs in GitHub Actions with the built-in GITHUB_TOKEN.
"""
from __future__ import annotations

import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from html import escape

USER = os.environ.get("PROFILE_USER", "c1t1zen1")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN", "")
API = "https://api.github.com"


def get(path: str):
    req = urllib.request.Request(API + path, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": f"{USER}-profile-updater",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def public_repos() -> list[dict]:
    repos, page = [], 1
    while True:
        batch = get(f"/users/{USER}/repos?type=owner&per_page=100&page={page}")
        repos += batch
        if len(batch) < 100:
            return [r for r in repos if not r["private"]]
        page += 1


def collect() -> dict:
    repos = public_repos()
    own = [r for r in repos if not r["fork"] and not r["archived"] and r["name"] != USER]
    stars = sum(r["stargazers_count"] for r in own)
    langs: dict[str, int] = {}
    for r in own:
        if r["language"]:
            langs[r["language"]] = langs.get(r["language"], 0) + 1
    releases = []
    for r in own:
        for rel in get(f"/repos/{USER}/{r['name']}/releases?per_page=100"):
            releases.append((rel["published_at"] or rel["created_at"], r["name"], rel["tag_name"], rel["html_url"]))
    releases.sort(reverse=True)
    merged = get(f"/search/issues?q=author:{USER}+is:pr+is:merged+is:public&sort=updated&order=desc&per_page=6")
    return {
        "repos": len(own),
        "stars": stars,
        "merged_prs": merged["total_count"],
        "release_count": len(releases),
        "top_langs": sorted(langs.items(), key=lambda kv: (-kv[1], kv[0]))[:5],
        "recent_releases": releases[:5],
        "recent_prs": [(i["closed_at"], i["repository_url"].rsplit("/", 1)[1], i["title"], i["html_url"]) for i in merged["items"]],
    }


def stats_svg(d: dict) -> str:
    tiles = [("Public projects", d["repos"]), ("Stars earned", d["stars"]),
             ("Merged PRs", d["merged_prs"]), ("Releases", d["release_count"])]
    w, h = 720, 150
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="GitHub stats for {USER}">',
             "<style>",
             ".bg{fill:#ffffff;stroke:#d1d9e0}.num{fill:#0969da;font:700 30px -apple-system,Segoe UI,Helvetica,Arial,sans-serif}",
             ".lab{fill:#59636e;font:500 12px -apple-system,Segoe UI,Helvetica,Arial,sans-serif;letter-spacing:.04em;text-transform:uppercase}",
             ".foot{fill:#59636e;font:400 11px -apple-system,Segoe UI,Helvetica,Arial,sans-serif}",
             "@media (prefers-color-scheme: dark){.bg{fill:#0d1117;stroke:#30363d}.num{fill:#4493f8}.lab,.foot{fill:#9198a1}}",
             "</style>",
             f'<rect class="bg" x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12"/>']
    for i, (label, value) in enumerate(tiles):
        x = 30 + i * 172
        parts.append(f'<text class="num" x="{x}" y="70">{value:,}</text>')
        parts.append(f'<text class="lab" x="{x}" y="94">{escape(label)}</text>')
    langs = " · ".join(f"{escape(name)} ({n})" for name, n in d["top_langs"])
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    parts.append(f'<text class="foot" x="30" y="128">Top languages: {langs}</text>')
    parts.append(f'<text class="foot" x="{w-30}" y="128" text-anchor="end">updated {stamp} by GitHub Actions</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def md(text: str) -> str:
    """Escape the characters that would break a Markdown link label."""
    return text.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")


def activity_md(d: dict) -> str:
    day = lambda iso: iso[:10]
    lines = ["**🏷️ Latest releases**", ""]
    lines += [f"- [{repo} {tag}]({url}) · {day(when)}" for when, repo, tag, url in d["recent_releases"]] or ["- none yet"]
    lines += ["", "**🔀 Recently merged pull requests**", ""]
    lines += [f"- [{md(title)}]({url}) in `{repo}` · {day(when)}" for when, repo, title, url in d["recent_prs"]]
    return "\n".join(lines)


def main() -> None:
    d = collect()
    os.makedirs("assets", exist_ok=True)
    with open("assets/stats.svg", "w", encoding="utf-8") as f:
        f.write(stats_svg(d))
    with open("README.md", encoding="utf-8") as f:
        readme = f.read()
    new = re.sub(r"(<!-- ACTIVITY:START -->).*?(<!-- ACTIVITY:END -->)",
                 lambda m: m.group(1) + "\n" + activity_md(d) + "\n" + m.group(2), readme, flags=re.S)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(new)
    print(json.dumps({k: v for k, v in d.items() if not k.startswith("recent")}, indent=2))


if __name__ == "__main__":
    main()
