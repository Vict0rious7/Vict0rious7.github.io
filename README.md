# vict0rious7.github.io

Home page for Vict0rious7's Pokémon tools: https://vict0rious7.github.io/

Plain HTML, served by GitHub Pages from `main`: pushing to `main` publishes the site.

- Home page `index.html`: one card per project (PokeFinderPlus, PokeTimerPlus, PokeGuidePlus, PokeGiftPlus, the availability checker). The availability checker lives in its own repository (`/Pokemon-availability-checker/`).
- The plain pages (`index.html`, `pokefinderplus/`, `poketimerplus/`, `pokegiftplus/`, `nds-mystery-gift/` (the old v1 server), `404.html`) share `style.css` and a hand-written header with a Tools / Guides nav: change it in each page.
- After adding a plain page, list it in `sitemap.xml` (the guide builder rewrites only the `/pokeguideplus/` part).
- `google16de7f78c52eb6e3.html` verifies the site in Google Search Console: keep it.

## PokeGuidePlus (`/pokeguideplus/`)

Retail RNG guides for PokeFinderPlus and PokeTimerPlus, live at https://vict0rious7.github.io/pokeguideplus/. The guides are built from Markdown; never edit `pokeguideplus/**/index.html` by hand.

- Sources: `src/pokeguideplus/<section>/<guide>/index.md` (+ `<page>.md` for multi-page guides), front matter in YAML. `credit:` (one line of inline Markdown) credits a method that isn't retailrng's, in the grey line at the bottom of the page.
- `src/catalog.yaml`: every guide, live or not, by generation and game. Only `live: true` guides are built; a game page is built once it has one.
- A live page that moves keeps its old URL: add `old: new` under `redirects:` in the catalog (never remove one). The build writes a page at the old URL that forwards, `#anchor` included.
- `src/app-links.txt`: every guide URL an app links to. Never remove a line: old app builds keep those links.
- Build (also rewrites the guide part of `sitemap.xml` and fails on any broken internal link or app anchor):

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # once
.venv/bin/python tools/build_guides.py
.venv/bin/python tools/build_guides.py --drafts /some/other/folder   # review every game page; never into this repo
```
