#!/usr/bin/env python3
"""WCG scorecard picture from a text result (used when Romel sends the COBEG text instead of the card image).
Run from the repo root:  python3 tools/scorecard/make.py tools/scorecard/<match>.json mc/<match>.jpg
JSON: comp, info, opp, us, them, rows [[opponent, opp goals, WCG goals, WCG player, "o"|"w" if MOTM]], note."""
import sys,json,re,io,html
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
R=Path.cwd();d=json.load(open(sys.argv[1]));out=sys.argv[2]
s=(R/'index.html').read_text(encoding='utf-8');PH=json.JSONDecoder().raw_decode(s[s.index('const PH=')+9:])[0]
k=lambda x:re.sub(r'[^a-z]','',x.lower())
AL={'tanvirahmedtanin':'tanvirahmed'}
P={k(n):v.split('?')[0] for n,v in PH.items()}
e=html.escape
def ph(n):
    p=P.get(AL.get(k(n),k(n)));return f'<img src="file://{R/p}">' if p else '<i></i>'
def row(r):
    o,a,b,w,*m=r;m=m[0] if m else '';c=lambda x,y:'g' if x>y else 'r' if x<y else 'n'
    st='<em>MOTM</em>'
    return f'<div class="r"><div class="p {"m" if m=="o" else ""}"><b>{e(o)}</b>{st if m=="o" else ""}</div><u class="{c(a,b)}">{a}</u><u class="{c(b,a)}">{b}</u><div class="p w {"m" if m=="w" else ""}">{st if m=="w" else ""}<b>{e(w)}</b>{ph(w)}</div></div>'
c=lambda x,y:'g' if x>y else 'r' if x<y else 'n'
H=f'''<meta charset=utf-8><style>@font-face{{font-family:A;src:url(file://{R}/tools/milestone/fonts/Anton-Regular.ttf)}}
*{{box-sizing:border-box;margin:0}}body{{width:900px;background:#f6f6f4;font:600 21px "Liberation Sans",Arial,sans-serif;color:#15171b}}
.h{{background:#15171b;color:#fff;padding:26px 40px 30px;border-bottom:8px solid #d71920;text-align:center}}
.h h1{{font:400 34px A;letter-spacing:1px;text-transform:uppercase}}.h p{{font-size:18px;color:#c4c8cf;margin-top:8px}}
.t{{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:24px;margin-top:22px}}.t div{{font:400 32px/1.15 A;text-transform:uppercase}}
.t .l{{text-align:right}}.t .x{{text-align:left;display:flex;align-items:center;gap:12px}}.t img{{width:66px;height:66px;object-fit:contain}}
.t span{{font:400 66px/1 A;padding:10px 20px;display:inline-block;border-radius:10px;margin:0 4px}}
.g{{background:#198a45;color:#fff}}.r_ ,u.r,span.r{{background:#c9252b;color:#fff}}.n{{background:#7b828d;color:#fff}}
.b{{padding:24px 36px 8px}}.r:not(u):not(span){{display:grid;grid-template-columns:1fr 54px 54px 1fr;gap:8px;align-items:stretch;margin-bottom:10px;height:68px}}
.p{{background:#fff;border:1px solid #d9dbde;border-radius:10px;display:flex;align-items:center;gap:12px;padding:0 18px;line-height:1.15}}
.p.w{{justify-content:flex-end;text-align:right;padding-right:10px}}.p img,.p i{{width:52px;height:52px;border-radius:50%;object-fit:cover;object-position:50% 12%;background:#dfe1e4;flex:none}}
.p.m{{background:#f2c230;border-color:#d9a800}}em{{font:400 15px A;background:#15171b;color:#fff;border-radius:5px;padding:4px 8px;font-style:normal;letter-spacing:.5px}}
u{{text-decoration:none;font:400 30px A;border-radius:10px;display:flex;align-items:center;justify-content:center}}
.f{{text-align:center;padding:10px 0 28px;font-size:18px;color:#4b515b}}.f b{{display:block;color:#d71920;font:400 24px A;letter-spacing:1px;margin-top:8px}}</style>
<div class=h><h1>{e(d["comp"])}</h1><p>{e(d["info"])}</p><div class=t><div class=l>{e(d["opp"])}</div><div><span class="{c(d["them"],d["us"])}">{d["them"]}</span><span class="{c(d["us"],d["them"])}">{d["us"]}</span></div><div class=x>{e(d.get("name","WCG eFootball Club"))}</div></div></div>
<div class=b>{"".join(row(r) for r in d["rows"])}</div><div class=f>{e(d.get("note",""))}<b>WCGEFOOTBALL.COM</b></div>'''
t=Path('/tmp/sc.html');t.write_text(H,encoding='utf-8')
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':900,'height':600});g.goto('file:///tmp/sc.html');g.wait_for_timeout(500)
    im=Image.open(io.BytesIO(g.screenshot(full_page=True))).convert('RGB');b.close()
im.save(out,quality=90);print(out,im.size)
