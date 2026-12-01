"""Builds the portfolio as one static page.   Usage:  python build.py   ->  index.html
Only the Python standard library is needed."""
from datetime import date
from html import escape as e
from pathlib import Path

from content import PROFILE as P

CSS = """
:root{--bg:#FFF3EA;--glass:rgba(255,255,255,.62);--text:#2E1A2B;--muted:#6A5266;--accent:#C2255C;--on-accent:#fff;--gold:#F2A93B;--coral:#E0522D;--line:rgba(194,37,92,.16);--chip:rgba(194,37,92,.09);--glow:rgba(194,37,92,.38);--spot:rgba(244,115,59,.18);--b1:rgba(244,115,59,.28);--b2:rgba(194,37,92,.18);--b3:rgba(242,169,59,.26);color-scheme:light}
@media(prefers-color-scheme:dark){:root{--bg:#1B0F1C;--glass:rgba(52,30,52,.55);--text:#F8E9E1;--muted:#CDB3C3;--accent:#F58AAE;--on-accent:#1B0F1C;--gold:#F6BE5E;--coral:#FF9A6B;--line:rgba(245,138,174,.22);--chip:rgba(245,138,174,.12);--glow:rgba(245,138,174,.3);--spot:rgba(245,138,174,.16);--b1:rgba(255,154,107,.16);--b2:rgba(245,138,174,.14);--b3:rgba(246,190,94,.1);color-scheme:dark}}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font:400 1.0625rem/1.65 Figtree,system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
body::before{content:"";position:fixed;inset:-10%;z-index:-1;pointer-events:none;background:radial-gradient(40vw 40vw at 12% 8%,var(--b1),transparent 70%),radial-gradient(38vw 38vw at 90% 20%,var(--b2),transparent 70%),radial-gradient(45vw 45vw at 70% 95%,var(--b3),transparent 70%);animation:drift 20s ease-in-out infinite alternate}
a{color:var(--accent);text-underline-offset:3px}
a:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:4px}
a.ul{text-decoration:none;font-weight:600;background:linear-gradient(currentColor,currentColor) 0 100%/0 2px no-repeat;transition:background-size .3s;padding-bottom:2px}
a.ul:hover,a.ul:focus-visible{background-size:100% 2px}
h1,h2,h3{font-family:"Young Serif",Georgia,"Times New Roman",serif;font-weight:400;line-height:1.15;margin:0}
h1{font-size:clamp(2.4rem,8vw,4.4rem);letter-spacing:-.01em;background:linear-gradient(120deg,var(--accent),var(--coral));-webkit-background-clip:text;background-clip:text;color:transparent;width:fit-content}
h2{font-size:clamp(1.5rem,4vw,1.9rem);margin-bottom:1rem}
h3{font-size:1.25rem;margin-bottom:.3rem}
p{margin:0 0 1rem;max-width:62ch}
.wrap{max-width:1080px;margin:0 auto;padding:1.25rem}
.grid{display:grid;gap:1rem;grid-template-columns:repeat(4,1fr)}
.tile{position:relative;overflow:hidden;background:var(--glass);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border:1px solid var(--line);border-radius:24px;padding:1.6rem;grid-column:span 2;animation:up .6s backwards;transition:transform .3s,box-shadow .3s,border-color .3s}
.tile::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;opacity:0;transition:opacity .3s;background:radial-gradient(420px circle at var(--mx,50%) var(--my,0%),var(--spot),transparent 60%)}
.tile>*{position:relative}
.s1{grid-column:span 1}.s3{grid-column:span 3}.s4{grid-column:span 4}
.hero{display:flex;flex-direction:column;justify-content:space-between;gap:1.5rem}
.tag{font-size:clamp(1.1rem,3vw,1.35rem);color:var(--muted);max-width:30ch;margin:1.1rem 0 1.5rem}
.btns{display:flex;gap:.7rem;flex-wrap:wrap}
.btn{display:inline-block;padding:.7rem 1.3rem;border-radius:999px;font-weight:600;text-decoration:none;border:2px solid var(--accent);transition:transform .25s,box-shadow .25s,background-color .25s,color .25s}
.btn.fill{color:#fff;border-color:transparent;background:linear-gradient(120deg,#B81F58,#CC3E2B,#B81F58) 0 0/200% 100%;transition:transform .25s,box-shadow .25s,background-position .5s}
.facts{list-style:none;margin:0;padding:0;display:grid;gap:.8rem}
.facts li{display:flex;gap:.6rem;align-items:baseline}
.dot{flex:none;width:.7rem;height:.7rem;border-radius:50%;background:var(--gold)}
.dot.live{animation:pulse 2s infinite}
.lead{font-size:1.15rem}
.small{font-size:.95rem;color:var(--muted)}
.chips{display:flex;flex-wrap:wrap;gap:.55rem;margin:0 0 1.1rem;padding:0;list-style:none}
.chips li{background:var(--chip);padding:.4rem .9rem;border-radius:999px;font-weight:500;transition:transform .2s,background-color .2s,color .2s}
.chips.big li{font-size:1.05rem;padding:.55rem 1.1rem}
.chips.tools li{background:none;border:1px solid var(--line);font-size:.92rem;color:var(--muted)}
.badge{display:inline-block;font-size:.85rem;font-weight:600;background:var(--gold);color:#2E1A2B;padding:.15rem .7rem;border-radius:999px;margin-bottom:.7rem}
.wip{border:2px dashed var(--accent)}
.tile ul.pts{margin:.6rem 0 1rem;padding-left:1.1rem}
.tile ul.pts li{margin-bottom:.35rem}
.certs{list-style:none;margin:0;padding:0;display:grid;gap:.9rem}
.certs strong{font-family:"Young Serif",Georgia,serif;font-weight:400;font-size:1.15rem;display:block}
.contact{background:linear-gradient(135deg,#9E1B52,#C8402E);border-color:transparent;color:#fff}
.contact a{color:#fff}
.contact::before{background:radial-gradient(420px circle at var(--mx,50%) var(--my,0%),rgba(255,255,255,.2),transparent 60%)}
.contact .mail{font-family:"Young Serif",Georgia,serif;font-weight:400;font-size:clamp(1.25rem,4.5vw,1.8rem);word-break:break-word}
.links{display:flex;gap:1.4rem;flex-wrap:wrap;margin-top:1.1rem}
footer{padding:1.5rem .25rem 2.5rem;color:var(--muted);font-size:.9rem}
@keyframes up{from{opacity:0;transform:translateY(14px)}}
@keyframes drift{to{transform:translate3d(-3%,3%,0) scale(1.06)}}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(242,169,59,.6)}100%{box-shadow:0 0 0 .7rem rgba(242,169,59,0)}}
@media(hover:hover),(any-hover:hover){
 .tile:hover{transform:translateY(-5px);border-color:var(--accent);box-shadow:0 24px 48px -22px var(--glow)}
 .tile:hover::before{opacity:1}
 .btn:hover{transform:translateY(-2px);box-shadow:0 10px 24px -10px var(--glow)}
 .btn:not(.fill):hover{background:var(--accent);color:var(--on-accent)}
 .btn.fill:hover{background-position:100% 0}
 .chips li:hover{transform:translateY(-2px);background:var(--accent);color:var(--on-accent);border-color:var(--accent)}
}
@media(max-width:900px){.grid{grid-template-columns:repeat(2,1fr)}.s3,.s4{grid-column:span 2}.s2{grid-column:span 1}.s1{grid-column:span 2}}
@media(max-width:600px){.grid{grid-template-columns:1fr}.tile,.s1,.s2,.s3,.s4{grid-column:span 1}}
@media(prefers-reduced-motion:reduce){.tile,body::before,.dot.live{animation:none}.tile,.btn,.chips li{transition:none}html{scroll-behavior:auto}}
"""

JS = """document.querySelectorAll('.tile').forEach(function(t){t.addEventListener('pointermove',function(ev){var r=t.getBoundingClientRect();t.style.setProperty('--mx',(ev.clientX-r.left)+'px');t.style.setProperty('--my',(ev.clientY-r.top)+'px')})})"""


def link(url, text, cls=""):
    return f'<a class="{cls or "ul"}" href="{e(url)}" target="_blank" rel="noopener">{e(text)}</a>'


def chips(items, cls=""):
    return f'<ul class="chips {cls}">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"


def bullets(items):
    return '<ul class="pts">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>" if items else ""


tiles = []  # (span class, extra class, inner html)

tiles.append(("s3", "hero", f'''
<div><h1>{e(P["name"])}</h1><p class="tag">{e(P["tagline"])}</p>
<div class="btns"><a class="btn fill" href="mailto:{e(P["email"])}">Email me</a>
{link(P["github"], "See my GitHub", "btn")}{link(P["linkedin"], "LinkedIn", "btn")}</div></div>'''))

tiles.append(("s1", "", f'''<h2>At a glance</h2><ul class="facts">
<li><span class="dot live"></span>Open to junior and mid-level data scientist roles</li>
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
<a class="mail ul" href="mailto:{e(P["email"])}">{e(P["email"])}</a>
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
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Young+Serif&display=swap" rel="stylesheet">\n'
    f'<style>{CSS}</style>\n</head>\n<body>\n<main class="wrap">\n<div class="grid">\n{grid}\n</div>\n'
    f'<footer>© {date.today().year} {e(P["name"])}</footer>\n</main>\n<script>{JS}</script>\n</body>\n</html>\n'
)

out = Path(__file__).parent  # index.html is written next to this script, ready to upload
(out / "index.html").write_text(page, encoding="utf-8")
print(f"Built {out / 'index.html'} ({len(page) // 1024} KB)")

