#!/usr/bin/env python3
"""Rebuild index.json and the writeup table in README.md from writeups/**.

The site (https://www.anishsubash.xyz/ctfs/) reads index.json from this repo
and renders the same Markdown files, so the site and GitHub stay identical.

Usage:
    python3 scripts/build_index.py          # rewrite index.json + README table
    python3 scripts/build_index.py --check  # exit 1 if either is out of date

Layout:
    writeups/<ctf>/<challenge>/README.md    (preferred; keep images/scripts beside it)
    writeups/<ctf>/<challenge>.md           (also fine)

Paths with a part starting with "_" or "." are ignored, as is `draft: true`.
Standard library only.
"""
import datetime
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WRITEUPS = ROOT / "writeups"
INDEX = ROOT / "index.json"
README = ROOT / "README.md"
SITE = "https://www.anishsubash.xyz/ctfs/"
REPO = "amnesia-67/ctf-writeups"
BRANCH = "main"
START, END = "<!-- writeups:start -->", "<!-- writeups:end -->"

FRONTMATTER = re.compile(r"\A\ufeff?---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.S)
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def parse_scalar(raw):
    v = raw.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    v = re.sub(r"\s+#.*$", "", v)  # YAML-style trailing comment
    if v.startswith("[") and v.endswith("]"):
        return [parse_scalar(x) for x in v[1:-1].split(",") if x.strip()]
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if v.lower() in ("true", "false"):
        return v.lower() == "true"
    return v


def parse_frontmatter(text):
    """Tiny YAML subset: `key: value`, `key: [a, b]`, and `- item` lists."""
    m = FRONTMATTER.match(text)
    if not m:
        return {}, text
    meta, key = {}, None
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        item = re.match(r"^\s+-\s+(.*)$", line) or re.match(r"^-\s+(.*)$", line)
        if item and key:
            if not isinstance(meta.get(key), list):
                meta[key] = []
            meta[key].append(parse_scalar(item.group(1)))
            continue
        k, sep, v = line.partition(":")
        if not sep:
            continue
        key = k.strip()
        meta[key] = parse_scalar(v) if v.strip() and not v.strip().startswith("#") else []
    return meta, text[m.end():]


ACRONYMS = {"ctf", "rsa", "aes", "ecc", "rop", "xss", "sqli", "jwt", "ssrf", "uaf", "asu", "dc"}


def titleize(slug):
    words = [w for w in re.split(r"[-_]+", slug) if w]
    return " ".join(w.upper() if w.lower() in ACRONYMS else (w.capitalize() if w.islower() else w) for w in words)


def valid_date(s):
    if not DATE.match(s):
        return False
    try:
        datetime.date.fromisoformat(s)
        return True
    except ValueError:
        return False


def collect():
    entries, problems, seen = [], [], {}
    if not WRITEUPS.is_dir():
        return entries, problems
    for path in sorted(WRITEUPS.rglob("*.md")):
        rel = path.relative_to(WRITEUPS)
        if any(p.startswith(("_", ".")) for p in rel.parts):
            continue
        parts = list(rel.parts)
        if parts[-1].lower() == "readme.md":
            parts = parts[:-1]
        else:
            parts[-1] = parts[-1][:-3]
        if not parts:
            continue  # writeups/README.md
        slug = "/".join(parts)
        repo_path = path.relative_to(ROOT).as_posix()
        if slug in seen:
            problems.append(f"duplicate slug '{slug}': {seen[slug]} and {repo_path}")
            continue
        seen[slug] = repo_path

        text = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
        if meta.get("draft") is True:
            continue

        h1 = re.search(r"^#[ \t]+(.+?)\s*#*\s*$", body, re.M)
        tags = meta.get("tags") or []
        if isinstance(tags, str):
            tags = [t.strip() for t in tags.split(",") if t.strip()]
        date = str(meta.get("date") or "")
        if date and not valid_date(date):
            problems.append(f"{repo_path}: date '{date}' is not YYYY-MM-DD (ignored)")
            date = ""

        entry = {
            "slug": slug,
            "path": repo_path,
            "title": str(meta.get("title") or (h1.group(1) if h1 else titleize(parts[-1]))),
            "ctf": str(meta.get("ctf") or titleize(parts[0])),
            "category": str(meta.get("category") or "misc").lower(),
            "difficulty": str(meta.get("difficulty") or "").lower(),
            "points": meta.get("points", ""),
            "date": date,
            "tags": [str(t) for t in tags],
            "summary": str(meta.get("summary") or ""),
        }
        entries.append(entry)

    entries.sort(key=lambda e: (e["date"], e["ctf"].lower(), e["title"].lower()))
    entries.sort(key=lambda e: e["date"], reverse=True)
    return entries, problems


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def readme_table(entries):
    if not entries:
        return "_No writeups yet. First drops incoming._"
    groups = {}
    for e in entries:  # entries are newest first, so groups come out newest first
        groups.setdefault(e["ctf"], []).append(e)
    out = []
    for ctf, items in groups.items():
        out.append(f"### {cell(ctf)}\n")
        out.append("| Challenge | Category | Difficulty | Points | Date | |")
        out.append("|---|---|---|---|---|---|")
        for e in items:
            target = e["path"][: -len("/README.md")] if e["path"].endswith("/README.md") else e["path"]
            link = "/".join(p.replace(" ", "%20") for p in target.split("/"))
            site = SITE + "writeup.html?w=" + e["slug"]
            out.append(
                f"| [{cell(e['title'])}]({link}) | `{cell(e['category'])}` | {cell(e['difficulty'] or '—')} "
                f"| {cell(e['points'] if e['points'] != '' else '—')} | {cell(e['date'] or '—')} | [site ↗]({site}) |"
            )
        out.append("")
    return "\n".join(out).rstrip()


def render_readme(current, entries):
    block = f"{START}\n{readme_table(entries)}\n{END}"
    if START in current and END in current:
        head, rest = current.split(START, 1)
        _, tail = rest.split(END, 1)
        return head + block + tail
    return current.rstrip() + "\n\n## Writeups\n\n" + block + "\n"


def main():
    check = "--check" in sys.argv[1:]
    entries, problems = collect()
    for p in problems:
        print(f"warning: {p}", file=sys.stderr)

    index = json.dumps(
        {"version": 1, "repo": REPO, "branch": BRANCH, "site": SITE, "count": len(entries), "writeups": entries},
        indent=2,
        ensure_ascii=False,
    ) + "\n"
    readme_now = README.read_text(encoding="utf-8") if README.exists() else "# CTF Writeups\n"
    readme = render_readme(readme_now, entries)
    index_now = INDEX.read_text(encoding="utf-8") if INDEX.exists() else ""

    stale = [n for n, new, old in (("index.json", index, index_now), ("README.md", readme, readme_now)) if new != old]
    if check:
        if stale:
            print("out of date: " + ", ".join(stale) + " (run: python3 scripts/build_index.py)", file=sys.stderr)
            return 1
        print(f"index up to date ({len(entries)} writeups)")
        return 0

    INDEX.write_text(index, encoding="utf-8")
    README.write_text(readme, encoding="utf-8")
    print(f"indexed {len(entries)} writeup(s)" + (f"; updated {', '.join(stale)}" if stale else "; no changes"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
