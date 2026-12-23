"""Individual 'Star of the month' poster (Stadium night style), 1080x1350.
Usage: python3 make_single.py single.json   (a list of specs)
spec = {"key":"fahim","name":"FaHim","period":"November – December 2026","awards":["No.1 ranked","Top scorer"],
        "stats":[["165.73","rank points"],["253","goals"],["52","wins"]],"photo":"p/fahim.webp?v=2","out":"stars/2026-11-12/fahim.jpg"}"""
import json,sys,os,html as H
from playwright.sync_api import sync_playwright
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__));R=os.path.join(D,'..','..')
css=open(os.path.join(D,'poster.css')).read()
extra='''
.who{position:absolute;left:0;right:0;top:990px;text-align:center;z-index:20}
.who b{display:inline-block;font:800 96px/1 B;text-transform:uppercase;color:#fff;letter-spacing:1px;text-shadow:0 6px 0 #0b1422,0 10px 30px rgba(0,0,0,.8)}
.aws{display:flex;justify-content:center;gap:10px;margin-top:10px;flex-wrap:wrap}
.aws span{font:800 26px/1 B;letter-spacing:.12em;text-transform:uppercase;color:#1b1206;background:#ffd23f;padding:8px 14px 7px;border-radius:4px}
.sts{position:absolute;left:60px;right:60px;top:820px;display:flex;justify-content:space-between;z-index:19}
.st{width:190px;text-align:center;background:rgba(5,9,15,.78);border:1px solid rgba(255,210,63,.45);border-top:4px solid #ffd23f;border-radius:8px;padding:12px 6px}
.st b{display:block;font:800 52px/1 B;color:#ffd23f}.st small{display:block;font:700 15px I;letter-spacing:.08em;text-transform:uppercase;color:#dfe6f2;margin-top:4px}
.ban{height:200px!important;padding-top:66px!important}
'''
def one(S,pg):
    cut=os.path.join(D,'cut',S['key']+'.webp')
    if os.path.exists(cut): ph=f'<img src="cut/{S["key"]}.webp">'
    else: ph=f'<img src="../../{S["photo"].split("?")[0]}" style="width:560px;height:560px;object-fit:cover;border-radius:50%;box-shadow:0 0 0 8px #ffd23f;margin-bottom:220px">'
    sts=S['stats'];L,Rr=(sts[0],sts[-1]) if len(sts)>1 else (None,None)
    side=''.join(f'<div class="st"><b>{H.escape(v)}</b><small>{H.escape(l)}</small></div>' for v,l in [sts[0],sts[-1]]) if len(sts)>1 else ''
    mid=f'<div class="st"><b>{H.escape(sts[1][0])}</b><small>{H.escape(sts[1][1])}</small></div>' if len(sts)>2 else ''
    stats=f'<div class="sts"><div class="st"><b>{H.escape(sts[0][0])}</b><small>{H.escape(sts[0][1])}</small></div><div class="st"><b>{H.escape(sts[-1][0])}</b><small>{H.escape(sts[-1][1])}</small></div></div>'
    mid_html=f'<div style="position:absolute;left:0;right:0;top:300px;text-align:center;z-index:2"><span style="display:inline-block;font:800 30px/1 B;letter-spacing:.2em;color:#fff;background:#d71920;padding:8px 18px 7px 24px;border-radius:4px">{H.escape(sts[1][0])} {H.escape(sts[1][1]).upper()}</span></div>' if len(sts)>2 else ''
    doc=f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}{extra}</style></head><body>
<div class="crowd"></div><div class="fl fl1"></div><div class="fl fl2"></div><div class="bulbs" style="left:40px"></div><div class="bulbs" style="right:40px"></div>
<div class="top"><div class="brand"><img src="wlogo.png">WCG EFOOTBALL CLUB</div><h1 style="font-size:118px">Star of the month</h1><h2 style="font-size:50px">{H.escape(S["period"])}</h2></div>
{mid_html}
<div class="glow" style="left:240px;right:240px;bottom:380px"></div>
<div class="pl" style="left:190px;top:340px;width:700px;height:760px;z-index:5;align-items:flex-end">{ph}</div>
{stats}
<div class="who"><b>{H.escape(S["name"])}</b><div class="aws">{''.join(f"<span>{H.escape(a)}</span>" for a in S["awards"])}</div></div>
<div class="fade" style="bottom:190px;height:180px;z-index:9"></div>
<div class="ban"><div class="h">Proud to be WCG</div><div class="row"><div><img src="wlogo.png">wcgefootball.com</div></div></div>
</body></html>'''
    tmp=os.path.join(D,'_single.html');open(tmp,'w').write(doc)
    pg.goto('file://'+tmp);pg.wait_for_timeout(900);shot=os.path.join(D,'_single.png');pg.screenshot(path=shot)
    out=os.path.join(R,S['out']);os.makedirs(os.path.dirname(out),exist_ok=True)
    Image.open(shot).convert('RGB').save(out,quality=88);os.remove(tmp);os.remove(shot);print('saved',S['out'])
L=json.load(open(sys.argv[1]))
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    for S in L: one(S,pg)
    b.close()
