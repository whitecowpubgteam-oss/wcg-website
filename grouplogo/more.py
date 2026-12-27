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

DEF='''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">@@G</linearGradient><linearGradient id="gv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6cf"/><stop offset=".45" stop-color="#ffcf3d"/><stop offset=".52" stop-color="#d18f16"/><stop offset="1" stop-color="#ffe48e"/></linearGradient>
<linearGradient id="side" x1="0" x2="1"><stop offset="0" stop-color="#8a5a0a"/><stop offset=".3" stop-color="#ffdc73"/><stop offset=".6" stop-color="#c98d1c"/><stop offset="1" stop-color="#6d4506"/></linearGradient>
<radialGradient id="bg" cx=".5" cy=".42" r=".75"><stop offset="0" stop-color="#d81f28"/><stop offset=".42" stop-color="#7d0c12"/><stop offset="1" stop-color="#120304"/></radialGradient>
<linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0203" stop-opacity="0"/><stop offset=".42" stop-color="#0a0203" stop-opacity=".88"/><stop offset="1" stop-color="#0a0203"/></linearGradient>
<filter id="s" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#000" flood-opacity=".6"/></filter><linearGradient id="fw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient><linearGradient id="fb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#08080a" stop-opacity="0"/><stop offset=".6" stop-color="#08080a"/></linearGradient></defs>'''.replace('@@G',G)
def T(x,y,s,t,f='#fff',a='start',ls=0,ff='BC',w=800,ex=''):return f'<text x="{x}" y="{y}" font-family="{ff}" font-weight="{w}" font-size="{s}" fill="{f}" text-anchor="{a}" letter-spacing="{ls}" {ex}>{t}</text>'
def em(x,y,h,ex=''):return f'<image href="data:image/png;base64,{EM}" x="{x}" y="{y}" width="{h*.7075}" height="{h}" {ex}/>'
def nz(x,y,w,ex=''):return f'<image href="data:image/webp;base64,{N}" x="{x}" y="{y}" width="{w}" height="{w*1.189}" {ex}/>'
SH='filter="url(#s)"'
P={}
# B white, slanted red
P['B']=DEF+'<rect width="1080" height="1350" fill="#fff"/>'+''.join(f'<path d="M{x} 0h6L{x-560} 1350h-6z" fill="#000" opacity=".035"/>' for x in range(0,1700,44))+'<path d="M720 0H1080V1350H380z" fill="#d71920"/><path d="M690 0h18L368 1350h-18z" fill="#17191d"/>'+f'<g opacity=".13">{em(560,60,1000)}</g>'+nz(330,250,790,SH)+'<path d="M0 1075L1080 985V1350H0z" fill="#17191d"/><path d="M0 1062L1080 972V988L0 1078z" fill="#ffcf3d"/>'\
 +em(50,40,110)+T(142,92,42,'WCG eFOOTBALL CLUB','#17191d')+T(142,126,24,'Anniversary 2026','#c4131a',ff='IN',w=700)+T(48,392,236,'DEAL','#17191d')+T(48,600,236,'DONE','#d71920')\
 +f'<g {SH}>{coin(110,760,58,-16,.85)}{coin(250,850,40,24,.6)}{coin(1000,150,46,18,.8)}</g>'+T(50,1232,190,'70,000','url(#gv)')+T(54,1312,46,'eFOOTBALL COINS','#fff',ls=4)+T(1030,1172,26,'With trusted coin seller','#ffcf3d','end',ff='IN',w=700)+T(1030,1238,62,'NAZMUL NAYEM','#fff','end')+T(1030,1300,27,'Message him on Facebook','#d8dbe0','end',ff='IN',w=600)+'</svg>'
# C black and gold, number behind him
P['C']=DEF+'<radialGradient id="k" cx=".5" cy=".4" r=".7"><stop offset="0" stop-color="#4a3410"/><stop offset=".5" stop-color="#17130c"/><stop offset="1" stop-color="#060606"/></radialGradient><rect width="1080" height="1350" fill="url(#k)"/>'+''.join(f'<circle cx="540" cy="560" r="{r}" fill="none" stroke="url(#g)" stroke-width="2" opacity="{.4-r/2400:.2f}"/>' for r in range(330,900,70))+em(496,56,124)+T(540,222,40,'WCG eFOOTBALL CLUB · ANNIVERSARY 2026','#ffe08a','middle',2)\
 +T(540,478,300,'70,000','url(#gv)','middle',0,ex=SH+' textLength="980" lengthAdjust="spacingAndGlyphs"')+nz(240,512,600,SH)+f'<rect y="820" width="1080" height="530" fill="url(#fb)"/><g {SH}>{stack(112,980,8)}{stack(226,1010,4)}{stack(968,980,9)}{stack(854,1010,4)}</g>'\
 +T(540,1010,64,'eFOOTBALL COINS','#fff','middle',8,ex=SH)+T(540,1168,176,'DEAL DONE','#fff','middle',6,ex=SH)+'<rect x="140" y="1196" width="800" height="3" fill="url(#g)"/>'+T(540,1240,28,'With trusted coin seller','#d8dbe0','middle',ff='IN',w=600)+T(540,1292,56,'NAZMUL NAYEM','#ffcf3d','middle',3)+'<rect x="22" y="22" width="1036" height="1306" rx="22" fill="none" stroke="url(#g)" stroke-width="6"/></svg>'
# D club x seller
P['D']=DEF+'<rect width="1080" height="1350" fill="#101216"/><path d="M0 0H640L440 1350H0z" fill="#b80f18"/><path d="M640 0H1080V1350H440z" fill="#17191d"/><path d="M592 270h16L511 925h-16z" fill="url(#g)"/>'+''.join(f'<path d="M{x} 0h12L{x-200} 1350h-12z" fill="#fff" opacity=".04"/>' for x in range(30,1300,70))\
 +T(540,176,150,'DEAL DONE','#fff','middle',4,ex=SH)+T(540,238,40,'WCG ANNIVERSARY 2026','#ffcf3d','middle',5)\
 +f'<clipPath id="q"><circle cx="776" cy="560" r="232"/></clipPath><circle cx="304" cy="560" r="250" fill="url(#g)" {SH}/><circle cx="304" cy="560" r="234" fill="#0c0d10"/>{em(160,360,404)}<circle cx="776" cy="560" r="250" fill="url(#g)" {SH}/><circle cx="776" cy="560" r="234" fill="#8d1118"/><g clip-path="url(#q)">{nz(516,350,520)}</g><circle cx="540" cy="560" r="66" fill="url(#g)" {SH}/><path d="M514 534l52 52M566 534l-52 52" stroke="#17191d" stroke-width="15" stroke-linecap="round"/>'\
 +T(304,874,52,'WCG','#fff','middle',2)+T(304,912,25,'eFootball Club','#ffd9db','middle',ff='IN',w=600)+T(776,874,52,'NAZMUL NAYEM','#fff','middle',2)+T(776,912,25,'Trusted coin seller','#ffcf3d','middle',ff='IN',w=600)\
 +f'<rect x="60" y="962" width="960" height="262" rx="34" fill="url(#g)" {SH}/><rect x="68" y="970" width="944" height="246" rx="28" fill="#120a04"/><g>{stack(186,1180,5,66)}{stack(894,1180,5,66)}</g>'+T(540,1124,174,'70,000','url(#gv)','middle')+T(540,1200,44,'eFOOTBALL COINS','#fff','middle',5)+T(540,1290,31,'Need coins? Message Nazmul Nayem on Facebook','#fff','middle',ff='IN',w=600)+'</svg>'
# E magazine
P['E']=DEF+'<radialGradient id="y" cx=".5" cy=".45" r=".75"><stop offset="0" stop-color="#ffe27a"/><stop offset="1" stop-color="#f2ae17"/></radialGradient><rect width="1080" height="1350" fill="url(#y)"/><g opacity=".5">'+''.join(f'<circle cx="{40+c*40}" cy="{690+r*40}" r="{3+r*.75}" fill="#e59a08"/>' for r in range(17) for c in range(26))+'</g>'\
 +T(540,292,300,'DEAL DONE','#17191d','middle',ex='textLength="1000" lengthAdjust="spacingAndGlyphs"')+'<rect x="40" y="316" width="1000" height="46" fill="#d71920"/>'+T(58,350,29,'WCG eFOOTBALL CLUB','#fff',ls=2)+T(1022,350,29,'ANNIVERSARY 2026','#fff','end',2)+nz(170,268,860,SH)\
 +f'<g {SH}><rect x="40" y="500" width="196" height="60" fill="#17191d"/>'+T(58,544,42,'BIG DEAL','#ffcf3d',ls=3)+'</g>'+T(42,626,42,'Coins for','#17191d')+T(42,670,42,'our players','#17191d')+f'<g {SH}><path d="M0 1010L1080 950V1212L0 1240z" fill="#d71920"/></g>'+T(46,1192,214,'70,000','#fff',ex='transform="rotate(-2.300 46 1192)"')+f'<g transform="rotate(-2.300 640 1160)">'+T(654,1096,66,'eFOOTBALL','#ffe27a')+T(654,1164,80,'COINS','#fff')+f'</g><g {SH}>{coin(985,1075,58,18,.9)}</g><path d="M0 1240L1080 1212V1350H0z" fill="#17191d"/>'+T(46,1284,25,'With trusted coin seller','#ffcf3d',ff='IN',w=700)+T(46,1330,46,'NAZMUL NAYEM','#fff')+T(1034,1326,28,'Message him on Facebook','#fff','end',ff='IN',w=600)+em(952,372,120)+'</svg>'
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    for k,v in P.items():
        g.set_content(f"<style>@font-face{{font-family:BC;font-weight:800;src:url(data:font/woff2;base64,{W})}}@font-face{{font-family:IN;font-weight:100 900;src:url(data:font/woff2;base64,{I})}}body{{margin:0}}svg{{display:block}}</style>"+v);g.evaluate("Promise.all([document.fonts.load('800 50px BC'),document.fonts.load('600 20px IN')])");g.wait_for_timeout(500);g.screenshot(path='d'+k+'.png')
    br.close()
from PIL import Image
S=Image.new('RGB',(1640,2050),'#888')
for i,k in enumerate(P):
    a=Image.open('d'+k+'.png').convert('RGB');a.save(f'/home/claude/out/WCG deal poster {k}.jpg',quality=93);S.paste(a.resize((810,1012)),((i%2)*820+5,(i//2)*1022+5))
S.save('more.png')
