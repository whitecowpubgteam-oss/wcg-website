import base64
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/wcg-website/';b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
C=[('game','Game'),('white','White'),('bd','Bangladesh'),('side','Side stats')]
cards=''.join(f'<div class="c"><img src="data:image/png;base64,{b(s+".png")}"><b><i>{k+1}</i>{n}</b></div>' for k,(s,n) in enumerate(C))
H=f'''<style>@font-face{{font-family:BC;font-weight:800;src:url(data:font/woff2;base64,{b(R+'tools/potw/barlowcondensed-800-normal.ttf.woff2')})}}@font-face{{font-family:IN;font-weight:100 900;src:url(data:font/woff2;base64,{b(R+'tools/potw/inter-wght-normal.ttf.woff2')})}}
*{{box-sizing:border-box;margin:0;font-style:normal}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:IN;color:#fff;background:radial-gradient(760px 760px at 32% 50%,#565d6a,transparent 80%),radial-gradient(520px 520px at 92% 40%,#d7192055,transparent 72%),#14161a}}body:before{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,#0000 0 52px,#ffffff06 52px 68px)}}body>*{{position:absolute}}
.hd{{left:40px;right:40px;top:30px;display:flex;align-items:center;gap:20px}}.hd img{{height:132px}}h1{{font:800 98px/.9 BC}}h1 em{{color:#ffd34d}}.hd p{{font-size:26px;font-weight:600;color:#cfd3da;margin-top:9px}}
.g{{left:36px;top:196px;width:640px;display:grid;grid-template-columns:1fr 1fr;gap:18px 14px}}.c{{text-align:center}}.c img{{height:448px;display:block;margin:0 auto;filter:drop-shadow(0 0 1.5px #ffffffb0) drop-shadow(0 12px 18px #0009)}}.c b{{display:inline-flex;align-items:center;gap:10px;font:800 32px/1 BC;margin-top:8px;background:#fff;color:#14161a;border-radius:99px;padding:5px 20px 5px 6px}}.c i{{background:#d71920;color:#fff;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font:800 24px/1 BC}}
.ph{{left:712px;top:196px;width:328px;border:9px solid #050506;outline:2px solid #6b707b;border-radius:42px;overflow:hidden;background:#000;box-shadow:0 20px 44px #000b}}.ph img{{width:100%;display:block}}
.st{{left:716px;top:930px;width:330px;display:flex;flex-direction:column;gap:12px}}.st h2{{font:800 42px/1 BC;color:#ffd34d}}.st p{{display:flex;gap:13px;align-items:center;font-size:21.5px;line-height:1.24;font-weight:600}}.st i{{flex:none;width:44px;height:44px;border-radius:12px;background:#ffd34d;color:#14161a;font:800 32px/44px BC;text-align:center}}.st small{{display:block;font-size:17px;color:#b9bec7;font-weight:500}}
.ft{{left:0;right:0;bottom:0;height:78px;background:#d71920;display:flex;align-items:center;justify-content:space-between;padding:0 40px;font:800 40px/1 BC}}.ft span{{font:600 23px IN}}</style>
<div class="hd"><img src="data:image/png;base64,{b('/home/claude/wcg-website/tools/milestone/emblem.png')}"><div><h1>YOUR <em>WCG PLAYER CARD</em></h1><p>4 styles, with your real stats. Which one is yours?</p></div></div>
<div class="g">{cards}</div><div class="ph"><img src="data:image/png;base64,{b('p.png')}"></div>
<div class="st"><h2>GET YOURS, FREE</h2><p><i>1</i><span>Log in to WCG<small>App or wcgefootball.com</small></span></p><p><i>2</i><span>Open your card<small>App: Awards, My cards<br>Website: My profile</small></span></p><p><i>3</i><span>Choose a style,<br>download and share</span></p></div>
<div class="ft">wcgefootball.com<span>#JoinTheRevolution</span></div>'''
with sync_playwright() as p:
    B=p.chromium.launch();g=B.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);g.set_content(H);g.wait_for_timeout(900);print(g.evaluate("['.g','.ph','.st','.ft','.hd'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return s+' '+[r.left,r.top,r.right,r.bottom].map(Math.round)})"));g.screenshot(path='post.png');B.close()
i=Image.open('post.png').convert('RGB');i.save('/home/claude/out/WCG player card styles post.jpg',quality=93);i.resize((1080,1350),Image.LANCZOS).save('post-s.png')
