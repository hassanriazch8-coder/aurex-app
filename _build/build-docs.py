#!/usr/bin/env python3
"""Turn the markdown in docs/ into real web pages.

GitHub Pages serves a .md file as text/markdown, so a browser shows raw
markdown and a search engine indexes a page with no title. These three
documents are the install guide, the full guide and the FAQ: the pages a
buyer reads before they trust the app with their machine. They get to be
real pages.

Run from the repo root:  python3 _build/build-docs.py
Needs pandoc (~/.local/bin/pandoc).
"""

import html
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://hassanriazch8-coder.github.io/aurex-app"
RELEASE = "https://github.com/hassanriazch8-coder/aurex-app/releases/latest"

# slug -> (nav label, meta description, og image alt)
PAGES = {
    "install-windows": (
        "Windows",
        "Step by step: download Sovaurex for Windows, what SmartScreen will say, "
        "what it asks for on first run, how long the one-time setup takes, and how to remove it.",
    ),
    "install-linux": (
        "Linux",
        "Step by step: download the Sovaurex installer for Zorin OS or Ubuntu, run it, set up Sovaurex on its "
        "Setup page, switch on the screen features, and how to update or remove it.",
    ),
    "guide": (
        "Guide",
        "What every part of Sovaurex is for and how to use it: chat, the work folder, Hands, "
        "Eyes, memory, automations, voice, and what it costs to run on your own key.",
    ),
    "faq": (
        "FAQ",
        "Straight answers about Sovaurex: what it can reach, what it cannot, how to stop it, "
        "where your data goes, what the key costs, and what is not finished on Windows yet.",
    ),
    "privacy": (
        "Privacy",
        "The Sovaurex privacy policy: what stays on your computer, the few things that leave it and where "
        "they go, and how to delete everything. This is the page the Microsoft Store listing links to.",
    ),
}
# A page whose text lives somewhere other than docs/<slug>.md. The privacy policy is the one that ships
# inside the app (app-package/legal/PRIVACY.md in the Aurex repo), copied to the root as PRIVACY.md.
SOURCES = {"privacy": ROOT / "PRIVACY.md"}


def pandoc(md: Path) -> str:
    exe = shutil.which("pandoc") or str(Path.home() / ".local/bin/pandoc")
    out = subprocess.run(
        [exe, "-f", "gfm", "-t", "html5", "--no-highlight", str(md)],
        capture_output=True, text=True, encoding="utf-8",
    )
    if out.returncode:
        sys.exit(f"pandoc failed on {md.name}: {out.stderr.strip()}")
    return out.stdout


def slugify(text: str) -> str:
    """Match the anchors GitHub makes, so the hand-written contents lists keep working."""
    s = re.sub(r"<[^>]+>", "", text)
    s = html.unescape(s).lower()
    s = re.sub(r"[^\w\s-]", "", s)
    return re.sub(r"[\s_]+", "-", s).strip("-")


def shell(slug: str, title: str, desc: str, body: str, toc: str) -> str:
    here = ' class="here"'
    nav = "".join(
        '      <a{} href="{}.html">{}</a>\n'.format(here if s == slug else "", s, label)
        for s, (label, _) in PAGES.items()
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Sovaurex</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}/docs/{slug}.html">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0a1012">
<meta name="author" content="Hassan Riaz">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Sovaurex">
<meta property="og:url" content="{SITE}/docs/{slug}.html">
<meta property="og:title" content="{html.escape(title)} | Sovaurex">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}/assets/aurex-og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="../assets/aurex.svg">
<link rel="apple-touch-icon" href="../assets/aurex-180.png">
<link rel="preload" href="../assets/fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/docs.css">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"TechArticle",
 "headline":{json_s(title)},"description":{json_s(desc)},
 "url":"{SITE}/docs/{slug}.html",
 "author":{{"@type":"Person","name":"Hassan Riaz"}},
 "dateModified":"{date.today().isoformat()}",
 "about":{{"@type":"SoftwareApplication","name":"Sovaurex","operatingSystem":"Windows 10, Windows 11, Linux"}},
 "isPartOf":{{"@type":"WebSite","name":"Sovaurex","url":"{SITE}/"}}}}
</script>
</head>
<body>

<header class="nav">
  <div class="wrap">
    <a class="brand" href="../"><img src="../assets/aurex.svg" alt="" width="26" height="26">Sovaurex</a>
    <nav>
{nav}      <a class="btn-go" href="{RELEASE}">Download</a>
    </nav>
  </div>
</header>

<main class="doc">
  <article>
{body}
  </article>
{toc}
</main>

<footer>
  <div class="wrap">
    <a href="install-windows.html">Install on Windows</a>
    <a href="install-linux.html">Install on Linux</a>
    <a href="guide.html">The full guide</a>
    <a href="faq.html">FAQ</a>
    <a href="privacy.html">Privacy</a>
    <a href="../LICENCE-AGREEMENT.md">Licence</a>
    <a href="../NOTICES.md">Notices</a>
    <a href="mailto:hassanriazch@gmail.com">hassanriazch@gmail.com</a>
    <p class="made">Made by Hassan Riaz. Built on Claude Code.</p>
  </div>
</footer>

</body>
</html>
"""


def json_s(text: str) -> str:
    import json
    return json.dumps(text)


def build(slug: str) -> None:
    label, desc = PAGES[slug]
    md = SOURCES.get(slug) or ROOT / "docs" / f"{slug}.md"
    body = pandoc(md)

    # pandoc leaves headings bare; give them the anchors the contents lists point at.
    heads: list[tuple[int, str, str]] = []

    def anchor(m: re.Match) -> str:
        level, given, text = int(m.group(1)), m.group(2), m.group(3)
        sid = given or slugify(text)
        heads.append((level, sid, text))
        link = "" if level == 1 else f'<a class="hash" href="#{sid}" aria-label="Link to this section">#</a>'
        return f'<h{level} id="{sid}">{text}{link}</h{level}>'

    body = re.sub(r'<h([1-6])(?:\s+id="([^"]*)")?[^>]*>(.*?)</h\1>', anchor, body, flags=re.S)

    # Links between the documents now go to the pages, not the raw files.
    for other in PAGES:
        body = body.replace(f'href="{other}.md"', f'href="{other}.html"')
        body = body.replace(f'href="docs/{other}.md"', f'href="{other}.html"')
    body = body.replace('href="../README.md"', 'href="../"')

    title = next((t for lvl, _, t in heads if lvl == 1), label)
    title = re.sub(r"<[^>]+>", "", title)

    # The first h1 becomes the page heading; the hand-written contents list under it
    # is replaced by the sidebar, so drop it on wide screens via the class.
    tops = [(sid, re.sub(r"<[^>]+>", "", t)) for lvl, sid, t in heads if lvl == 2]
    toc = ""
    if len(tops) > 3:
        items = "".join(f'      <li><a href="#{s}">{html.escape(t)}</a></li>\n' for s, t in tops)
        toc = (
            '  <nav class="toc" aria-label="On this page">\n'
            "    <p>On this page</p>\n    <ul>\n" + items + "    </ul>\n  </nav>\n"
        )

    body = "\n".join("    " + line for line in body.strip().splitlines())
    out = ROOT / "docs" / f"{slug}.html"
    out.write_text(shell(slug, title, desc, body, toc), encoding="utf-8")
    print(f"  {out.relative_to(ROOT)}  ({len(tops)} sections)")


def sitemap() -> None:
    today = date.today().isoformat()
    urls = [("/", "1.0", "weekly")] + [
        (f"/docs/{s}.html", "0.8", "monthly") for s in PAGES
    ]
    body = "".join(
        f"  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{today}</lastmod>\n"
        f"    <changefreq>{c}</changefreq>\n    <priority>{pr}</priority>\n  </url>\n"
        for p, pr, c in urls
    )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body + "</urlset>\n",
        encoding="utf-8",
    )
    print(f"  sitemap.xml  ({len(urls)} urls)")


if __name__ == "__main__":
    print("docs:")
    for s in PAGES:
        build(s)
    sitemap()
