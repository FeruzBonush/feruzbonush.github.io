"""Builds the portfolio as one static page.   Usage:  python build.py   ->  dist/index.html
Only the Python standard library is needed."""
from datetime import date
from html import escape as e
from pathlib import Path

from content import PROFILE as P

CSS = """
:root{--bg:#FBEEE6;--surface:#FFF8F3;--text:#3A2037;--muted:#6E5568;--berry:#B0305A;--gold:#E7A33E;--line:#E6CFC8;--chip:#F5DDD3;color-scheme:light}
@media(prefers-color-scheme:dark){:root{--bg:#231522;--surface:#2E1C2D;--text:#F6E6DE;--muted:#C7AEBD;--berry:#F08AA8;--gold:#F0B95A;--line:#4A3248;--chip:#3B2639;color-scheme:dark}}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font:400 1.0625rem/1.65 Figtree,system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--berry);text-underline-offset:3px}
a:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:4px}
h1,h2,h3{font-family:"Young Serif",Georgia,"Times New Roman",serif;font-weight:400;line-height:1.15;margin:0}
h1{font-size:clamp(2.4rem,8vw,4.4rem);letter-spacing:-.01em}
h2{font-size:clamp(1.5rem,4vw,1.9rem);margin-bottom:1rem}
h3{font-size:1.25rem;margin-bottom:.3rem}
p{margin:0 0 1rem;max-width:62ch}
.wrap{max-width:1080px;margin:0 auto;padding:1.25rem}
.grid{display:grid;gap:1rem;grid-template-columns:repeat(4,1fr)}
.tile{background:var(--surface);border:1px solid var(--line);border-radius:22px;padding:1.6rem;grid-column:span 2;animation:up .6s both;transition:transform .25s,border-color .25s}
.tile:hover{transform:translateY(-3px);border-color:var(--berry)}
.s1{grid-column:span 1}.s3{grid-column:span 3}.s4{grid-column:span 4}
.hero{display:flex;flex-direction:column;justify-content:space-between;gap:1.5rem}
.tag{font-size:clamp(1.1rem,3vw,1.35rem);color:var(--muted);max-width:30ch;margin:1.1rem 0 1.5rem}
.btns{display:flex;gap:.7rem;flex-wrap:wrap}
.btn{display:inline-block;padding:.7rem 1.25rem;border-radius:999px;font-weight:600;text-decoration:none;border:2px solid var(--berry)}
.btn.fill{background:var(--berry);color:var(--bg)}
.btn:hover{filter:brightness(1.1)}
.band{height:18px;border-radius:9px;background:
 linear-gradient(135deg,var(--berry) 25%,transparent 25%) -9px 0/18px 18px,
 linear-gradient(225deg,var(--berry) 25%,transparent 25%) -9px 0/18px 18px,
 linear-gradient(315deg,var(--gold) 25%,transparent 25%) 0 0/18px 18px,
 linear-gradient(45deg,var(--gold) 25%,transparent 25%) 0 0/18px 18px}
.facts{list-style:none;margin:0;padding:0;display:grid;gap:.8rem}
.facts li{display:flex;gap:.6rem;align-items:baseline}
.dot{flex:none;width:.7rem;height:.7rem;border-radius:50%;background:var(--gold)}
.lead{font-size:1.15rem}
.small{font-size:.95rem;color:var(--muted)}
.chips{display:flex;flex-wrap:wrap;gap:.55rem;margin:0 0 1.1rem;padding:0;list-style:none}
.chips li{background:var(--chip);padding:.4rem .9rem;border-radius:999px;font-weight:500}
.chips.big li{font-size:1.05rem;padding:.55rem 1.1rem}
.chips.tools li{background:none;border:1px solid var(--line);font-size:.92rem;color:var(--muted)}
.badge{display:inline-block;font-size:.85rem;font-weight:600;background:var(--gold);color:#3A2037;padding:.15rem .7rem;border-radius:999px;margin-bottom:.7rem}
.wip{background:none;border:2px dashed var(--berry)}
.tile ul.pts{margin:.6rem 0 1rem;padding-left:1.1rem}
.tile ul.pts li{margin-bottom:.35rem}
.certs{list-style:none;margin:0;padding:0;display:grid;gap:.9rem}
.certs strong{font-family:"Young Serif",Georgia,serif;font-weight:400;font-size:1.15rem;display:block}
.contact{background:var(--berry);border-color:var(--berry);color:var(--bg)}
.contact a{color:var(--bg)}
.contact .mail{font-family:"Young Serif",Georgia,serif;font-size:clamp(1.25rem,4.5vw,1.8rem);word-break:break-word}
.links{display:flex;gap:1.4rem;flex-wrap:wrap;margin-top:1.1rem;font-weight:600}
footer{padding:1.5rem .25rem 2.5rem;color:var(--muted);font-size:.9rem}
@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@media(max-width:900px){.grid{grid-template-columns:repeat(2,1fr)}.s3,.s4{grid-column:span 2}.s2{grid-column:span 1}.s1{grid-column:span 2}}
@media(max-width:600px){.grid{grid-template-columns:1fr}.tile,.s1,.s2,.s3,.s4{grid-column:span 1}}
@media(prefers-reduced-motion:reduce){.tile{animation:none;transition:none}html{scroll-behavior:auto}}
"""


def link(url, text, cls=""):
    return f'<a class="{cls}" href="{e(url)}" target="_blank" rel="noopener">{e(text)}</a>'


def chips(items, cls=""):
    return f'<ul class="chips {cls}">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"


def bullets(items):
    return '<ul class="pts">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>" if items else ""


tiles = []  # (span class, extra class, inner html)

tiles.append(("s3", "hero", f'''
<div><h1>{e(P["name"])}</h1><p class="tag">{e(P["tagline"])}</p>
<div class="btns"><a class="btn fill" href="mailto:{e(P["email"])}">Email me</a>
{link(P["github"], "See my GitHub", "btn")}{link(P["linkedin"], "LinkedIn", "btn")}</div></div>
<div class="band" aria-hidden="true"></div>'''))

tiles.append(("s1", "", f'''<h2>At a glance</h2><ul class="facts">
<li><span class="dot"></span>Open to junior and mid-level data scientist roles</li>
<li><span class="dot"></span>{e(P["location"])}</li>
<li><span class="dot"></span>{e(P["languages"])}</li></ul>'''))

about = "".join(f'<p class="{"lead" if i == 0 else ""}">{e(t)}</p>' for i, t in enumerate(P["about"]))
tiles.append(("s2", "", f"<h2>About me</h2>{about}"))

tiles.append(("s2", "", f'<h2>What I work with</h2>{chips(P["skills"], "big")}<p class="small">Day-to-day tools</p>{chips(P["tools"], "tools")}'))

for pr in P["projects"]:
    wip = pr["status"].lower() == "in progress"
    text = f'<p class="small">{e(pr["text"])}</p>' if pr["text"] else ""
    btn = link(pr["link"], "View on GitHub") if pr["link"] else ""
    tiles.append(("s2", "wip" if wip else "",
                  f'<span class="badge">{e(pr["status"])}</span><h3>{e(pr["title"])}</h3>{text}{bullets(pr["bullets"])}{btn}'))

for ed in P["education"]:
    tiles.append(("s2", "", f'<h3>{e(ed["degree"])}</h3><p class="small">{e(ed["school"])}, {e(ed["years"])}</p><p>{e(ed["focus"])}</p>'))

cert_items = "".join(
    f'<li><strong>{e(c["issuer"])}</strong><span class="small">{e(c["name"])}</span> '
    f'{link(c["link"], "Verify") if c["link"] else ""}</li>' for c in P["certificates"])
tiles.append(("s2", "", f'<h2>Certificates</h2><ul class="certs">{cert_items}</ul>'))

tiles.append(("s2", "contact", f'''<h2>Let’s talk</h2>
<p>I’m looking for a junior or mid-level data scientist role. The quickest way to reach me is email.</p>
<a class="mail" href="mailto:{e(P["email"])}">{e(P["email"])}</a>
<div class="links">{link(P["linkedin"], "LinkedIn")}{link(P["github"], "GitHub")}</div>'''))

grid = "\n".join(
    f'<section class="tile {span} {extra}" style="animation-delay:{i * 70}ms">{inner}</section>'
    for i, (span, extra, inner) in enumerate(tiles))

title = f'{P["name"]} | Data Scientist'
page = (
    '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
    f'<title>{e(title)}</title>\n'
    f'<meta name="description" content="Portfolio of {e(P["name"])}, an aspiring junior to mid-level data scientist with an MSc in AI Strategy in Business.">\n'
    '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 100 100\'%3E%3Ctext y=\'.9em\' font-size=\'90\'%3E📊%3C/text%3E%3C/svg%3E">\n'
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Young+Serif&display=swap" rel="stylesheet">\n'
    f'<style>{CSS}</style>\n</head>\n<body>\n<main class="wrap">\n<div class="grid">\n{grid}\n</div>\n'
    f'<footer>© {date.today().year} {e(P["name"])}</footer>\n</main>\n</body>\n</html>\n'
)

out = Path(__file__).parent / "dist"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(page, encoding="utf-8")
(out / ".nojekyll").touch()
print(f"Built {out / 'index.html'} ({len(page) // 1024} KB)")
