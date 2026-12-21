#!/usr/bin/env python3
"""Genera index.html y work/<slug>/index.html desde _build/projects.json.
Uso: python3 _build/build.py  (desde la raíz del repo)"""
import json, html, os, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / '_build/projects.json').read_text())
P = {p['slug']: p for p in D['projects']}
SITE = 'https://diegolarios.com'
E = html.escape

def size(name, thumb=False):
    f = ROOT / 'images/work' / (name + ('-900' if thumb else '') + '.jpg')
    with Image.open(f) as im:
        return im.size

def img(name, alt, cls='', thumb=False, eager=False):
    w, h = size(name, thumb)
    src = f'/images/work/{name}{"-900" if thumb else ""}.jpg'
    lazy = '' if eager else ' loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{src}" alt="{E(alt)}" width="{w}" height="{h}"{lazy} decoding="async">'

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500&display=swap" rel="stylesheet">')

CSS = """
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-font-smoothing:antialiased}
body{margin:0;background:#fff;color:#111;font-family:Inter,system-ui,sans-serif}
a{color:#111;text-decoration:none;transition:color .2s}a:hover{color:#6B6B6B}
img{display:block;max-width:100%;height:auto}
.cap{font-size:12px;font-weight:500;letter-spacing:.04em;text-transform:uppercase}
.serif{font-family:'Instrument Serif',Georgia,serif;font-weight:400}
.mute{color:#6B6B6B}
.px{padding-left:clamp(20px,3vw,40px);padding-right:clamp(20px,3vw,40px)}
.top{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding-top:24px;padding-bottom:24px}
.top nav{display:flex;gap:28px}.top nav:last-child{justify-self:end}
.mark{font-size:26px;line-height:1;justify-self:center}
.navmob{display:none;justify-content:center;gap:22px;padding:0 20px 8px}
.cover{width:100%;height:100%;object-fit:cover}
.frame{overflow:hidden;background:#EEE}
@keyframes rise{from{opacity:0;transform:translateY(16px)}}
.rise{animation:rise 1s cubic-bezier(.2,.7,.2,1) both}
.frame img{transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
a:hover .frame img{transform:scale(1.02)}
@media (prefers-reduced-motion:reduce){.rise{animation:none}html{scroll-behavior:auto}.frame img{transition:none}}
.hero{padding-top:clamp(72px,10vw,140px);padding-bottom:clamp(56px,6vw,88px);text-align:center}
.hero h1{margin:0;font-size:clamp(64px,11vw,168px);line-height:.9;letter-spacing:-.02em}
.strip{display:flex;overflow-x:auto;scrollbar-width:none}.strip::-webkit-scrollbar{display:none}
.strip>a{flex:0 0 25%}.strip .frame{height:clamp(360px,34vw,520px)}
.strip p{margin:10px 12px 0;font-size:11px}
.h2{margin:0;font-size:clamp(40px,4.4vw,64px);line-height:1;letter-spacing:-.01em}
.workgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:40px 12px}
.workgrid .frame{aspect-ratio:4/5}
@media (max-width:1100px){.workgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
.jrow{display:grid;grid-template-columns:120px 1fr auto;gap:24px;align-items:baseline;padding:22px 0;border-top:1px solid #E2E2E2}
.jrow:last-child{border-bottom:1px solid #E2E2E2}
.wrap{max-width:1360px;margin:0 auto}
footer .mail{display:inline-block;font-size:clamp(34px,6.4vw,104px);line-height:1;letter-spacing:-.02em;margin-bottom:28px;overflow-wrap:anywhere}
.base{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;border-top:1px solid #E2E2E2;padding-top:20px}
.credits{margin:0;display:grid;grid-template-columns:auto 1fr;gap:8px 28px;font-size:14px}
.credits dd{margin:0}
.seq{display:flex;flex-direction:column;gap:12px;padding:0 clamp(12px,1.2vw,16px)}
.galeria{max-width:1120px;margin:0 auto;padding:0 clamp(20px,4vw,40px);display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,4vw,56px);align-items:start}
.galeria .col{display:flex;flex-direction:column;gap:clamp(28px,4vw,56px)}
.galeria .col:last-child{padding-top:clamp(80px,12vw,180px)}
.galeria img{width:100%;height:auto;display:block;background:#EEE}
.ficha{max-width:1120px;margin:0 auto;padding:clamp(64px,8vw,110px) clamp(20px,4vw,40px) clamp(48px,6vw,80px);display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:32px}
.ficha h1{margin:0;font-size:clamp(44px,6vw,88px);line-height:.95;letter-spacing:-.02em}
@media (max-width:760px){.galeria{gap:10px;padding:0 12px}.galeria .col{gap:10px}.galeria .col:last-child{padding-top:48px}}
.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:12px}
.seq img{width:100%}
.seq .v{max-width:min(100%,760px);margin:0 auto}
@media (max-width:760px){
 .top{grid-template-columns:1fr}.top nav{display:none}.navmob{display:flex}
 .strip>a{flex:0 0 78%}
 .jrow{grid-template-columns:68px 1fr auto;gap:14px}
}
"""

def head(title, desc, url, image, extra=''):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="Diego Larios">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}{image}">
<meta name="theme-color" content="#FFFFFF">
{extra}
{FONTS}
<style>{CSS}</style>
</head>
<body>"""

def header(home=''):
    return f"""<header class="top px">
<nav class="cap" aria-label="Main"><a href="{home}/#work">Work</a><a href="{home}/#journal">Journal</a></nav>
<a href="/" class="serif mark" aria-label="Diego Larios, home">DL</a>
<nav class="cap" aria-label="Secondary"><a href="{home}/#about">About</a><a href="{home}/#contact">Contact</a></nav>
</header>
<nav class="navmob cap" aria-label="Main"><a href="/#work">Work</a><a href="/#journal">Journal</a><a href="/#about">About</a><a href="/#contact">Contact</a></nav>"""

FOOT_BASE = """<div class="base"><span class="cap mute" style="font-size:11px">© 2026 Diego Larios</span><span class="cap mute" style="font-size:11px">Based worldwide</span></div>"""

def home():
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Diego Larios", "inLanguage": "en"},
        {"@type": "Person", "@id": SITE + "/#diego", "name": "Diego Larios", "url": SITE + "/",
         "image": SITE + "/images/work/" + D['about_photo'] + ".jpg",
         "jobTitle": "Creative director and photographer",
         "description": "Creative director and photographer, based worldwide. Founder of WD Studio.",
         "worksFor": {"@type": "Organization", "name": "WD Studio", "url": "https://wdstudio.agency/"},
         "sameAs": ["https://instagram.com/foreverrjung", "https://wdstudio.agency/"],
         "knowsAbout": ["Creative direction", "Fashion photography", "Portrait photography", "Editorial photography"]}]}
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n' + \
            f'<link rel="preload" as="image" href="/images/work/{P[D["featured"][0]]["cover"]}-900.jpg">'
    out = [head('Diego Larios — Creative direction & photography',
                'Diego Larios is a creative director and photographer, based worldwide. Editorial, portrait and fashion work.',
                SITE + '/', '/images/work/' + P[D['featured'][0]]['cover'] + '.jpg', extra), header()]
    out.append("""<main>
<section class="hero px">
<h1 class="serif rise">Diego Larios</h1>
<p class="cap mute" style="margin:24px 0 0">Creative direction · Photography</p>
</section>
<section class="strip" aria-label="Featured work">""")
    for i, s in enumerate(D['featured']):
        p = P[s]
        out.append(f'<a href="/work/{s}/"><div class="frame">{img(p["cover"], p["title"], "cover", True, i < 2)}</div><p class="cap">{E(p["title"])}</p></a>')
    out.append("""</section>
<section id="work" style="padding:clamp(96px,10vw,150px) clamp(12px,1.2vw,16px) 0">
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:16px;padding:0 clamp(8px,2vw,24px) 36px">
<h2 class="serif h2">Selected work</h2>
<p class="cap mute" style="margin:0">Editorials · Portraits · Campaigns</p>
</div>
<div class="workgrid">""")
    for p in D['projects']:
        foco = f' style="object-position:{p["focus"]}"' if p.get('focus') else ''
        out.append(f'<a href="/work/{p["slug"]}/"><div class="frame">{img(p["cover"], p["title"], "cover", True).replace("<img", "<img" + foco, 1)}</div>'
                   f'<p class="cap" style="margin:12px 0 0">{E(p["title"])}</p><p class="mute" style="margin:4px 0 0;font-size:13px">{E(p["role"])}</p></a>')
    out.append("""</div>
</section>
<section id="journal" class="wrap px" style="padding-top:clamp(120px,12vw,180px)">
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:16px;margin-bottom:28px">
<h2 class="serif h2">Journal</h2>
<a href="https://instagram.com/foreverrjung" class="cap mute">Instagram →</a>
</div>
<div>""")
    for j in D['journal']:
        out.append(f'<a class="jrow" href="{j["url"]}" rel="noopener"><span class="cap mute">{E(j["date"])}</span>'
                   f'<span class="serif" style="font-size:clamp(24px,2.4vw,34px);line-height:1.1">{E(j["title"])}</span><span class="cap">Watch</span></a>')
    out.append(f"""</div>
</section>
<section id="about" class="wrap px" style="padding-top:clamp(120px,12vw,180px);display:flex;flex-wrap:wrap;gap:clamp(32px,5vw,80px);align-items:flex-end">
<div class="frame" style="flex:0 1 420px;aspect-ratio:4/5">{img(D['about_photo'], 'Diego Larios', 'cover', True)}</div>
<div style="flex:1 1 420px;max-width:620px">
<p class="cap mute" style="margin:0 0 20px">About</p>
<p class="serif" style="margin:0 0 20px;font-size:clamp(28px,2.8vw,40px);line-height:1.15">Creative director and photographer, based worldwide.</p>
<p style="margin:0;font-size:15px;line-height:1.6;color:#555">Founder of <a href="https://wdstudio.agency" style="border-bottom:1px solid #BBB">WD Studio</a>. Available for commissions.</p>
</div>
</section>
</main>
<footer id="contact" class="px" style="padding-top:clamp(140px,14vw,200px);padding-bottom:32px">
<p class="cap mute" style="margin:0 0 20px">Commissions</p>
<a href="mailto:diego@wdstudio.agency" class="serif mail">diego@wdstudio.agency</a>
<div style="display:flex;flex-wrap:wrap;gap:12px 32px;padding-bottom:72px">
<a href="https://instagram.com/foreverrjung" class="cap">Instagram</a>
<a href="https://wdstudio.agency" class="cap">WD Studio</a>
<a href="/la-salida/" class="cap">La Salida</a>
</div>
{FOOT_BASE}
</footer>
</body>
</html>
""")
    (ROOT / 'index.html').write_text('\n'.join(out))

def project(i):
    p = D['projects'][i]
    nxt = D['projects'][(i + 1) % len(D['projects'])]
    ims = p['images']
    alt = p['title']
    out = [head(f'{p["title"]} — Diego Larios', f'{p["title"]}. {p["role"]} by Diego Larios.',
                f'{SITE}/work/{p["slug"]}/', f'/images/work/{p["cover"]}.jpg'), header()]
    cr = ''.join(f'<dt class="cap mute">{E(a)}</dt><dd>{E(b)}</dd>' for a, b in p['credits'])
    out.append(f"""<main>
<section class="ficha">
<h1 class="serif">{E(p['title'])}</h1>
<dl class="credits" style="flex:0 1 380px">{cr}</dl>
</section>
<section class="galeria" aria-label="{E(p['title'])}">""")
    cols, alto = [[], []], [0.0, 0.18]   # la derecha arranca más abajo
    for i, n in enumerate(ims):
        w, h = size(n); k = 0 if alto[0] <= alto[1] else 1
        cols[k].append(img(n, alt, eager=i < 2)); alto[k] += h / w + 0.06
    out.append(''.join('<div class="col">' + ''.join(c) + '</div>' for c in cols))
    if p.get('note'):
        out.append(f'</section><p class="serif" style="max-width:760px;margin:0 auto;padding:clamp(64px,8vw,120px) clamp(20px,4vw,40px);font-size:clamp(26px,2.6vw,36px);line-height:1.2">{E(p["note"])}</p><section>')
    out.append(f"""</section>
</main>
<nav aria-label="More work" class="px" style="padding-top:clamp(96px,10vw,150px);display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap">
<a href="/#work" class="cap mute">← All work</a>
<a href="/work/{nxt['slug']}/" style="text-align:right"><span class="cap mute" style="display:block;margin-bottom:8px">Next</span><span class="serif" style="font-size:clamp(40px,5vw,72px);line-height:1">{E(nxt['title'])} →</span></a>
</nav>
<footer class="px" style="padding-top:clamp(96px,10vw,140px);padding-bottom:32px">
<div class="base"><a href="mailto:diego@wdstudio.agency" class="cap" style="font-size:11px">diego@wdstudio.agency</a><a href="https://instagram.com/foreverrjung" class="cap" style="font-size:11px">Instagram</a><span class="cap mute" style="font-size:11px">© 2026 Diego Larios</span></div>
</footer>
</body>
</html>
""")
    d = ROOT / 'work' / p['slug']; d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text('\n'.join(out))

def sitemap():
    urls = [(SITE + '/', '1.0')] + [(f'{SITE}/work/{p["slug"]}/', '0.8') for p in D['projects']] + \
           [(SITE + '/la-salida/', '0.7'), (SITE + '/sesion/', '0.5')]
    body = '\n'.join(f'  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-21</lastmod>\n    <priority>{pr}</priority>\n  </url>' for u, pr in urls)
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '\n</urlset>\n')

if __name__ == '__main__':
    home()
    for i in range(len(D['projects'])):
        project(i)
    sitemap()
    print('built', len(D['projects']), 'projects')
