import base64,math,random
from playwright.sync_api import sync_playwright
b=lambda f:base64.b64encode(open(f,'rb').read()).decode();R='/home/claude/wcg-website/'
EM=b('emblem.png');N=b(R+'tools/milestone/cut/nazmulnayem.webp')
W=b(R+'tools/potw/barlowcondensed-800-normal.ttf.woff2');I=b(R+'tools/potw/inter-wght-normal.ttf.woff2')
G='<stop offset="0" stop-color="#fff3c0"/><stop offset=".3" stop-color="#d9a036"/><stop offset=".55" stop-color="#ffe9a3"/><stop offset=".8" stop-color="#a06d12"/><stop offset="1" stop-color="#f6d780"/>'
def stack(x,y,n,r=74): # our own coin, seen from the side, with a W on the top one
    h='';e=r*.33;t=r*.27;rnd=random.Random(int(x+n))
    for i in range(n):
        yy=y-i*t;dx=rnd.uniform(-5,5) if i else 0
        h+=f'<g transform="translate({x+dx:.1f} {yy:.1f})"><path d="M{-r} {-t}V0A{r} {e} 0 0 0 {r} 0V{-t}z" fill="url(#side)"/>'+''.join(f'<path d="M{r*math.sin(a):.1f} {e*math.cos(a)-t+2:.1f}v{t-4:.1f}" stroke="#7a4d06" stroke-opacity=".5" stroke-width="2.500"/>' for a in [k*.22-1.43 for k in range(14)])+f'<ellipse cy="{-t}" rx="{r}" ry="{e}" fill="url(#g)"/><ellipse cy="{-t}" rx="{r*.8}" ry="{e*.78}" fill="none" stroke="#8a5a0a" stroke-width="3"/></g>'
        lx=x+dx
    return h+f'<g transform="translate({lx:.1f} {y-n*t:.1f}) scale(1 .36)"><path d="M{-r*.42} {-r*.3}L{-r*.2} {r*.36} 0 {-r*.1} {r*.2} {r*.36} {r*.42} {-r*.3}" fill="none" stroke="#7a4d06" stroke-width="{r*.17}" stroke-linejoin="round" stroke-linecap="round"/></g>'
def coin(x,y,r,a,s=1): # flying coin
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s} 1)"><circle r="{r}" cx="{r*.1}" cy="{r*.08}" fill="#8a5a0a"/><circle r="{r}" fill="url(#g)"/><circle r="{r*.8}" fill="none" stroke="#8a5a0a" stroke-width="{r*.05}"/><path d="M{-r*.45} {-r*.32}L{-r*.22} {r*.38} 0 {-r*.1} {r*.22} {r*.38} {r*.45} {-r*.32}" fill="none" stroke="#7a4d06" stroke-width="{r*.17}" stroke-linejoin="round" stroke-linecap="round"/></g>'
rays=''.join(f'<path d="M540 640L{540+1500*math.cos(a):.0f} {640+1500*math.sin(a):.0f} {540+1500*math.cos(a+.07):.0f} {640+1500*math.sin(a+.07):.0f}z" fill="#fff" opacity=".035"/>' for a in [k*math.pi/11 for k in range(22)])
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350"><defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1">{G}</linearGradient><linearGradient id="gv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6cf"/><stop offset=".45" stop-color="#ffcf3d"/><stop offset=".52" stop-color="#d18f16"/><stop offset="1" stop-color="#ffe48e"/></linearGradient>
<linearGradient id="side" x1="0" x2="1"><stop offset="0" stop-color="#8a5a0a"/><stop offset=".3" stop-color="#ffdc73"/><stop offset=".6" stop-color="#c98d1c"/><stop offset="1" stop-color="#6d4506"/></linearGradient>
<radialGradient id="bg" cx=".5" cy=".42" r=".75"><stop offset="0" stop-color="#d81f28"/><stop offset=".42" stop-color="#7d0c12"/><stop offset="1" stop-color="#120304"/></radialGradient>
<linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0203" stop-opacity="0"/><stop offset=".42" stop-color="#0a0203" stop-opacity=".88"/><stop offset="1" stop-color="#0a0203"/></linearGradient>
<filter id="s" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#000" flood-opacity=".6"/></filter></defs>
<rect width="1080" height="1350" fill="url(#bg)"/>{rays}
<image href="data:image/png;base64,{EM}" x="50" y="34" width="68" height="96"/><text x="136" y="78" font-family="BC" font-weight="800" font-size="40" fill="#fff">WCG eFOOTBALL CLUB</text><text x="136" y="112" font-family="IN" font-weight="600" font-size="24" fill="#ffd9db">Join The Revolution</text>
<g><rect x="748" y="50" width="282" height="58" rx="29" fill="#ffcf3d"/><text x="889" y="90" font-family="BC" font-weight="800" font-size="33" text-anchor="middle" fill="#17191d">ANNIVERSARY 2026</text></g>
<text x="540" y="352" font-family="BC" font-weight="800" font-size="262" text-anchor="middle" textLength="980" lengthAdjust="spacingAndGlyphs" fill="#fff" filter="url(#s)">DEAL DONE</text>
<g filter="url(#s)">{coin(118,500,50,-18,.8)}{coin(958,478,58,20,.9)}{coin(196,640,34,30,.55)}{coin(900,650,38,-25,.6)}</g>
<image href="data:image/webp;base64,{N}" x="200" y="378" width="680" height="808" filter="url(#s)"/>
<g filter="url(#s)">{stack(118,930,9)}{stack(224,966,5)}{stack(962,930,8)}{stack(856,966,5)}</g>
<rect y="800" width="1080" height="550" fill="url(#dk)"/>
<text x="540" y="1078" font-family="BC" font-weight="800" font-size="268" text-anchor="middle" fill="url(#gv)" filter="url(#s)">70,000</text>
<text x="543" y="1168" font-family="BC" font-weight="800" font-size="62" letter-spacing="6" text-anchor="middle" fill="#fff">eFOOTBALL COINS</text>
<rect x="50" y="1196" width="980" height="112" rx="22" fill="url(#g)"/><rect x="54" y="1200" width="972" height="104" rx="19" fill="#15090a"/>
<text x="86" y="1241" font-family="IN" font-weight="700" font-size="24" fill="#ffcf3d">With trusted coin seller</text><text x="84" y="1290" font-family="BC" font-weight="800" font-size="54" fill="#fff">NAZMUL NAYEM</text>
<text x="994" y="1241" font-family="IN" font-weight="600" font-size="24" fill="#d8dbe0" text-anchor="end">Message him on Facebook</text><text x="994" y="1288" font-family="BC" font-weight="800" font-size="46" fill="#ffcf3d" text-anchor="end">fb: Nazmul Nayem</text></svg>'''
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    g.set_content(f"<style>@font-face{{font-family:BC;font-weight:800;src:url(data:font/woff2;base64,{W})}}@font-face{{font-family:IN;font-weight:100 900;src:url(data:font/woff2;base64,{I})}}body{{margin:0}}svg{{display:block}}</style>"+svg);g.evaluate("Promise.all([document.fonts.load('800 50px BC'),document.fonts.load('600 20px IN')])");g.wait_for_timeout(500);g.screenshot(path='deal.png');br.close()
from PIL import Image
i=Image.open('deal.png').convert('RGB');i.save('/home/claude/out/WCG coin deal done poster.jpg',quality=93);i.resize((1080,1350)).save('deal-s.png')
