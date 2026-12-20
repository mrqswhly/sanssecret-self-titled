#!/usr/bin/env python3
"""Builds the Sans Secret content pages from one shared frame.
Run from the repo root:  python3 tools/build.py
Edit copy in tools/pages/*.html (page bodies) and tools/frame.py (header, footer)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from frame import page  # noqa: E402

PAGES = {
    # file            title                           canonical slug        nav key       body file
    "maison.html":            ("Maison",                    "maison",             "maison",      "maison"),
    "open-call.html":         ("Open Call",                 "open-call",          "call",        "open-call"),
    "journal.html":           ("Journal",                   "journal",            "",            "journal"),
    "contact.html":           ("Contact",                   "contact",            "",            "contact"),
    "mother-agency.html":     ("What Is a Mother Agency?",  "mother-agency",      "",            "mother-agency"),
    "shoot-in-morocco.html":  ("Shoot in Morocco",          "shoot-in-morocco",   "productions", "shoot-in-morocco"),
    "terms.html":             ("Terms",                     "terms",              "",            "terms"),
    "privacy.html":           ("Privacy Policy",            "privacy",            "",            "privacy"),
    "running-with-rachael.html": ("Running With Rachael",   "running-with-rachael", "productions", "running-with-rachael"),
    "dawnn.html":             ("Dawnn",                     "dawnn",              "productions", "dawnn"),
    "saint-of-desire.html":   ("Saint of Desire",           "saint-of-desire",    "productions", "saint-of-desire"),
    "heidi-pelczar.html":     ("Heidi Pelczar",             "heidi-pelczar",      "productions", "heidi-pelczar"),
}

for fn, (title, slug, nav, body) in PAGES.items():
    src = open(os.path.join(ROOT, "tools", "pages", body + ".html"), encoding="utf-8").read()
    html = page(title=title, slug=slug, nav=nav, body=src)
    if "\u2014" in html:
        sys.exit(f"Em dash found in {fn}: house rule, no em dashes.")
    open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(html)
    print("built", fn)
