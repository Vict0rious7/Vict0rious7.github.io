# vict0rious7.github.io — notes for Claude

Victor's site: plain HTML home and tool pages, plus the PokeGuidePlus guides built from Markdown. How it's built:
`README.md`. Plan and state: `Pokemon/Docs/Projects/PokeGuidePlus/` (PLAN, SESSION-BRIEF).

- **Pushing to `main` publishes the site: Victor's call.** Work on the branch `pokeguideplus`.
- Never edit `pokeguideplus/` (built output): edit `src/`, then `.venv/bin/python tools/build_guides.py`, which fails on
  a broken link or app anchor. Check desktop and phone width in the browser pane.
- `src/app-links.txt`: never remove a line (old app builds link there). A live guide's slug never changes.
- Guides quote app labels exactly as the app's source has them, and each guide says `written_for:` which app versions.
  Before changing a guide because an app changed (or the reverse): `Pokemon/Docs/MAP.md`, "If you change… check…".
- Retail only: no dumps, GodMode9, CFW or homebrew-console content (PokeGuidePlus plan).
