#!/usr/bin/env python3
"""
Generate local flat-square SVG badges for Minglink's GitHub Profile README.
Zero external dependencies (Python 3 stdlib only).
Eliminates img.shields.io / GitHub Camo 504 timeout issues completely.
"""

from __future__ import annotations

import datetime
import html
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

OWNER = "Minglink"
ROOT = Path(__file__).resolve().parent.parent
BADGES_DIR = ROOT / "badges"

PROJECTS = [
    {
        "repo": "dsh-infinite-gen-n",
        "snapshot_label": "Infinite-Gen-N",
        "has_release": True,
    },
    {
        "repo": "dsh-infinite-gen-5",
        "snapshot_label": "IG5",
        "has_release": True,
    },
    {
        "repo": "dsh-jailbreak-workflow",
        "snapshot_label": "Jailbreak-Workflow",
        "has_release": True,
    },
    {
        "repo": "Antigravity-jailbreak",
        "snapshot_label": "Antigravity-Jailbreak",
        "has_release": True,
    },
    {
        "repo": "dsh-workflows",
        "snapshot_label": "Workflow-Packs",
        "has_release": False,
    },
    {
        "repo": "hark-agent-mobile",
        "snapshot_label": "Hark-Mobile",
        "has_release": True,
    },
]

# Static badges so the entire profile page has zero external image dependencies
STATIC_BADGES = [
    ("github-minglink.svg", "GitHub", "Minglink", "#555555", "#181717", "#ffffff"),
    ("openorigin-zh.svg", "O站 OpenOrigin", "破甲技术交流论坛", "#555555", "#f43f5e", "#ffffff"),
    ("openorigin-en.svg", "OpenOrigin", "AI Security & Red-Team Forum", "#555555", "#f43f5e", "#ffffff"),
    # Toolbox row 1
    ("tech-javascript.svg", "", "JavaScript", "#555555", "#F7DF1E", "#111111"),
    ("tech-typescript.svg", "", "TypeScript", "#555555", "#3178C6", "#ffffff"),
    ("tech-python.svg", "", "Python", "#555555", "#3776AB", "#ffffff"),
    ("tech-nodejs.svg", "", "Node.js", "#555555", "#417E38", "#ffffff"),
    ("tech-electron.svg", "", "Electron", "#555555", "#2B2E3A", "#9FEAF9"),
    ("tech-sqlite.svg", "", "SQLite", "#555555", "#003B57", "#ffffff"),
    # Toolbox row 2
    ("tech-dsh.svg", "", "DeepSeek Harness", "#555555", "#4D6BFE", "#ffffff"),
    ("tech-antigravity.svg", "", "Google Antigravity", "#555555", "#2563EB", "#ffffff"),
    ("tech-claude-codex.svg", "", "Claude Code & Codex", "#555555", "#7C3AED", "#ffffff"),
    ("tech-mcp.svg", "MCP", "SEP-1865", "#555555", "#06B6D4", "#ffffff"),
    ("tech-ghidra.svg", "", "Ghidra", "#555555", "#9B1C31", "#ffffff"),
    ("tech-x64dbg.svg", "", "x64dbg", "#555555", "#174EA6", "#ffffff"),
    ("tech-unicorn.svg", "", "Unicorn", "#555555", "#6E40C9", "#ffffff"),
    ("tech-git.svg", "", "Git", "#555555", "#F05032", "#ffffff"),
    ("tech-github.svg", "", "GitHub", "#555555", "#181717", "#ffffff"),
]

LANG_COLORS = {
    "JavaScript": ("#F7DF1E", "#111111"),
    "TypeScript": ("#3178C6", "#ffffff"),
    "Python": ("#3776AB", "#ffffff"),
    "Swift": ("#F05138", "#ffffff"),
    "C++": ("#00599C", "#ffffff"),
    "C": ("#555555", "#ffffff"),
    "Rust": ("#DEA584", "#111111"),
    "Go": ("#00ADD8", "#ffffff"),
    "Shell": ("#89E051", "#111111"),
}


def get_token() -> str:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token.strip()
    try:
        out = subprocess.check_output(
            ["gh", "auth", "token"], stderr=subprocess.DEVNULL, text=True
        ).strip()
        if out:
            return out
    except Exception:
        pass
    return ""


TOKEN = get_token()


def api_get(path: str):
    url = path if path.startswith("http") else f"https://api.github.com{path}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Minglink-Profile-Badge-Generator",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fmt_count(n: int) -> str:
    if n >= 1_000_000:
        val = n / 1_000_000
        return f"{val:.1f}M".replace(".0M", "M")
    if n >= 1_000:
        val = n / 1_000
        return f"{val:.1f}k"
    return str(n)


def fmt_month_year(iso_ts: str) -> str:
    if not iso_ts:
        return "unknown"
    dt = datetime.datetime.fromisoformat(iso_ts.replace("Z", "+00:00"))
    return dt.strftime("%b %Y")


def estimate_text_width(text: str) -> float:
    """Estimate Verdana 11px text width in pixels (handles ASCII & CJK)."""
    width = 0.0
    for ch in text:
        code = ord(ch)
        if code > 0x2E80:  # CJK / full-width
            width += 11.4
        elif ch in "ilI1.,;:|!'`":
            width += 3.8
        elif ch in "fjrt()[]{} ":
            width += 4.5
        elif ch in "mwMW@%&":
            width += 9.8
        elif ch.isupper():
            width += 7.8
        elif ch.isdigit():
            width += 6.9
        elif ch in "-_+=/\\?":
            width += 6.2
        else:
            width += 6.4
    return width


def render_flat_square_svg(
    label: str,
    message: str,
    label_bg: str = "#555555",
    msg_bg: str = "#007ec6",
    msg_fg: str = "#ffffff",
    label_fg: str = "#ffffff",
) -> str:
    pad = 12
    esc_label = html.escape(label)
    esc_msg = html.escape(message)

    if not label:
        msg_w = int(round(estimate_text_width(message) + pad + 4))
        total_w = msg_w
        title = esc_msg
        msg_x = total_w * 5
        msg_text_len = int(round(estimate_text_width(message) * 10))
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="20" role="img" aria-label="{title}">'
            f"<title>{title}</title>"
            f'<g shape-rendering="crispEdges">'
            f'<rect width="{total_w}" height="20" fill="{msg_bg}"/>'
            f"</g>"
            f'<g fill="{msg_fg}" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" '
            f'text-rendering="geometricPrecision" font-size="110">'
            f'<text x="{msg_x}" y="140" transform="scale(.1)" fill="{msg_fg}" textLength="{msg_text_len}" font-weight="bold">{esc_msg}</text>'
            f"</g></svg>\n"
        )

    label_w = int(round(estimate_text_width(label) + pad))
    msg_w = int(round(estimate_text_width(message) + pad))
    total_w = label_w + msg_w
    title = f"{esc_label}: {esc_msg}"

    label_x = int(round((label_w / 2.0) * 10))
    msg_x = int(round((label_w + msg_w / 2.0) * 10))
    label_text_len = int(round(estimate_text_width(label) * 10))
    msg_text_len = int(round(estimate_text_width(message) * 10))

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="20" role="img" aria-label="{title}">'
        f"<title>{title}</title>"
        f'<g shape-rendering="crispEdges">'
        f'<rect width="{label_w}" height="20" fill="{label_bg}"/>'
        f'<rect x="{label_w}" width="{msg_w}" height="20" fill="{msg_bg}"/>'
        f"</g>"
        f'<g fill="#fff" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" '
        f'text-rendering="geometricPrecision" font-size="110">'
        f'<text x="{label_x}" y="140" transform="scale(.1)" fill="{label_fg}" textLength="{label_text_len}">{esc_label}</text>'
        f'<text x="{msg_x}" y="140" transform="scale(.1)" fill="{msg_fg}" textLength="{msg_text_len}">{esc_msg}</text>'
        f"</g></svg>\n"
    )


def write_badge(filename: str, svg: str) -> None:
    BADGES_DIR.mkdir(parents=True, exist_ok=True)
    path = BADGES_DIR / filename
    path.write_text(svg, encoding="utf-8", newline="\n")


def fetch_all_owned_repos(owner: str) -> list[dict]:
    repos = []
    page = 1
    while True:
        batch = api_get(f"/users/{owner}/repos?type=owner&per_page=100&page={page}")
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return repos


def get_latest_non_bot_commit_date(owner: str, repo: str) -> str:
    commits = api_get(f"/repos/{owner}/{repo}/commits?per_page=15")
    for c in commits:
        author_login = (c.get("author") or {}).get("login", "")
        commit_author = ((c.get("commit") or {}).get("author") or {}).get("name", "")
        if "bot" in author_login.lower() or "github-actions" in commit_author.lower():
            continue
        date = ((c.get("commit") or {}).get("committer") or {}).get("date") or (
            (c.get("commit") or {}).get("author") or {}
        ).get("date")
        if date:
            return fmt_month_year(date)
    if commits:
        date = ((commits[0].get("commit") or {}).get("committer") or {}).get("date", "")
        return fmt_month_year(date)
    return "unknown"


def get_latest_release(owner: str, repo: str) -> str:
    try:
        rel = api_get(f"/repos/{owner}/{repo}/releases/latest")
        return rel.get("tag_name") or "none"
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            # Fallback to all releases (e.g. prerelease only)
            rels = api_get(f"/repos/{owner}/{repo}/releases?per_page=1")
            if rels:
                return rels[0].get("tag_name") or "none"
            return "none"
        raise


def main() -> int:
    print(f"Generating local SVG badges for {OWNER} (auth={'yes' if TOKEN else 'no'})...")

    # 1. Static badges
    for fname, label, msg, lbg, mbg, mfg in STATIC_BADGES:
        write_badge(fname, render_flat_square_svg(label, msg, lbg, mbg, mfg))

    # 2. User-level stats
    user = api_get(f"/users/{OWNER}")
    owned_repos = fetch_all_owned_repos(OWNER)
    total_stars = sum(r.get("stargazers_count", 0) for r in owned_repos)
    followers = user.get("followers", 0)
    public_repos = user.get("public_repos", len(owned_repos))
    profile_updated = get_latest_non_bot_commit_date(OWNER, OWNER)

    write_badge(
        "total-stars.svg",
        render_flat_square_svg("Total Stars", fmt_count(total_stars), "#555555", "#bf8700"),
    )
    write_badge(
        "followers.svg",
        render_flat_square_svg("Followers", fmt_count(followers), "#555555", "#238636"),
    )
    write_badge(
        "public-repos.svg",
        render_flat_square_svg("Public Repos", str(public_repos), "#555555", "#0969da"),
    )
    write_badge(
        "profile-updated.svg",
        render_flat_square_svg("Profile Updated", profile_updated, "#555555", "#8250df"),
    )
    print(
        f"  User: total_stars={total_stars}, followers={followers}, public_repos={public_repos}, updated={profile_updated}"
    )

    # 3. Featured projects
    repo_map = {r["name"]: r for r in owned_repos}
    for proj in PROJECTS:
        repo = proj["repo"]
        info = repo_map.get(repo) or api_get(f"/repos/{OWNER}/{repo}")
        stars = info.get("stargazers_count", 0)
        forks = info.get("forks_count", 0)

        # Primary language + share
        langs = api_get(f"/repos/{OWNER}/{repo}/languages")
        if langs:
            total_bytes = sum(langs.values()) or 1
            top_lang, top_bytes = max(langs.items(), key=lambda kv: kv[1])
            pct = f"{(top_bytes / total_bytes) * 100:.1f}%"
        else:
            top_lang = info.get("language") or "Code"
            pct = "100%"
        lang_bg, lang_fg = LANG_COLORS.get(top_lang, ("#007ec6", "#ffffff"))

        write_badge(
            f"{repo}-lang.svg",
            render_flat_square_svg(top_lang, pct, "#555555", lang_bg, lang_fg),
        )
        write_badge(
            f"{repo}-stars.svg",
            render_flat_square_svg("Stars", fmt_count(stars), "#555555", "#bf8700"),
        )
        write_badge(
            f"{repo}-forks.svg",
            render_flat_square_svg("Forks", fmt_count(forks), "#555555", "#57606a"),
        )

        release_str = "-"
        if proj["has_release"]:
            release_str = get_latest_release(OWNER, repo)
            write_badge(
                f"{repo}-release.svg",
                render_flat_square_svg("release", release_str, "#555555", "#0ea5e9"),
            )

        last_commit = fmt_month_year(info.get("pushed_at", ""))
        write_badge(
            f"{repo}-commit.svg",
            render_flat_square_svg(proj["snapshot_label"], last_commit, "#555555", "#0969da"),
        )

        print(
            f"  {repo}: {top_lang} ({pct}) | stars={stars} | forks={forks} | release={release_str} | pushed={last_commit}"
        )

    print(f"Done. Generated {len(list(BADGES_DIR.glob('*.svg')))} SVG badges in {BADGES_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
