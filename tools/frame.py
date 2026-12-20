"""Shared head, header and footer for the Sans Secret content pages."""
S = "https://sanssecret.agency/"


def L(slug, label, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a href="{slug}.html"{c}>{label}</a>'


def header(nav):
    def a(key, href, label, cls=""):
        cur = ' aria-current="page"' if key == nav else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{href}"{c}{cur}>{label}</a>'
    return (
        '<header id="top">\n'
        '  <a class="wm" href="index.html"><img src="assets/wordmark-paper.png" alt="Sans Secret"></a>\n'
        '  <nav aria-label="Sections">'
        + a("models", "index.html", "Models")
        + a("talent", "talent.html", "Talent")
        + a("productions", "productions.html", "Productions", "opt")
        + a("maison", "maison.html", "Maison", "opt")
        + a("call", "open-call.html", "Open call")
        + "</nav>\n</header>\n"
    )


FOOTER = f"""<footer>
  <div class="wide big">No Secrets. Just Potential.</div>
  <div><p class="mono">Agencies and clients</p><p><a href="mailto:agent@sanssecret.agency">agent@sanssecret.agency</a></p><p><a href="mailto:info@sanssecret.agency">info@sanssecret.agency</a></p></div>
  <div><p class="mono">Boards</p><p><a href="index.html">Self-Titled · SS27</a></p><p><a href="talent.html">Talent</a></p><p><a href="productions.html">Productions</a></p></div>
  <div><p class="mono">Sans Secret</p><p>{L("maison","Maison")}</p><p>{L("open-call","Open call")}</p><p>{L("journal","Journal")}</p><p>{L("mother-agency","Mother Agency Guide")}</p><p>{L("contact","Contact")}</p></div>
  <div><p class="mono">Elsewhere</p><p><a href="https://www.instagram.com/sans.secret/" target="_blank" rel="noopener">Instagram ↗</a></p><p><a href="https://www.linkedin.com/company/sans-secret/" target="_blank" rel="noopener">LinkedIn ↗</a></p><p>Marrakech · Paris · New York</p></div>
  <div class="base mono"><span>Sans Secret. Sans Compromis.</span><span>© 2026 Sans Secret LLC · {L("terms","Terms")} · {L("privacy","Privacy")}</span></div>
</footer>
"""


def page(title, slug, nav, body):
    head_extra = ""
    if "<!--head:" in body:
        a = body.index("<!--head:"); b = body.index("-->", a)
        head_extra = body[a + 9:b]; body = body[:a] + body[b + 3:]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sans Secret · {title}</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{S}{slug}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v=1">
<script src="assets/embed.js?v=4"></script>{head_extra}
</head>
<body>
{header(nav)}
<main>
{body.strip()}
</main>
{FOOTER}</body>
</html>
"""
