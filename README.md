# Sans Secret · Self-Titled SS27

The design behind every page of sanssecret.agency. Each Readymag page holds one full-screen Code widget that loads a file from here in an iframe.

- `index.html`: Models (the Field and the Board)
- `talent.html`: Talent one-sheets
- `productions.html`: Productions
- Content pages (`maison`, `open-call`, `contact`, `journal`, `mother-agency`, `shoot-in-morocco`, `terms`, `privacy`, `dawnn`, `saint-of-desire`, `running-with-rachael`, `heidi-pelczar`): built from `tools/pages/` with `python3 tools/build.py`. Edit the source in `tools/`, not the built file.
- `assets/site.css`: shared styles for the content pages
- `assets/embed.js`: hands page and mail links to the Readymag page
- `assets/`, `talent/`: images

Push to main and GitHub Pages serves it. Pages caches for about 10 minutes; bump the `?v=` numbers when a change must show at once. Nothing here is indexed; the Readymag pages are the canonical ones.
