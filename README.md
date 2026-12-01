# Synapse Web

Static marketing site for Synapse Data Analytics
("Accelerating biological discoveries with AI").

Content lives in Markdown, a small Python script renders it into plain HTML,
and the result is served as static files. There is no JavaScript build step and
no framework.

## Layout

```
build.py        Static site generator (Markdown -> HTML)
content/        Page sources, one .md file per page
static/         Assets copied into public/ on every build (CSS, images)
public/         Generated output. Do not edit by hand; build.py rewrites it
```

## Requirements

- Python 3.8 or newer
- The `markdown` package

```bash
python3 -m pip install markdown
```

## Build

```bash
python3 build.py
```

The build deletes `public/`, copies `static/` into it, then renders every
`content/*.md` file to `public/<name>.html`. Example: `content/team.md` becomes
`public/team.html`.

## Run locally

Serve the generated site:

```bash
python3 -m http.server 8080 --directory public
```

Then open <http://localhost:8080>.

Any static file server works. Point it at `public/`.

## Editing pages

Each Markdown file starts with metadata lines, then the page body:

```markdown
title: Our Team
nav: Team

Page content in Markdown.
```

- `title` becomes the `<title>` tag (`<title>` is `"<title> | Synapse Data Analytics"`).
- `nav` marks the active menu entry. It must match a label in the `NAV` list in
  `build.py` (`Home`, `Biology`, `AI`, `Services`, `Products`, `Team`, `Contact`).

Supported extensions: `meta`, `tables`, `attr_list`, `md_in_html`. Use
`attr_list` to attach classes to elements, for example `{: .lead }`.

## Changing site name, tagline, or menu

The site name, tagline, navigation list, and HTML template are constants in
`build.py` (`SITE_NAME`, `TAGLINE`, `NAV`, `TEMPLATE`). Editing them changes
every page.

Files named `index.md` render to `index.html`, which is the site root.

## Deploying

Upload the contents of `public/` to any static host (Caddy, nginx, S3, GitHub
Pages, Netlify). Nothing else is needed at runtime.
