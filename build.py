#!/usr/bin/env python3
"""
Build the static site: content/*.md -> public/*.html.

Each Markdown file starts with `title:` and `nav:` lines; the meta extension
turns those into the <title> and the highlighted menu entry. The rest of the
file is the page body.

python3 build.py
python3 -m http.server -d public 8000
"""

from __future__ import annotations

import shutil
from pathlib import Path

import markdown

SITE_NAME = "Synapse Data Analytics, LLC"
TAGLINE = "Accelerating biological discoveries with AI"
NAV = [
    ("Home", "home.html"),
    ("Services", "services.html"),
    ("Biology", "biology.html"),
    ("AI", "ai.html"),
    ("Our work", "work.html"),
    ("Team", "team.html"),
    ("Contact", "contact.html"),
]

ROOT = Path(__file__).parent
CONTENT, STATIC, OUT = ROOT / "content", ROOT / "static", ROOT / "public"

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {site}</title>
<link rel="icon" href="crow.svg">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header>
  <div class="wrap bar">
    <a class="brand" href="home.html"><img src="crow.svg" alt="" width="40" height="40"> {site}</a>
    <nav>{nav}</nav>
  </div>
  <div class="crows" aria-hidden="true"></div>
</header>
<main class="wrap">
{body}
</main>
<footer>
  <div class="crows" aria-hidden="true"></div>
  <div class="wrap">
    <p>{site} &middot; {tagline} &middot; <a href="contact.html">Contact</a></p>
  </div>
</footer>
</body>
</html>
"""


def render_nav(current_section):
    links = []
    for label, href in NAV:
        cls = ' class="active"' if label == current_section else ""
        links.append(f'<a href="{href}"{cls}>{label}</a>')
    return "\n".join(links)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC, OUT)

    for src in sorted(CONTENT.glob("*.md")):
        if src.name.startswith("."):  # emacs lock files, e.g. .#work.md
            continue
        md = markdown.Markdown(extensions=["meta", "tables", "attr_list", "md_in_html"])
        body = md.convert(src.read_text(encoding="utf-8"))
        meta = {k: v[0] for k, v in md.Meta.items()}
        page = TEMPLATE.format(
            title=meta.get("title", src.stem.title()),
            site=SITE_NAME,
            tagline=TAGLINE,
            nav=render_nav(meta.get("nav", "")),
            body=body,
        )
        (OUT / f"{src.stem}.html").write_text(page, encoding="utf-8")
        print(f"built {src.stem}.html")


if __name__ == "__main__":
    main()
