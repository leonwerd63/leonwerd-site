"""Rebuild the 'Fresh off the press' section of site/index.html from tools/fresh.json.

The section sits between <!--fresh:start--> and <!--fresh:end--> markers.
If the markers are missing, the section is inserted at the top of <main>.
"""
import base64, html, io, json, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(HERE, '..', 'site', 'index.html')
SHOW = 4

CHECK = ('<svg class="ok" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="8" fill="#c99a2e"/>'
         '<path d="M4.6 8.3 L7 10.6 L11.4 5.8" fill="none" stroke="#16283f" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')

CSS = '''<style>
#fresh{background:var(--navy);color:#efe6d4;padding-top:clamp(28px,3.5vw,48px);padding-bottom:clamp(44px,5vw,64px);border-bottom:1px solid #2c4262}
#fresh .top{display:flex;justify-content:space-between;align-items:end;gap:16px 30px;flex-wrap:wrap;margin-bottom:30px}
#fresh h2{color:#f5efe4}
#fresh .top p{margin:8px 0 0;color:#b9c4d2;max-width:44em}
#fresh .top a{color:#d8c69c;font-weight:700}
.fgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(16px,2.4vw,30px);list-style:none;margin:0;padding:0}
.fgrid li{display:flex;flex-direction:column}
.fgrid .cv{display:block;aspect-ratio:3/4;overflow:hidden;border-radius:2px 5px 5px 2px;box-shadow:0 14px 34px rgba(0,0,0,.45);transition:transform .15s}
.fgrid .cv:hover{transform:translateY(-3px)}
.fgrid .cv img{width:100%;height:100%;object-fit:cover}
.fgrid .kind{margin:14px 0 2px;font-size:14px;font-weight:600;color:#d8c69c}
.fgrid h3{font-size:20px;color:#f5efe4;margin:0}
.fgrid h3 span{display:block;font:500 15px/1.4 Barlow,system-ui,sans-serif;color:#b9c4d2;margin-top:3px}
.fgrid .av{display:flex;align-items:center;gap:7px;margin:10px 0 12px;font-size:14px;font-weight:700;color:#efe6d4}
.fgrid .av .ok{width:15px;height:15px;margin:0;flex:none}
.fgrid .fbtn{margin-top:auto;display:inline-flex;justify-content:center;align-items:center;min-height:44px;padding:0 16px;border-radius:4px;background:var(--gold);color:#14233a;font-weight:700;text-decoration:none}
.fgrid .fbtn:hover{background:#ddb24a}
@media(max-width:900px){.fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.fgrid .fbtn{font-size:15px;padding:0 8px;white-space:nowrap}.fgrid h3{font-size:18px}}
</style>'''


def cover_uri(name):
    im = Image.open(os.path.join(HERE, 'covers', name)).convert('RGB')
    im = im.resize((360, round(im.height * 360 / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=80, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(), im.size


def build():
    books = json.load(open(os.path.join(HERE, 'fresh.json')))['books'][:SHOW]
    items = []
    for bk in books:
        t, kind, label = (html.escape(bk[k]) for k in ('title', 'kind', 'label'))
        src, (w, h) = cover_uri(bk['cover'])
        items.append(
            f'<li><a class="cv" href="{bk["url"]}" rel="noopener" aria-label="{t} {label} on Amazon">'
            f'<img src="{src}" width="{w}" height="{h}" loading="lazy" alt="Cover of {t} {label} by Leon Werd Press"></a>'
            f'<p class="kind">{kind}</p><h3>{t}<span>{label}</span></h3>'
            f'<p class="av">{CHECK}Available now</p>'
            f'<a class="fbtn" href="{bk["url"]}" rel="noopener">Get it on Amazon</a></li>')
    return ('<!--fresh:start-->\n' + CSS + '\n<section class="band" id="fresh">\n  <div class="wrap">\n'
            '    <div class="top"><div><h2>Fresh o<span style="letter-spacing:.05em">f</span>f the press.</h2>'
            '<p>The latest from Leon Werd, just landed on Amazon.</p></div>'
            '<a href="#catalog">See every title</a></div>\n'
            '    <ul class="fgrid">' + ''.join(items) + '</ul>\n  </div>\n</section>\n<!--fresh:end-->\n')


def main():
    s = open(INDEX).read()
    sec = build()
    a, b = s.find('<!--fresh:start-->'), s.find('<!--fresh:end-->')
    if a != -1 and b != -1:
        s = s[:a] + sec + s[b + len('<!--fresh:end-->\n'):]
    else:
        i = s.index('<main>') + len('<main>\n')
        s = s[:i] + sec + s[i:]
    open(INDEX, 'w').write(s)
    print('fresh section updated')


if __name__ == '__main__':
    main()
