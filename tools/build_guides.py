#!/usr/bin/env python3
"""Build PokeGuidePlus: src/catalog.yaml + src/pokeguideplus/**/*.md -> pokeguideplus/**/index.html.

Pages: the hub (general pages, then every generation and game), one page per game (generated from the catalog, with
an optional intro), one page per live guide (+ its extra pages), and a forwarding page at each old URL of a page that
moved (catalog `redirects:`, kept out of the sitemap). Also rewrites the /pokeguideplus/ part of
sitemap.xml and checks every internal link and every anchor the apps link to (src/app-links.txt).

    .venv/bin/python tools/build_guides.py          # build + checks
    .venv/bin/python tools/build_guides.py --check  # checks only, writes nothing
    .venv/bin/python tools/build_guides.py --drafts DIR  # preview: every game page too, written under DIR (no sitemap)
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
PAGES_SRC = SRC / "pokeguideplus"
OUT = ROOT / "pokeguideplus"
SITE = "https://vict0rious7.github.io"
HUB = "/pokeguideplus/"
NAME = "PokeGuidePlus"
RETAILRNG = "https://retailrng.com"
DEFAULT_REPORT = "https://github.com/Vict0rious7/Vict0rious7.github.io/issues"

STATUS = {
    "retail-players": ("ok", "Tested on retail consoles by several players with these tools"),
    "retail-author": ("mid", "Tested on a retail console with these tools; not yet by other players"),
    "method-proven": ("low", "Method proven on retail; these exact steps not yet run end to end with these tools"),
    # A method many players have done on retail (retailrng's guides): no badge (Victor, 2026-12-07: a badge only where
    # no player has done it yet)
    "established": None,
}
MD_EXT = ["toc", "attr_list", "admonition", "tables", "fenced_code", "sane_lists", "md_in_html"]
MD_CFG = {"toc": {"permalink": "#", "permalink_title": "Link to this section", "toc_depth": "2"}}


def esc(s):
    return html.escape(str(s), quote=True)


def inline_md(s):
    out = markdown.markdown(str(s))
    return out[3:-4] if out.startswith("<p>") and out.endswith("</p>") else out


def read_src(path):
    if not path.exists():
        return {}, ""
    text = path.read_text(encoding="utf-8")
    meta = {}
    if text.startswith("---\n"):
        head, text = text[4:].split("\n---\n", 1)
        meta = yaml.safe_load(head) or {}
    return meta, text


# ------------------------------------------------------------------ catalog walk

def games(catalog):
    for gen in catalog["gens"]:
        for game in gen["games"]:
            yield gen, game


def guides_of(catalog, game):
    """The game's own guides, then guides of other games that list it in `also`."""
    own = list(game.get("guides") or [])
    for _, other in games(catalog):
        if other is not game:
            own += [dict(g, home=other) for g in other.get("guides") or [] if game["slug"] in g.get("also", [])]
    return own


def guide_url(game, g):
    return f"{HUB}{(g.get('home') or game)['slug']}/{g['slug']}/"


DRAFTS = False


def collect(catalog):
    pages = [{"kind": "hub", "url": HUB, "src": PAGES_SRC / "index.md", "title": NAME, "crumbs": []}]
    for e in catalog["general"]:
        if e.get("live"):
            pages.append({"kind": "general", "url": f"{HUB}{e['slug']}/", "src": PAGES_SRC / f"{e['slug']}.md",
                          "title": e["title"], "entry": e, "crumbs": [(NAME, HUB)]})
    for gen, game in games(catalog):
        live = [g for g in guides_of(catalog, game) if g.get("live")]
        if not live and not (DRAFTS and guides_of(catalog, game)):
            continue
        game_url = f"{HUB}{game['slug']}/"
        crumbs = [(NAME, HUB), (gen["title"], f"{HUB}#{gen['id']}")]
        pages.append({"kind": "game", "url": game_url, "src": PAGES_SRC / game["slug"] / "index.md",
                      "title": game["title"], "game": game, "gen": gen, "crumbs": crumbs})
        for g in game.get("guides") or []:
            if not g.get("live"):
                continue
            base = guide_url(game, g)
            gcrumbs = crumbs + [(game["title"], game_url)]
            group = [{"kind": "guide", "url": base, "src": PAGES_SRC / game["slug"] / g["slug"] / "index.md",
                      "title": g["title"], "entry": g, "game": game, "crumbs": gcrumbs}]
            for p in g.get("pages", []):
                group.append({"kind": "guide", "url": f"{base}{p['slug']}/", "title": p["title"], "entry": g, "game": game,
                              "src": PAGES_SRC / game["slug"] / g["slug"] / f"{p['slug']}.md",
                              "crumbs": gcrumbs + [(g["title"], base)]})
            if len(group) > 1:
                for i, p in enumerate(group):
                    p.update(group=group, prev=group[i - 1] if i else None, next=group[i + 1] if i + 1 < len(group) else None)
            pages += group
    return pages


# ------------------------------------------------------------------ generated blocks

def card(href, title, summary, meta=""):
    inner = f'<div><h3>{esc(title)}</h3><p>{esc(summary)}</p>{meta}</div>'
    if href:
        return f'<a class="card guide" href="{href}">{inner}</a>'
    return f'<div class="card guide planned" aria-disabled="true">{inner}</div>'


def hub_blocks(catalog):
    out = ['<section class="hub-section" id="start"><h2>Start here</h2><div class="cards two">']
    for e in catalog["general"]:
        href = f"{HUB}{e['slug']}/" if e.get("live") else None
        out.append(card(href, e["title"], e["summary"], "" if href else '<p class="tag">In progress</p>'))
    out.append('</div></section>\n<div id="games">')
    for gen in catalog["gens"]:
        out.append(f'<section class="hub-section" id="{esc(gen["id"])}"><h2>{esc(gen["title"])}</h2><div class="cards two">')
        for game in gen["games"]:
            gl = guides_of(catalog, game)
            live = [g for g in gl if g.get("live")]
            if live:
                tag = f'<p class="tag live">{len(live)} guide{"s" if len(live) > 1 else ""}</p>'
            elif gl:
                tag = '<p class="tag">In progress</p>'
            else:
                tag = '<p class="tag">Not covered yet</p>'
            out.append(card(f"{HUB}{game['slug']}/" if live or (DRAFTS and gl) else None, game["title"], game["platform"], tag))
        out.append("</div></section>")
    out.append("</div>")
    return "\n".join(out)


def game_blocks(catalog, game):
    gl = guides_of(catalog, game)
    out = []
    for level, label in catalog["levels"].items():
        rows = [g for g in gl if g["level"] == level]
        if not rows:
            continue
        out.append(f'<h2 id="{level}">{esc(label)}</h2><ul class="guide-list">')
        for g in rows:
            if g.get("live"):
                out.append(f'<li><a class="t" href="{guide_url(game, g)}">{esc(g["title"])}</a><span class="s">{esc(g["summary"])}</span></li>')
            else:
                out.append(f'<li class="planned"><span class="t">{esc(g["title"])}</span><span class="tag">In progress</span>'
                           f'<span class="s">{esc(g["summary"])}</span></li>')
        out.append("</ul>")
    return "\n".join(out)


def facts_box(page, meta, catalog):
    g = page.get("entry") if page["kind"] == "guide" else None
    rows = []
    if g:
        rows.append(("Game", f'{page["game"]["title"]} ({page["game"]["platform"]})'))
        rows.append(("Level", catalog["levels"][g["level"]]))
        if g.get("tools"):
            rows.append(("Tools", g["tools"]))
    rows += list((meta.get("facts") or {}).items())
    status = meta.get("status")
    if status is not None and status not in STATUS:
        raise SystemExit(f"{page['url']}: unknown status {status!r}")
    status = status if status and STATUS[status] else None
    if not rows and not status:
        return ""
    out = ['<div class="facts">']
    if status:
        cls, text = STATUS[status]
        out.append(f'<p class="status {cls}">{esc(text)}</p>')
    if rows:
        out.append("<dl>" + "".join(f"<dt>{esc(k)}</dt><dd>{inline_md(v)}</dd>" for k, v in rows) + "</dl>")
    out.append("</div>")
    return "\n".join(out)


def guide_nav(page):
    if "group" not in page:
        return "", ""
    items = []
    for i, p in enumerate(page["group"]):
        cur = ' aria-current="page"' if p is page else ""
        items.append(f'<li><a href="{p["url"]}"{cur}>{esc("Overview" if i == 0 else p["title"])}</a></li>')
    top = f'<nav class="guide-pages" aria-label="Pages of this guide"><ol>{"".join(items)}</ol></nav>'
    links = []
    if page["prev"]:
        links.append(f'<a class="prev" href="{page["prev"]["url"]}">← {esc(page["prev"]["title"])}</a>')
    if page["next"]:
        links.append(f'<a class="next" href="{page["next"]["url"]}">{esc(page["next"]["title"])} →</a>')
    return top, f'<nav class="prevnext" aria-label="Previous and next page">{"".join(links)}</nav>'


# ------------------------------------------------------------------ page

def render(page, catalog):
    meta, body = read_src(page["src"])
    md = markdown.Markdown(extensions=MD_EXT, extension_configs=MD_CFG)
    content = md.convert(body)
    kind, entry, title = page["kind"], page.get("entry"), page["title"]
    if kind == "hub":
        content += hub_blocks(catalog)
    elif kind == "game":
        content += game_blocks(catalog, page["game"])

    if kind == "hub":
        full_title = f"{NAME}: Pokémon RNG guides for retail consoles"
    elif kind == "game":
        full_title = f"{title} RNG guides · {NAME}"
    elif page.get("group") and page is not page["group"][0]:
        full_title = f"{title} · {entry['title']} ({page['game']['title']}) · {NAME}"
    elif kind == "guide":
        full_title = f"{title} · {page['game']['title']} RNG · {NAME}"
    else:
        full_title = f"{title} · {NAME}"
    first = page is (page.get("group") or [page])[0]
    lead = meta.get("lead") or ((entry or {}).get("summary") if first else "")
    if kind == "game" and not lead:
        lead = f"Step-by-step RNG manipulation guides for {title} ({page['game']['platform']})."
    desc = meta.get("description") or lead or ""

    crumbs = page["crumbs"]
    crumb_html = ""
    if crumbs:
        parts = [f'<a href="{u}">{esc(t)}</a>' for t, u in crumbs] + [f'<span aria-current="page">{esc(title)}</span>']
        crumb_html = f'<nav class="crumbs" aria-label="Breadcrumb">{" › ".join(parts)}</nav>'
    toc = f'<nav class="toc" aria-label="On this page"><p>On this page</p>{md.toc}</nav>' if meta.get("toc") else ""
    top_nav, bottom_nav = guide_nav(page)

    foot = []
    if entry and entry.get("based_on") and kind == "guide":
        src_url = RETAILRNG + entry["based_on"].replace(" ", "%20")
        foot.append(f'Covers the method of the <a href="{esc(src_url)}">retailrng.com guide</a>, rewritten for '
                    f'PokeFinderPlus and PokeTimerPlus.')
    if meta.get("credit"):  # front matter, one line of inline Markdown (whose method this is, when not retailrng's)
        foot.append(re.sub(r"^<p>|</p>$", "", markdown.markdown(str(meta["credit"])).strip()))
    if meta.get("written_for"):
        foot.append(f"Written for {esc(meta['written_for'])}.")
    if meta.get("checked"):
        foot.append(f"Last checked {esc(meta['checked'])}.")
    if kind != "hub":
        foot.append(f'Found a mistake? <a href="{esc(meta.get("report", DEFAULT_REPORT))}">Open an issue</a>.')

    ld = [{"@context": "https://schema.org", "@type": "WebSite" if kind == "hub" else "Article",
           "name" if kind == "hub" else "headline": NAME if kind == "hub" else title, "description": desc,
           "url": SITE + page["url"], "author": {"@type": "Person", "name": "Vict0rious7", "url": "https://github.com/Vict0rious7"}}]
    if meta.get("checked"):
        ld[0]["dateModified"] = str(meta["checked"])
    if crumbs:
        trail = list(crumbs) + [(title, page["url"])]
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": t, "item": SITE + u} for i, (t, u) in enumerate(trail)]})
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)

    body_class = f"guide-page kind-{kind}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{page['url']}">
<meta property="og:type" content="{'website' if kind == 'hub' else 'article'}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{SITE}{page['url']}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="/img/pokeguideplus.svg">
<link rel="stylesheet" href="/style.css">
<link rel="stylesheet" href="/guides.css">
{ld_html}
</head>
<body class="{body_class}">
<header class="site"><a class="brand" href="{HUB}">{NAME}</a><nav aria-label="Site"><a href="{HUB}#start">Start here</a><a href="{HUB}#games">Games</a><a href="/">Tools</a></nav></header>
<main>
{crumb_html}
<h1>{esc(title)}</h1>
{f'<p class="lead">{esc(lead)}</p>' if lead else ''}
{facts_box(page, meta, catalog)}
{top_nav}
{toc}
{content}
{bottom_nav}
{f'<p class="pagemeta">{" ".join(foot)}</p>' if foot else ''}
</main>
<footer><p>PokeGuidePlus by <a href="https://github.com/Vict0rious7">Vict0rious7</a>, with <a href="/pokefinderplus/">PokeFinderPlus</a> and <a href="/poketimerplus/">PokeTimerPlus</a>. Many methods here were first documented by the authors of <a href="{RETAILRNG}/authors/">retailrng.com</a>.</p><p>Pokémon is a trademark of Nintendo, Creatures Inc. and GAME FREAK inc. These guides are fan-made and not affiliated with or endorsed by them.</p></footer>
</body>
</html>
"""


def render_redirect(old, new):
    """A page left at a moved page's old URL: forwards to the new one, keeping the #anchor."""
    to = SITE + new
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved · {NAME}</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{to}">
<meta http-equiv="refresh" content="0; url={new}">
<script>location.replace({json.dumps(new)} + location.hash)</script>
</head>
<body>
<p>This page moved to <a href="{new}">{to}</a>.</p>
</body>
</html>
"""


# ------------------------------------------------------------------ checks and output

def ids_in(doc):
    return set(re.findall(r'\bid="([^"]+)"', doc))


def check(built, redirects):
    errors = []
    for old, new in redirects.items():
        if new not in built or new in redirects:
            errors.append(f"redirect {old} -> {new}: no such page")
    for url, doc in built.items():
        for href in re.findall(r'href="(/pokeguideplus/[^"]*|#[^"]+)"', doc):
            target, _, frag = href.partition("#")
            target = redirects.get(target or url, target or url)
            if target not in built:
                errors.append(f"{url}: link to missing page {href}")
            elif frag and frag not in ids_in(built[target]):
                errors.append(f"{url}: link to missing anchor {href}")
    for line in (SRC / "app-links.txt").read_text(encoding="utf-8").splitlines():
        line = line.split("  #", 1)[0].strip()
        if not line or line.startswith("#"):
            continue
        target, _, frag = line.partition("#")
        doc = built.get(redirects.get(target, target))
        static = ROOT / target.strip("/") / "index.html"
        if doc is None and target.endswith("/") and static.is_file():
            doc = static.read_text(encoding="utf-8")  # a plain page (an app's own page, e.g. /pokegiftplus/)
        if doc is None:
            errors.append(f"app-links: missing page {line}")
        elif frag and frag not in ids_in(doc):
            errors.append(f"app-links: missing anchor {line}")
    return errors


def write_sitemap(urls):
    path = ROOT / "sitemap.xml"
    lines = [l for l in path.read_text(encoding="utf-8").splitlines() if HUB not in l]
    end = lines.index("</urlset>")
    lines[end:end] = [f"  <url><loc>{SITE}{u}</loc></url>" for u in urls]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    global DRAFTS
    only_check = "--check" in sys.argv
    root = ROOT
    if "--drafts" in sys.argv:
        DRAFTS = True
        root = Path(sys.argv[sys.argv.index("--drafts") + 1]).resolve()
    catalog = yaml.safe_load((SRC / "catalog.yaml").read_text(encoding="utf-8"))
    pages = collect(catalog)
    missing = [str(p["src"].relative_to(ROOT)) for p in pages if p["kind"] != "game" and not p["src"].exists()]
    if missing:
        sys.exit("Live pages without a source file:\n  " + "\n  ".join(missing))
    built = {p["url"]: render(p, catalog) for p in pages}
    redirects = catalog.get("redirects") or {}
    clash = [old for old in redirects if old in built]
    if clash:
        sys.exit("Redirect from a page that exists: " + ", ".join(clash))
    built.update({old: render_redirect(old, new) for old, new in redirects.items()})
    errors = check(built, redirects)
    for e in errors:
        print("ERROR", e)
    if errors:
        sys.exit(1)
    if not only_check:
        out = root / OUT.relative_to(ROOT)
        if out.exists():
            shutil.rmtree(out)
        for url, doc in built.items():
            if DRAFTS:
                doc = doc.replace("<main>", '<main><p class="draftnote">Draft preview: game pages without a live guide are not published.</p>', 1)
            dest = root / url.strip("/") / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(doc, encoding="utf-8")
        if not DRAFTS:
            write_sitemap([u for u in built if u not in redirects])
    print(f"{'Checked' if only_check else 'Built'} {len(built) - len(redirects)} pages and {len(redirects)} redirect{'' if len(redirects) == 1 else 's'}, "
          "all links and app anchors resolve.")


if __name__ == "__main__":
    main()
