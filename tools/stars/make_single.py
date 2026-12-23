"""Individual 'Star of the month' poster (Stadium night style), 1080x1350.
Usage: python3 make_single.py singles.json   (a list of specs)
spec = {"key":"fahim","name":"FaHim","period":"November – December 2026","awards":["No.1 ranked","Top scorer"],
        "stats":[["165.73","rank points"],["52","wins"],["253","goals"],["66%","win rate"]],   (3 or 4)
        "comms":["eFCOB","COBEG","GKEC","ECOB","EFOB"], "photo":"p/fahim.webp","out":"stars/2026-11-12/fahim.jpg"}"""
import json,sys,os,html as H,random
from playwright.sync_api import sync_playwright
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__));R=os.path.join(D,'..','..')
css=open(os.path.join(D,'poster.css')).read()
extra='''
.ghost{position:absolute;left:-40px;right:-40px;top:380px;text-align:center;font:800 300px/1 B;text-transform:uppercase;color:transparent;-webkit-text-stroke:2px rgba(255,255,255,.14);letter-spacing:4px;white-space:nowrap;z-index:1}
.wm{position:absolute;left:50%;top:330px;width:520px;height:520px;transform:translateX(-50%);background:url(wlogo.png) center/contain no-repeat;opacity:.12;filter:drop-shadow(0 0 40px rgba(215,25,32,.9));z-index:1}
.halo{position:absolute;left:50%;top:360px;width:640px;height:640px;transform:translateX(-50%);border-radius:50%;background:radial-gradient(circle,rgba(255,210,63,.28),rgba(215,25,32,.12) 45%,transparent 70%);z-index:1}
.spk{position:absolute;border-radius:50%;background:#ffd23f;box-shadow:0 0 12px #ffd23f;z-index:2}
.conf{position:absolute;width:10px;height:22px;background:linear-gradient(#ffe48a,#d9a632);border-radius:2px;z-index:2;opacity:.85}
.medal{position:absolute;right:46px;top:300px;width:170px;height:170px;border-radius:50%;z-index:12;display:grid;place-items:center;text-align:center;transform:rotate(10deg);
 background:radial-gradient(circle at 35% 30%,#fff1b0,#ffcf3d 40%,#a66c08 80%);box-shadow:0 0 0 6px #0b1422,0 0 0 9px #ffd23f,0 12px 30px rgba(0,0,0,.6)}
.medal b{display:block;font:800 22px/1 B;letter-spacing:.18em;color:#3a2506}.medal i{display:block;font-style:normal;font:800 54px/1 B;color:#1b1206}.medal small{display:block;font:800 17px/1.1 B;letter-spacing:.06em;color:#3a2506;margin-top:2px}
.who{position:absolute;left:0;right:0;top:880px;text-align:center;z-index:20}
.who b{display:inline-block;font:800 104px/1 B;text-transform:uppercase;color:#fff;letter-spacing:1px;text-shadow:0 6px 0 #0b1422,0 10px 30px rgba(0,0,0,.85)}
.aws{display:flex;justify-content:center;gap:10px;margin-top:8px;flex-wrap:wrap}
.aws span{font:800 26px/1 B;letter-spacing:.12em;text-transform:uppercase;color:#1b1206;background:#ffd23f;padding:8px 14px 7px;border-radius:4px}
.sts{position:absolute;left:46px;right:46px;top:1052px;display:flex;gap:10px;z-index:20}
.st{flex:1;text-align:center;background:linear-gradient(180deg,rgba(18,28,46,.95),rgba(5,9,15,.95));border:1px solid rgba(255,210,63,.4);border-top:4px solid #ffd23f;border-radius:8px;padding:12px 4px 10px}
.st b{display:block;font:800 50px/1 B;color:#ffd23f}.st small{display:block;font:700 14px I;letter-spacing:.08em;text-transform:uppercase;color:#dfe6f2;margin-top:4px}
.cm{position:absolute;left:0;right:0;top:1182px;text-align:center;z-index:20;font:700 15px I;letter-spacing:.18em;color:#9fb0c8}
.cm span{display:inline-block;margin:0 4px;padding:5px 10px;border:1px solid rgba(159,176,200,.4);border-radius:999px;color:#fff;letter-spacing:.08em}
.foot{position:absolute;left:0;right:0;bottom:0;height:110px;background:linear-gradient(180deg,#d71920,#8e0d14);clip-path:polygon(0 30%,50% 0,100% 30%,100% 100%,0 100%);z-index:30;display:flex;align-items:flex-end;justify-content:center;gap:26px;padding-bottom:22px}
.foot b{font:800 34px/1 B;color:#ffd23f;letter-spacing:.06em;text-shadow:0 3px 0 #5c070c}
.foot span{display:flex;align-items:center;gap:8px;font:700 18px I;background:rgba(0,0,0,.28);padding:7px 16px;border-radius:999px}.foot img{width:26px}
'''
def one(S,pg):
    random.seed(S['key'])
    cut=os.path.join(D,'cut',S['key']+'.webp')
    if os.path.exists(cut): ph=f'<img src="cut/{S["key"]}.webp">'
    else: ph=f'<img src="../../{S["photo"].split("?")[0]}" style="width:500px;height:500px;object-fit:cover;border-radius:50%;box-shadow:0 0 0 8px #ffd23f;margin-bottom:200px">'
    sts=''.join(f'<div class="st"><b>{H.escape(v)}</b><small>{H.escape(l)}</small></div>' for v,l in S['stats'][:4])
    cms=''.join(f'<span>{H.escape(c)}</span>' for c in S.get('comms',[]))
    per=S['period'];short=per.replace('November','Nov').replace('December','Dec').replace('January','Jan').replace('February','Feb').replace('September','Sep').replace('October','Oct').replace('August','Aug')
    deco=''.join(f'<i class="spk" style="left:{random.randint(40,1020)}px;top:{random.randint(260,860)}px;width:{(r:=random.choice([3,4,5,6]))}px;height:{r}px;opacity:{random.choice([.4,.6,.8])}"></i>' for _ in range(16))
    deco+=''.join(f'<i class="conf" style="left:{random.choice([random.randint(40,230),random.randint(850,1030)])}px;top:{random.randint(280,760)}px;transform:rotate({random.randint(-70,70)}deg);opacity:{random.choice([.5,.7,.9])}"></i>' for _ in range(12))
    nm=S['name'].split()[0] if len(S['name'])>10 else S['name']
    doc=f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}{extra}</style></head><body>
<div class="crowd"></div><div class="fl fl1"></div><div class="fl fl2"></div><div class="bulbs" style="left:40px"></div><div class="bulbs" style="right:40px"></div>
<div class="top"><div class="brand"><img src="wlogo.png">WCG EFOOTBALL CLUB</div><h1 style="font-size:118px">Star of the month</h1><h2 style="font-size:50px">{H.escape(per)}</h2></div>
<div class="ghost">{H.escape(nm)}</div><div class="halo"></div><div class="wm"></div>{deco}
<div class="medal"><div><b>★ WCG ★</b><i>STAR</i><small>{H.escape(short).upper()}</small></div></div>
<div class="pl" style="left:170px;top:285px;width:740px;height:765px;z-index:5;align-items:flex-end">{ph}</div>
<div class="fade" style="bottom:300px;height:260px;z-index:9;background:linear-gradient(transparent,rgba(6,10,17,.95))"></div>
<div style="position:absolute;left:0;right:0;top:1040px;bottom:0;background:rgba(6,10,17,.95);z-index:9"></div>
<div class="who"><b>{H.escape(S["name"])}</b><div class="aws">{''.join(f"<span>{H.escape(a)}</span>" for a in S["awards"])}</div></div>
<div class="sts">{sts}</div>
<div class="cm">{'PLAYS IN ' if cms else ''}{cms}</div>
<div class="foot"><b>PROUD TO BE WCG</b><span><img src="wlogo.png">wcgefootball.com</span></div>
</body></html>'''
    tmp=os.path.join(D,'_single.html');open(tmp,'w').write(doc)
    pg.goto('file://'+tmp);pg.wait_for_timeout(900);shot=os.path.join(D,'_single.png');pg.screenshot(path=shot)
    out=os.path.join(R,S['out']);os.makedirs(os.path.dirname(out),exist_ok=True)
    Image.open(shot).convert('RGB').save(out,quality=93,progressive=True,subsampling=0);os.remove(tmp);os.remove(shot);print('saved',S['out'])
L=json.load(open(sys.argv[1]))
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    for S in L: one(S,pg)
    b.close()
