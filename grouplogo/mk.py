import base64,sys
from playwright.sync_api import sync_playwright
b=lambda f:base64.b64encode(open(f,'rb').read()).decode();F='/home/claude/wcg-website/tools/potw/barlowcondensed-800-normal.ttf.woff2';E=b('emblem.png')
def art(name,T):
    g=T['m'];sz=T['sz']
    star=lambda x,y,r:'<path d="M0-10 2.9-3.600 9.800-3 4.600 1.600 6.200 8.400 0 4.800-6.200 8.400-4.600 1.600-9.800-3-2.900-3.600z" transform="translate(%s %s) scale(%s)" fill="url(#m)"/>'%(x,y,r)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" viewBox="0 0 1200 1200"><defs>
<linearGradient id="m" x1="0" y1="0" x2="1" y2="1">{''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in g)}</linearGradient>
<radialGradient id="b" cx=".5" cy=".4" r=".62">{''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in T['bg'])}</radialGradient>
<linearGradient id="r" x1="0" y1="0" x2="0" y2="1">{''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in T['bar'])}</linearGradient>
<pattern id="s" width="34" height="34" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><rect width="13" height="34" fill="{T['str']}"/></pattern>
<path id="arc" d="M150 600A450 450 0 0 1 1050 600"/><clipPath id="c"><circle cx="600" cy="600" r="500"/></clipPath>
<filter id="d" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000" flood-opacity=".55"/></filter></defs>
<rect width="1200" height="1200" fill="{T['out']}"/><circle cx="600" cy="600" r="582" fill="url(#m)"/><circle cx="600" cy="600" r="560" fill="{T['ring']}"/><circle cx="600" cy="600" r="426" fill="url(#m)"/><circle cx="600" cy="600" r="414" fill="url(#b)"/><circle cx="600" cy="600" r="414" fill="url(#s)"/>
<text font-family="BC" font-weight="800" font-size="104" letter-spacing="9" fill="{T['txt']}" text-anchor="middle"><textPath href="#arc" startOffset="50%">WCG eFOOTBALL CLUB</textPath></text>
<image href="data:image/png;base64,{E}" x="391" y="170" width="418" height="591" filter="url(#d)"/>
<g filter="url(#d)"><path d="M62 768H1138L1092 868 1138 968H62L108 868z" fill="url(#m)"/><path d="M88 782H1112L1072 868 1112 954H88L128 868z" fill="url(#r)"/></g>
<text x="{600+T["ls"]/2}" y="{868+sz*.355}" font-family="BC" font-weight="800" font-size="{sz}" letter-spacing="{T['ls']}" text-anchor="middle" fill="{T['name']}">{name}</text>
{star(600,1062,4.6)}{star(500,1046,3.2)}{star(700,1046,3.2)}</svg>'''
TH={'elite':('ELITE',dict(m=[(0,'#fff3c0'),(.3,'#c8922c'),(.55,'#ffe9a3'),(.8,'#94640f'),(1,'#f6d780')],bg=[(0,'#3a3d45'),(.6,'#15161a'),(1,'#050506')],bar=[(0,'#26282e'),(.5,'#0c0d0f'),(1,'#1c1e23')],str='#ffffff08',out='#08080a',ring='#0c0d10',txt='#ffd65c',name='url(#m)',sz=216,ls=26)),
'academy':('ACADEMY',dict(m=[(0,'#fff'),(.35,'#c3c8d0'),(.55,'#fff'),(.8,'#9aa1ac'),(1,'#f2f4f7')],bg=[(0,'#ff4a50'),(.55,'#c4131b'),(1,'#6d070c')],bar=[(0,'#fff'),(1,'#dfe2e7')],str='#0000000f',out='#7a0a10',ring='#b80f18',txt='#fff',name='#b80f18',sz=198,ls=10))}
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':1200,'height':1200})
    for k,(n,T) in TH.items():
        g.set_content(f"<style>@font-face{{font-family:BC;font-weight:800;src:url(data:font/woff2;base64,{b(F)})}}body{{margin:0}}</style>"+art(n,T));g.evaluate("document.fonts.load('800 50px BC')");g.wait_for_timeout(400);g.screenshot(path=k+'.png')
    br.close()
from PIL import Image,ImageDraw
W=Image.new('RGB',(1500,760),'#17181b')
for i,k in enumerate(TH):
    a=Image.open(k+'.png').convert('RGB');W.paste(a.resize((560,560),Image.LANCZOS),(i*600+10,10))
    for s,x in((150,0),(90,180),(56,300)):
        t=a.resize((s,s),Image.LANCZOS);m=Image.new('L',(s*4,s*4));ImageDraw.Draw(m).ellipse((0,0,s*4-1,s*4-1),fill=255);W.paste(t,(i*600+20+x,590),m.resize((s,s)))
W.save('pv.png')
