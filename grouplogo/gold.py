# Main group logo, gold premium with EST. 2022 (27 Dec 2026)
import math
exec(open('mk.py').read().split("def art(")[0])
from PIL import Image,ImageDraw,ImageFont
G=[(0,'#fff6cf'),(.22,'#d9a441'),(.42,'#fff0b0'),(.62,'#a87217'),(.82,'#f3cf72'),(1,'#8a5a0c')]
st=lambda L:''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in L)
def laurel():
    o=''
    for side in(-1,1):
        for i in range(11):
            t=math.radians(28+i*11.5);R=362
            x=600+side*R*math.sin(t);y=600+R*math.cos(t)
            a=-math.degrees(t)*side
            for off,tilt in((-17,38),(17,-38)):
                r=R+off;xx=600+side*r*math.sin(t);yy=600+r*math.cos(t)
                rot=(90-math.degrees(t) if side==1 else -90+math.degrees(t))+ (90 if side==1 else -90)
                dirx=side*math.cos(t);diry=-math.sin(t);ang=math.degrees(math.atan2(diry,dirx))+(tilt*-side*(1))
                o+=f'<path d="M-6 0C8-15 30-14 46 0 30 14 8 15-6 0z" transform="translate({xx:.1f} {yy:.1f}) rotate({ang:.1f}) scale({1.05-i*.03:.2f})" fill="url(#lf)"/>'
        pts=' '.join(f'{600+side*362*math.sin(math.radians(d)):.1f},{600+362*math.cos(math.radians(d)):.1f}' for d in range(18,150,3))
        o+=f'<polyline points="{pts}" fill="none" stroke="url(#m)" stroke-width="6"/>'
    return o
def art(T):
    star=lambda x,y,r:f'<path d="M0-10 2.9-3.6 9.8-3 4.6 1.6 6.2 8.4 0 4.8-6.2 8.4-4.6 1.6-9.8-3-2.9-3.6z" transform="translate({x} {y}) scale({r})" fill="{T["star"]}"/>'
    beads=''.join(f'<circle cx="{600+571*math.cos(math.radians(a)):.1f}" cy="{600+571*math.sin(math.radians(a)):.1f}" r="4.5" fill="{T["bead"]}"/>' for a in range(0,360,4))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" viewBox="0 0 1200 1200"><defs>
<linearGradient id="m" gradientUnits="userSpaceOnUse" x1="40" y1="40" x2="1160" y2="1160">{st(G)}</linearGradient>
<linearGradient id="n" x1="0" y1="0" x2="0" y2="1">{st([(0,'#fff6cf'),(.45,'#e5b654'),(.55,'#b67e1e'),(1,'#f6d987')])}</linearGradient>
<linearGradient id="lf" x1="0" y1="0" x2="1" y2="1">{st([(0,"#ffe08a"),(.5,"#d9a030"),(1,"#a06c12")])}</linearGradient>
<radialGradient id="b" cx=".5" cy=".42" r=".62">{st(T['bg'])}</radialGradient><radialGradient id="k" cx=".5" cy=".5" r=".5">{st(T['ring'])}</radialGradient>
<linearGradient id="r" x1="0" y1="0" x2="0" y2="1">{st(T['bar'])}</linearGradient>
<path id="arc" d="M150 600A450 450 0 0 1 1050 600"/><path id="low" d="M88 600A512 512 0 0 0 1112 600"/>
<filter id="d" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#000" flood-opacity=".6"/></filter></defs>
<rect width="1200" height="1200" fill="{T['out']}"/><circle cx="600" cy="600" r="590" fill="url(#m)"/><circle cx="600" cy="600" r="554" fill="url(#k)"/><circle cx="600" cy="600" r="545" fill="none" stroke="{T['thin']}" stroke-width="3"/>{beads}
<circle cx="600" cy="600" r="428" fill="url(#m)"/><circle cx="600" cy="600" r="412" fill="url(#b)"/>{laurel() if T['laurel'] else ''}
<text font-family="BC" font-weight="800" font-size="106" letter-spacing="9" fill="{T['txt']}" text-anchor="middle"><textPath href="#arc" startOffset="50%">WCG eFOOTBALL CLUB</textPath></text>
<text font-family="BC" font-weight="800" font-size="60" letter-spacing="9" fill="{T['txt']}" text-anchor="middle"><textPath href="#low" startOffset="50%">JOIN THE REVOLUTION</textPath></text>
<image href="data:image/png;base64,{E}" x="399" y="184" width="402" height="568" filter="url(#d)"/>
<g filter="url(#d)"><path d="M92 768H1108L1066 860 1108 952H92L134 860z" fill="url(#m)"/><path d="M120 783H1080L1045 860 1080 937H120L155 860z" fill="url(#r)"/></g>
{star(212,860,3.2)}{star(988,860,3.2)}
<text x="604" y="{860+156*.355}" font-family="BC" font-weight="800" font-size="156" letter-spacing="8" text-anchor="middle" fill="{T['name']}">EST. 2022</text></svg>'''
blk=[(0,'#3b352a'),(.55,'#14120f'),(1,'#050505')];gold='url(#m)'
bar=[(0,'#26231c'),(.5,'#0b0a08'),(1,'#1d1a14')];red=[(0,'#ff3a42'),(.5,'#c20f17'),(1,'#7d070c')]
TH={'G1':dict(bg=blk,ring=[(0,'#0b0a09'),(1,'#15130f')],bar=bar,out='#060605',txt='#ffdb7a',name='url(#n)',star='url(#n)',thin='#c8922c88',bead='#5a3a06',laurel=1),
'G2':dict(bg=[(0,'#c8161e'),(.6,'#7a090e'),(1,'#2e0305')],ring=[(0,'#0b0a09'),(1,'#15130f')],bar=red,out='#060605',txt='#ffdb7a',name='#fff',star='#ffe9a3',thin='#c8922c88',bead='#5a3a06',laurel=1),
'G3':dict(bg=blk,ring=[(0,'#e9bd5b'),(.8,'#f7dc8e'),(.92,'#dca943'),(1,'#b98324')],bar=bar,out='#060605',txt='#17120a',name='url(#n)',star='url(#n)',thin='#6b4408aa',bead='#5a3a06',laurel=1)}
O='/home/claude/out/WCG Main logo '
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':1200,'height':1200})
    for k,T in TH.items():
        g.set_content(f"<style>@font-face{{font-family:BC;font-weight:800;src:url(data:font/woff2;base64,{b(F)})}}body{{margin:0}}</style>"+art(T));g.evaluate("document.fonts.load('800 50px BC')");g.wait_for_timeout(400);g.screenshot(path=O+k+'.png')
    br.close()
W=Image.new('RGB',(1500,830),'#17181b');d=ImageDraw.Draw(W);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44)
for i,k in enumerate(TH):
    a=Image.open(O+k+'.png').convert('RGB');W.paste(a.resize((480,480),Image.LANCZOS),(i*500+10,80));d.text((i*500+215,16),k,font=f,fill='#fff')
    for s,x in((180,70),(90,300)):
        m=Image.new('L',(s*4,s*4));ImageDraw.Draw(m).ellipse((0,0,s*4-1,s*4-1),fill=255);W.paste(a.resize((s,s),Image.LANCZOS),(i*500+x,600),m.resize((s,s)))
W.save(O+'gold options.png')
