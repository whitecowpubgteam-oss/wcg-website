# Main group photo made for the small Messenger circle: bright, big W, gold runs past the edge (27 Dec 2026)
import math
exec(open('mk.py').read().split("def art(")[0])
from PIL import Image,ImageDraw,ImageFont
st=lambda L:''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in L)
def rays(c,o):
    return ''.join(f'<path d="M600 560L{600+1200*math.cos(math.radians(a)):.0f} {560+1200*math.sin(math.radians(a)):.0f}L{600+1200*math.cos(math.radians(a+9)):.0f} {560+1200*math.sin(math.radians(a+9)):.0f}z" fill="{c}" opacity="{o}"/>' for a in range(0,360,18))
def art(T):
    R=T['R'];star=lambda x,y,r:f'<path d="M0-10 2.9-3.6 9.8-3 4.6 1.6 6.2 8.4 0 4.8-6.2 8.4-4.6 1.6-9.8-3-2.9-3.6z" transform="translate({x} {y}) scale({r})" fill="{T["nm"]}"/>'
    h=T['h'];w=h*.7073
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" viewBox="0 0 1200 1200"><defs>
<linearGradient id="m" gradientUnits="userSpaceOnUse" x1="230" y1="170" x2="970" y2="1030">{st([(0,'#fff3b8'),(.2,'#ffc83a'),(.4,'#fff0a6'),(.6,'#f0a818'),(.8,'#ffe27a'),(1,'#d98c0a')])}</linearGradient>
<radialGradient id="b" gradientUnits="userSpaceOnUse" cx="600" cy="500" r="430">{st(T['bg'])}</radialGradient>
<linearGradient id="r" x1="0" y1="0" x2="0" y2="1">{st(T['bar'])}</linearGradient><clipPath id="c"><circle cx="600" cy="600" r="{R}"/></clipPath>
<filter id="g" x="-30%" y="-30%" width="160%" height="160%"><feMorphology in="SourceAlpha" operator="dilate" radius="{T['ol']}"/><feGaussianBlur stdDeviation="1.2" result="o"/><feFlood flood-color="{T['oc']}"/><feComposite in2="o" operator="in" result="p"/><feDropShadow in="p" dx="0" dy="10" stdDeviation="14" flood-color="#000" flood-opacity=".5" result="q"/><feMerge><feMergeNode in="q"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<rect width="1200" height="1200" fill="url(#m)"/><circle cx="600" cy="600" r="{R+13}" fill="{T['edge']}"/><g clip-path="url(#c)"><rect width="1200" height="1200" fill="url(#b)"/>{rays(*T['ray'])}</g>
<image href="data:image/png;base64,{E}" x="{600-w/2}" y="{T['y']}" width="{w}" height="{h}" filter="url(#g)"/>
<rect x="-10" y="796" width="1220" height="172" fill="{T['be']}"/><rect x="-10" y="808" width="1220" height="148" fill="url(#r)"/>
<text x="603" y="{882+146*.355}" font-family="BC" font-weight="800" font-size="146" letter-spacing="6" text-anchor="middle" fill="{T['nm']}">EST. 2022</text></svg>'''
red=[(0,'#ff3038'),(.6,'#d30f18'),(1,'#8e070d')]
TH={'M1':dict(R=392,bg=red,ray=('#fff',.10),edge='#4a0306',bar=[(0,'#2a2a2d'),(1,'#050505')],be='url(#m)',nm='#ffd23f',h=640,y=166,ol=9,oc='#fff'),
'M2':dict(R=392,bg=[(0,'#3b3b40'),(.6,'#131315'),(1,'#000')],ray=('#ffc83a',.10),edge='#5a3903',bar=[(0,'#ff2f38'),(1,'#a80a12')],be='url(#m)',nm='#fff',h=640,y=166,ol=9,oc='#ffd23f'),
'M3':dict(R=700,bg=[(0,'#fff6c4'),(.55,'#ffcf45'),(1,'#e99c0c')],ray=('#fff',.35),edge='#000',bar=[(0,'#f0232c'),(1,'#9d0810')],be='#120d02',nm='#fff',h=660,y=150,ol=8,oc='#fff')}
O='/home/claude/out/WCG Main group photo '
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':1200,'height':1200})
    for k,T in TH.items():
        g.set_content(f"<style>@font-face{{font-family:BC;font-weight:800;src:url(data:font/woff2;base64,{b(F)})}}body{{margin:0}}</style>"+art(T));g.evaluate("document.fonts.load('800 50px BC')");g.wait_for_timeout(400);g.screenshot(path=O+k+'.png')
    br.close()
def crop(a,s):  # the exact box Messenger drew in his screenshot
    N=a.width;x,y,q=102/1189*N,113/1189*N,952/1189*N
    c=a.crop((round(x),round(y),round(x+q),round(y+q))).resize((s,s),Image.LANCZOS)
    m=Image.new('L',(s*4,s*4));ImageDraw.Draw(m).ellipse((0,0,s*4-1,s*4-1),fill=255);return c,m.resize((s,s))
fb=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
W=Image.new('RGB',(1500,1010),'#000');d=ImageDraw.Draw(W)
for i,k in enumerate(TH):
    a=Image.open(O+k+'.png').convert('RGB');c,m=crop(a,440);W.paste(c,(i*500+30,80),m);d.text((i*500+215,16),k,font=fb(44),fill='#fff')
d.text((40,560),'In Messenger (real size):',font=fb(28),fill='#aaa')
old=Image.open('/home/claude/out/WCG Main logo G2 for Messenger.png').convert('RGB')
L=[('Now',old)]+[(k,Image.open(O+k+'.png').convert('RGB')) for k in TH]
for i,(k,a) in enumerate(L):
    x,y=40+(i%2)*740,620+(i//2)*190;c,m=crop(a,173);W.paste(c,(x,y),m);d.text((x+210,y+40),'WCG eFootball Club',font=fb(36),fill='#fff');d.text((x+210,y+95),k,font=fb(30),fill='#aaa')
W.save(O+'options.png')
