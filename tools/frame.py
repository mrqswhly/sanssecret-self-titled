"""Shared head, header and footer for the Sans Secret content pages."""
S = "https://sanssecret.agency/"


def L(slug, label, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a href="{slug}.html"{c}>{label}</a>'


def header(nav, slug):
    def a(key, href, label):
        cur = ''
        if key == nav:
            current = 'page' if href == f'{slug}.html' else 'location'
            cur = f' aria-current="{current}"'
        return f'<a href="{href}"{cur}>{label}</a>'
    return (
        '<header id="top" lang="en" dir="ltr">\n'
        '  <a class="wm" href="index.html" aria-label="Sans Secret home">'
        '<img class="desktop-logo" src="assets/wordmark-paper.png" width="1200" height="136" alt="">'
        '<img class="mobile-logo" src="assets/monogram.png" width="320" height="272" alt=""></a>\n'
        '  <nav aria-label="Sections">'
        + a("models", "index.html", "Models")
        + a("talent", "talent.html", "Talent")
        + a("productions", "productions.html", "Productions")
        + a("maison", "maison.html", "Maison")
        + a("call", "open-call.html", "Open call")
        + "</nav>\n</header>\n"
    )


FOOTER = f"""<footer lang="en" dir="ltr">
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
<link rel="canonical" href="{S}{slug}/">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v=2">
<script src="assets/embed.js?v=5"></script>{head_extra}
</head>
<body>
<a class="skip" href="#main" lang="en" dir="ltr">Skip to content</a>
{header(nav, slug)}
<main id="main" tabindex="-1">
{body.strip()}
</main>
{FOOTER}</body>
</html>
"""
