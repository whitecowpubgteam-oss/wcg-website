"""Make a Stars poster in the WCG 'Stadium night' style.
Usage: python3 make_poster.py spec.json
spec = {"title":"Stars of the month","sub":"January 2027","out":"../../news-stars-2027-01.jpg",
        "players":[{"key":"fahim","name":"FaHim","award":"No.1 ranked · Top scorer"}, ... exactly 4 ...]}
players[0] = front-left (top star), [1] front-right, [2] back-left, [3] back-right.
Photos: cut/<key>.webp (cut-out, stadium-graded). Missing photo -> gold initials silhouette.
"""
import json,sys,os,html as H
from playwright.sync_api import sync_playwright
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))
S=json.load(open(sys.argv[1]))
css=open(os.path.join(D,'poster.css')).read()
POS=[('left:200px;top:505px;width:440px;height:660px;z-index:6',(415,1005)),
     ('left:465px;top:530px;width:430px;height:630px;z-index:5',(670,1005)),
     ('left:30px;top:470px;width:390px;height:570px;z-index:3',(150,820)),
     ('left:665px;top:455px;width:390px;height:585px;z-index:3',(930,820))]
def photo(p):
    f=os.path.join(D,'cut',p['key']+'.webp')
    if os.path.exists(f): return f'<img src="cut/{p["key"]}.webp">'
    ini=''.join(w[0] for w in p['name'].split()[:2]).upper()
    ph=p.get('photo')
    if ph and os.path.exists(os.path.join(D,'..','..',ph.split('?')[0])):
        return f'<svg viewBox="0 0 400 560" style="width:82%"><defs><clipPath id="c{ini}"><circle cx="200" cy="170" r="105"/></clipPath><linearGradient id="g{ini}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b3a55"/><stop offset="1" stop-color="#0b1422"/></linearGradient></defs><path d="M30 560 C40 360 120 300 200 300 C280 300 360 360 370 560Z" fill="url(#g{ini})" stroke="#ffd23f" stroke-width="4"/><image href="../../{ph.split('?')[0]}" x="95" y="65" width="210" height="210" clip-path="url(#c{ini})" preserveAspectRatio="xMidYMid slice"/><circle cx="200" cy="170" r="105" fill="none" stroke="#ffd23f" stroke-width="5"/><image href="wlogo.png" x="160" y="380" width="80" height="85"/></svg>'
    return f'<svg viewBox="0 0 400 560" style="width:82%;opacity:.95"><defs><linearGradient id="g{ini}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b3a55"/><stop offset="1" stop-color="#0b1422"/></linearGradient></defs><circle cx="200" cy="170" r="105" fill="url(#g{ini})" stroke="#ffd23f" stroke-width="4"/><path d="M30 560 C40 360 120 300 200 300 C280 300 360 360 370 560Z" fill="url(#g{ini})" stroke="#ffd23f" stroke-width="4"/><text x="200" y="205" text-anchor="middle" font-family="B" font-size="100" fill="#ffd23f">{H.escape(ini)}</text></svg>'
pl=''.join(f'<div class="pl" style="{POS[i][0]}">{photo(p)}</div>' for i,p in enumerate(S['players'][:4]))
tg=''.join(f'<div class="tag" style="left:{POS[i][1][0]}px;top:{POS[i][1][1]}px"><b>{H.escape(p["name"])}</b><span>{H.escape(p["award"])}</span></div>' for i,p in enumerate(S['players'][:4]))
doc=f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="crowd"></div><div class="fl fl1"></div><div class="fl fl2"></div><div class="bulbs" style="left:40px"></div><div class="bulbs" style="right:40px"></div>
<div class="top"><div class="brand"><img src="wlogo.png">WCG EFOOTBALL CLUB</div><h1>{H.escape(S.get("title","Stars of the month"))}</h1><h2>{H.escape(S["sub"])}</h2></div>
<div class="glow"></div>{pl}{tg}
<div class="fade"></div><div class="ban"><div class="h">Congratulations, champions!</div><div class="s">Full stats &amp; player cards on our website</div>
<div class="row"><div><img src="wlogo.png">wcgefootball.com</div></div></div></body></html>'''
tmp=os.path.join(D,'_poster.html');open(tmp,'w').write(doc)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+tmp);pg.wait_for_timeout(1200);pg.screenshot(path=os.path.join(D,'_poster.png'));b.close()
im=Image.open(os.path.join(D,'_poster.png')).convert('RGB')
out=S['out'];im.resize((1080,1350),Image.LANCZOS).save(out,quality=85)
im.save(os.path.splitext(out)[0]+'-full.jpg',quality=92)
os.remove(tmp);os.remove(os.path.join(D,'_poster.png'))
print('saved',out)
