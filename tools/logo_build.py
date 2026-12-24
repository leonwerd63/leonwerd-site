"""Put the sunrise logo on every page. Source art: tools/logo/*.png, icon.svg"""
from PIL import Image
import base64,io,re,subprocess
A='tools/logo/';S='site/';R=Image.LANCZOS
def webp(im,q):
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
full={m:Image.open(f'{A}logo-{m}.png').convert('RGBA') for m in('light','dark')}
def mark(m):
    l=full[m];a=l.crop((0,0,l.width,round(1224*l.width/3253)))
    a=a.crop(a.getchannel('A').point(lambda v:255*(v>40)).getbbox());w=max(a.width,round(a.height*2.64))
    c=Image.new('RGBA',(w,round(w/2.64)));c.paste(a,((w-a.width)//2,c.height-a.height));return c.resize((264,100),R)
def cream(W,H,w):
    l=full['light'];h=round(w*l.height/l.width);r=l.resize((w,h),R);b=Image.new('RGB',(W,H),'#f5efe4');b.paste(r,((W-w)//2,(H-h)//2-(6 if W>1000 else 0)),r);return b
cream(900,520,880).save(S+'leon-werd-logo.png');cream(1200,630,920).save(S+'og-image.jpg',quality=92)
full['dark'].resize((900,518),R).save(S+'leon-werd-logo-dark.png')
for s,f in((64,'favicon.png'),(180,'apple-touch-icon.png')):subprocess.run(['rsvg-convert','-w',str(s),A+'icon.svg','-o',S+f],check=True)
hdr=f'<picture><source media="(prefers-color-scheme:dark)" srcset="{webp(mark("dark"),85)}"><img alt="Leon Werd mountain logo" src="{webp(mark("light"),85)}" width="264" height="100"></picture>'
for n in('index','gifts','free-genesis-word-search','free-matthew-word-search'):
    p=f'{S}{n}.html';t=open(p,newline='').read()
    t,k=re.subn(r'(?:<picture><source[^>]*>)?<img alt="Leon Werd mountain logo"[^>]*>(?:</picture>)?',lambda m:hdr,t);assert k==1
    for f in('favicon.png','apple-touch-icon.png','og-image.jpg','leon-werd-logo.png','leon-werd-logo-dark.png'):t=re.sub(r'(?<=/)'+re.escape(f)+r'(\?v=\d+)?(?=")',f+'?v=2',t)
    if n=='index':
        t,k=re.subn(r'<img class="logo"[^>]*>',lambda m:f'<img class="logo" alt="Leon Werd logo with snow-capped mountains, pine trees, a winding river and a rising gold sun" src="{webp(full["light"].resize((900,518),R),88)}" width="900" height="518">',t);assert k==1
        t=t.replace('@media(prefers-color-scheme:light){#about .logo{mix-blend-mode:multiply;filter:brightness(1.15)}}#about .logo{background:#f5efe4;border-radius:3px}','#about .logo{border-radius:3px}')
        old='<path d="M23 45 L30 34 L33 38 L36 32 L42 45Z" fill="#efe3c8"/><path d="M24 34 A8.5 8.5 0 0 1 41 34" fill="none" stroke="#c99a2e" stroke-width="2"/>'
        t=t.replace(old,'<circle cx="33.5" cy="35" r="7" fill="#d9a93c"/><path d="M23 45 L30 34 L33 38 L36 32 L42 45Z" fill="#efe3c8"/>')
        t=t.replace('snow-capped mountains under a gold sun arc','snow-capped mountains in front of a rising gold sun').replace('Mountain range under a gold sun arc','Mountain range in front of a rising gold sun')
    open(p,'w',newline='').write(t);print(n,len(t))
