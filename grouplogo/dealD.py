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
HS='<g transform="translate(%s %s) scale(%s) translate(-12 -12)" fill="none" stroke="#17191d" stroke-width="2.100" stroke-linecap="round" stroke-linejoin="round"><path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.500 2.500a1 1 0 1 0 3-3l-3.880-3.880a3 3 0 0 0-4.240 0l-.880.880a1 1 0 1 1-3-3l2.810-2.810a5.790 5.790 0 0 1 7.060-.870l.470.280a2 2 0 0 0 1.420.250L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.500 6.500a1 1 0 1 0 3-3"/><path d="M3 4h8"/></g>'
CY=436;r=206
def card(x,n,t):return f'<g {SH}><rect x="{x}" y="1048" width="308" height="150" rx="22" fill="url(#g)"/><rect x="{x+4}" y="1052" width="300" height="142" rx="19" fill="#fff"/></g>'+coin(x+66,1108,31,-10,.95)+T(x+112,1132,76,n,'#d71920')+T(x+154,1176,26,t,'#17191d','middle',ff='IN',w=700)
P['D']=DEF+'<rect width="1080" height="1350" fill="#101216"/><path d="M0 0H640L440 1350H0z" fill="#b80f18"/><path d="M640 0H1080V1350H440z" fill="#17191d"/>'+''.join(f'<path d="M{x} 0h12L{x-200} 1350h-12z" fill="#fff" opacity=".04"/>' for x in range(30,1300,70))\
 +T(540,140,136,'DEAL DONE','#fff','middle',4,ex=SH)+T(540,196,46,'WCG ANNIVERSARY REWARDS 2026','#ffcf3d','middle',3)\
 +f'<clipPath id="q"><circle cx="776" cy="{CY}" r="{r-14}"/></clipPath><circle cx="304" cy="{CY}" r="{r}" fill="url(#g)" {SH}/><circle cx="304" cy="{CY}" r="{r-14}" fill="#0c0d10"/>{em(304-.7075*318/2,CY+4-318*.568,318)}<circle cx="776" cy="{CY}" r="{r}" fill="url(#g)" {SH}/><circle cx="776" cy="{CY}" r="{r-14}" fill="#8d1118"/><g clip-path="url(#q)">{nz(558,CY-172,436)}</g><circle cx="540" cy="{CY}" r="84" fill="url(#g)" {SH}/><circle cx="540" cy="{CY}" r="74" fill="#ffe08a"/>'+HS%(540,CY+2,5)\
 +T(304,692,48,'WCG','#fff','middle',2)+T(304,724,24,'eFootball Club','#ffd9db','middle',ff='IN',w=600)+T(776,692,48,'NAZMUL NAYEM','#fff','middle',2)+T(776,724,24,'Trusted coin seller','#ffcf3d','middle',ff='IN',w=600)\
 +f'<rect x="60" y="752" width="960" height="208" rx="30" fill="url(#g)" {SH}/><rect x="67" y="759" width="946" height="194" rx="24" fill="#120a04"/><g>{stack(180,928,4,64)}{stack(900,928,4,64)}</g>'+T(540,882,146,'70,000','url(#gv)','middle')+T(542,942,36,'eFOOTBALL COINS','#fff','middle',5)\
 +T(540,1022,46,'FREE COINS FOR OUR PLAYERS','#fff','middle',3)+card(60,'1,500','Reach Division 1')+card(386,'2,000','Funny meme post')+card(712,'3,000','Video post')\
 +T(540,1254,30,'Take part before 31 December 2026','#ffcf3d','middle',ff='IN',w=700)+T(540,1304,27,'Need more coins? Message Nazmul Nayem on Facebook','#fff','middle',ff='IN',w=600)+'</svg>'
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    for k,v in P.items():
        g.set_content(f"<style>@font-face{{font-family:BC;font-weight:800;src:url(data:font/woff2;base64,{W})}}@font-face{{font-family:IN;font-weight:100 900;src:url(data:font/woff2;base64,{I})}}body{{margin:0}}svg{{display:block}}</style>"+v);g.evaluate("Promise.all([document.fonts.load('800 50px BC'),document.fonts.load('600 20px IN')])");g.wait_for_timeout(500);g.screenshot(path='d'+k+'.png')
    br.close()
from PIL import Image
a=Image.open('dD.png').convert('RGB');a.save('/home/claude/out/WCG deal poster D Club x Nazmul.jpg',quality=93);a.resize((1080,1350)).save('D.png')
