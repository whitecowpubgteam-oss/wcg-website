"""WCG Players of the Week poster.
Usage (from repo root): python3 tools/potw/make_potw.py spec.json
spec: {"week":"16 – 22 Dec 2026","style":"A|B|C|D","out":"potw/2026-12-22.jpg",
       "players":[{"n":"FaHim","ph":"p/fahim.webp?v=2","pts":21,"line":"3W · 9 goals · 1 MOTM"}, ...]}  (1–12 players, best first)
Styles: A Night grid · B Podium · C Matchday white · D Pitch."""
import json,sys,os,html
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=json.load(open(sys.argv[1]));P=spec['players'][:12];st=spec.get('style','A');N=len(P)
E=lambda s:html.escape(str(s))
def img(p):
    ph=(p.get('ph') or '').split('?')[0]
    f=os.path.join(R,ph) if ph else ''
    return 'file://'+f if f and os.path.exists(f) else ''
def pic(p):
    u=img(p);ini=''.join(w[0] for w in p['n'].split()[:2]).upper()
    if u and st=='D':                       # tiny photo (under 300 px): small and sharp in a circle, never stretched
        from PIL import Image
        if min(Image.open(u[7:]).size)<300:return f'<i class="ini lo"><b style="background-image:url({u})"></b></i>'
    return f'<img src="{u}">' if u else f'<i class="ini">{E(ini)}</i>'
emb='file://'+os.path.join(R,'tools/potw/emblem.png')
anton='file:///usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
head=f'''<!doctype html><html><head><meta charset="utf-8"><style>@font-face{{font-family:A;src:url({anton})}}
*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:900px;font-family:Inter,sans-serif;overflow:hidden;position:relative}}
.ini{{position:absolute;inset:0;display:grid;place-items:center;font:400 64px A;color:rgba(255,255,255,.35);font-style:normal;background:linear-gradient(160deg,#3a1418,#141518)}}'''
head+='.ini.lo{background:linear-gradient(160deg,#3a1418,#141518)!important}.ini.lo b{width:124px;height:124px;border-radius:50%;background-size:cover;background-position:50% 25%;border:3px solid #ffd24a;margin-top:-14px}'
cols=6 if N>6 else max(N,3)
def grid_cards(cls=''):
    o=''
    for i,p in enumerate(P):
        o+=f'<div class="c{" top" if i<3 else ""}">{pic(p)}<span class="rk">#{i+1}</span><span class="pt">{E(p["pts"])}<small>PTS</small></span><span class="nm">{E(p["n"])}<em>{E(p.get("line",""))}</em></span></div>'
    return o
ch=300 if N>6 else 560
if st=='A':
    body=f'''{head}
body{{color:#fff;background:radial-gradient(900px 520px at 85% -10%,rgba(215,25,32,.55),transparent 70%),radial-gradient(700px 500px at 0% 110%,rgba(215,25,32,.35),transparent 70%),linear-gradient(160deg,#17090b,#0d0e11 60%)}}
body:before{{content:'';position:absolute;inset:0;background:repeating-linear-gradient(135deg,rgba(255,255,255,.035) 0 3px,transparent 3px 26px)}}
.hd{{position:absolute;left:56px;top:40px;right:56px;display:flex;align-items:center;gap:22px}}.hd img{{height:104px}}
.k{{font:700 18px Inter;letter-spacing:4px;color:#f2b632}}h1{{white-space:nowrap;font:400 66px/.95 A;text-transform:uppercase}}
.wk{{margin-left:auto;text-align:right}}.wk b{{display:block;font:400 30px A}}.wk span{{font:600 14px Inter;color:#c9ccd2;white-space:nowrap}}
.g{{position:absolute;left:56px;right:56px;top:196px;display:grid;grid-template-columns:repeat({cols},1fr);gap:14px}}
.c{{position:relative;height:{ch}px;border-radius:14px;overflow:hidden;background:#222;border:2px solid rgba(255,255,255,.14);box-shadow:0 10px 26px rgba(0,0,0,.5)}}
.c img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 25%}}
.c:after{{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45),transparent 30%,transparent 50%,rgba(0,0,0,.95))}}
.c.top{{border:3px solid #f2b632}}.rk{{position:absolute;right:10px;top:10px;z-index:2;font:400 20px A;background:#d71920;padding:2px 9px;border-radius:7px}}.top .rk{{background:#f2b632;color:#1b1d21}}
.pt{{position:absolute;left:10px;top:6px;z-index:2;font:400 40px/1 A;color:#f2b632;text-shadow:0 2px 8px rgba(0,0,0,.6)}}.pt small{{display:block;font:700 11px Inter;letter-spacing:2px;color:#fff}}
.nm{{position:absolute;left:8px;right:8px;bottom:10px;z-index:2;font:800 16px/1.15 Inter;text-align:center}}.nm em{{display:block;font:600 11.5px Inter;font-style:normal;color:#f2b632;margin-top:3px}}
.ft{{position:absolute;left:56px;right:56px;gap:28px;white-space:nowrap;bottom:30px;display:flex;justify-content:space-between;font:600 16px Inter;color:#c9ccd2}}.ft b{{color:#fff}}
</style></head><body><div class="hd"><img src="{emb}"><div><div class="k">WCG eFOOTBALL CLUB</div><h1>Players of the week</h1></div><div class="wk"><b>{E(spec["week"].upper())}</b><span>eFCOB · COBEG · TTSBD · GKEC · ECOB · EFOB</span></div></div>
<div class="g">{grid_cards()}</div><div class="ft"><span><b>wcgefootball.com</b> · WCG eFOOTBALL CLUB</span><span>{E(spec.get("foot","Points: 3 per win · 1 per draw · 5 per MOTM · 0.5 per goal"))}</span></div></body></html>'''
elif st=='B':
    top=P[:3];rest=P[3:]
    order=[1,0,2] if len(top)==3 else list(range(len(top)))
    pod=''
    for j in order:
        p=top[j];h=([340,295,275] if rest else [520,450,420])[j]
        pod+=f'<div class="pd p{j+1}" style="height:{h}px">{pic(p)}<span class="medal">{j+1}</span><div class="pi"><b>{E(p["n"])}</b><em>{E(p.get("line",""))}</em><span>{E(p["pts"])} PTS</span></div></div>'
    rows=''.join(f'<div class="r"><span class="rn">{i+4}</span><span class="av">{pic(p)}</span><span class="rt"><b>{E(p["n"])}</b><em>{E(p.get("line",""))}</em></span><span class="rp">{E(p["pts"])}</span></div>' for i,p in enumerate(rest))
    body=f'''{head}
body{{color:#fff;background:linear-gradient(180deg,#0e0f12,#1a0a0c);}}
body:before{{content:'';position:absolute;left:-200px;right:-200px;top:-260px;height:760px;background:radial-gradient(closest-side,rgba(215,25,32,.65),transparent);}}
.hd{{position:absolute;left:0;right:0;top:34px;text-align:center}}.hd img{{height:70px}}
h1{{font:400 58px/1 A;letter-spacing:1px;margin-top:6px}}.wk{{font:700 17px Inter;letter-spacing:3px;color:#f2b632;margin-top:6px}}
.pod{{position:absolute;left:0;right:0;top:{212 if rest else 235}px;display:flex;justify-content:center;align-items:flex-end;gap:18px}}
.pd{{position:relative;width:{230 if rest else 270}px;border-radius:18px;overflow:hidden;border:3px solid #f2b632;box-shadow:0 18px 40px rgba(0,0,0,.55)}}.pd.p2,.pd.p3{{border-color:#c9ccd2}}.pd.p1{{width:{265 if rest else 310}px}}
.pd img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 22%}}.pd:after{{content:'';position:absolute;inset:0;background:linear-gradient(180deg,transparent 45%,rgba(0,0,0,.95))}}
.medal{{position:absolute;left:12px;top:12px;z-index:2;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;font:400 26px A;background:#f2b632;color:#1b1d21;box-shadow:0 4px 12px rgba(0,0,0,.4)}}.p2 .medal,.p3 .medal{{background:#d9dce1}}
.pi{{position:absolute;left:14px;right:14px;bottom:14px;z-index:2}}.pi b{{display:block;font:800 21px/1.1 Inter}}.pi em{{display:block;font:600 13px Inter;font-style:normal;color:#e7c46a;margin:4px 0 8px}}.pi span{{display:inline-block;font:400 22px A;background:#d71920;padding:3px 12px;border-radius:8px}}
.list{{position:absolute;left:70px;right:70px;top:582px;display:flex;flex-wrap:wrap;justify-content:center;gap:12px 18px}}
.r{{width:340px;display:flex;align-items:center;gap:10px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.1);border-radius:12px;padding:9px 12px 9px 8px}}
.rn{{font:400 22px A;color:#f2b632;width:24px;text-align:center}}.av{{position:relative;width:42px;height:42px;border-radius:50%;overflow:hidden;flex:none}}.av img{{width:100%;height:100%;object-fit:cover}}.av .ini{{font-size:18px}}
.rt{{flex:1;min-width:0}}.rt b{{display:block;font:700 14px Inter;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.rt em{{font:500 11px Inter;font-style:normal;color:#b9bdc4}}.rp{{font:400 24px A}}
.ft{{position:absolute;left:0;right:0;bottom:20px;text-align:center;font:600 14px Inter;color:#9ea3ab}}.ft b{{color:#fff}}
</style></head><body><div class="hd"><img src="{emb}"><h1>PLAYERS OF THE WEEK</h1><div class="wk">{E(spec["week"].upper())}</div></div>
<div class="pod">{pod}</div>{('<div class="list">'+rows+'</div>') if rest else ''}<div class="ft"><b>wcgefootball.com</b> · {E(spec.get("foot","Points: 3 per win · 1 per draw · 5 per MOTM · 0.5 per goal"))}</div></body></html>'''
elif st=='C':
    body=f'''{head}
body{{color:#1b1d21;background:#f4f2ee}}
.band{{position:absolute;left:-60px;top:-40px;width:760px;height:230px;background:#d71920;transform:skewX(-14deg)}}
.band2{{position:absolute;left:640px;top:-40px;width:40px;height:230px;background:#1b1d21;transform:skewX(-14deg)}}
.hd{{position:absolute;left:52px;top:34px;display:flex;align-items:center;gap:18px;color:#fff}}.hd img{{height:96px}}
h1{{font:400 60px/.95 A;white-space:nowrap}}.k{{font:700 16px Inter;letter-spacing:4px;color:#ffd9a0}}
.wk{{position:absolute;right:56px;top:52px;text-align:right}}.wk b{{display:block;font:400 34px A}}.wk span{{font:700 13px Inter;letter-spacing:2px;color:#6b7078}}
.g{{position:absolute;left:56px;right:56px;top:210px;display:grid;grid-template-columns:repeat({cols},1fr);gap:14px}}
.c{{position:relative;height:{ch}px;border-radius:6px;overflow:hidden;background:#ddd;box-shadow:0 8px 20px rgba(0,0,0,.18);clip-path:polygon(0 0,100% 0,100% 88%,86% 100%,0 100%)}}
.c img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 25%}}.c .ini{{background:linear-gradient(160deg,#cfcfcf,#9a9a9a)}}
.c:after{{content:'';position:absolute;left:0;right:0;bottom:0;height:46%;background:linear-gradient(180deg,transparent,rgba(20,4,6,.92))}}
.c.top{{outline:4px solid #d71920;outline-offset:-4px}}
.rk{{position:absolute;left:0;top:0;z-index:2;font:400 20px A;background:#1b1d21;color:#fff;padding:4px 10px}}.top .rk{{background:#d71920}}
.pt{{position:absolute;right:8px;top:6px;z-index:2;font:400 38px/1 A;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.7);text-align:right}}.pt small{{display:block;font:700 10px Inter;letter-spacing:2px}}
.nm{{position:absolute;left:10px;right:10px;bottom:12px;z-index:2;font:800 15px/1.15 Inter;color:#fff}}.nm em{{display:block;font:600 11px Inter;font-style:normal;color:#ffb3b5;margin-top:3px}}
.ft{{position:absolute;left:56px;right:56px;gap:28px;white-space:nowrap;bottom:28px;display:flex;justify-content:space-between;font:700 15px Inter;color:#6b7078}}.ft b{{color:#d71920}}
</style></head><body><div class="band"></div><div class="band2"></div><div class="hd"><img src="{emb}"><div><div class="k">WCG eFOOTBALL CLUB</div><h1>PLAYERS OF THE WEEK</h1></div></div>
<div class="wk"><b>{E(spec["week"].upper())}</b><span>{E(spec.get("srcs","ALL COMMUNITIES"))}</span></div><div class="g">{grid_cards()}</div>
<div class="ft"><span><b>wcgefootball.com</b></span><span>{E(spec.get("foot","Points: 3 per win · 1 per draw · 5 per MOTM · 0.5 per goal"))}</span></div></body></html>'''
else:
    body=f'''{head}
body{{color:#fff;background:repeating-linear-gradient(90deg,#0f3b22 0 100px,#0c331d 100px 200px)}}
body:before{{content:'';position:absolute;inset:0;background:radial-gradient(800px 500px at 50% 40%,rgba(255,255,255,.08),transparent 70%),linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,.1) 35%,rgba(0,0,0,.6))}}
.lines{{position:absolute;inset:26px;border:3px solid rgba(255,255,255,.18);border-radius:6px}}.lines:before{{content:'';position:absolute;left:50%;top:-3px;bottom:-3px;border-left:3px solid rgba(255,255,255,.14)}}.lines:after{{content:'';position:absolute;left:50%;top:50%;width:220px;height:220px;margin:-110px;border:3px solid rgba(255,255,255,.14);border-radius:50%}}
.hd{{position:absolute;left:56px;right:56px;top:44px;display:flex;align-items:center;gap:18px}}.hd img{{height:90px}}h1{{font:400 60px/.95 A;white-space:nowrap}}.k{{font:700 16px Inter;letter-spacing:4px;color:#ffd24a}}
.wk{{margin-left:auto;text-align:right;background:#d71920;padding:10px 18px;border-radius:10px}}.wk b{{display:block;font:400 28px A}}.wk span{{font:700 12px Inter;letter-spacing:2px}}
.g{{position:absolute;left:56px;right:56px;top:196px;display:grid;grid-template-columns:repeat({cols},1fr);gap:14px}}
.c{{position:relative;height:{ch}px;border-radius:16px 16px 40px 40px;overflow:hidden;background:linear-gradient(180deg,#e8c25a,#8a6a1e);padding:4px;box-shadow:0 12px 26px rgba(0,0,0,.5)}}
.c:not(.top){{background:linear-gradient(180deg,#d9dde2,#6d737b)}}
.c img,.c .ini{{position:absolute;inset:4px;width:calc(100% - 8px);height:calc(100% - 8px);object-fit:cover;object-position:50% 25%;border-radius:12px 12px 36px 36px}}
.c:after{{content:'';position:absolute;inset:4px;border-radius:12px 12px 36px 36px;background:linear-gradient(180deg,rgba(0,0,0,.45),transparent 30%,transparent 50%,rgba(0,0,0,.95))}}
.rk{{position:absolute;right:12px;top:10px;z-index:2;font:400 18px A;color:#ffd24a}}.pt{{position:absolute;left:12px;top:8px;z-index:2;font:400 42px/1 A;color:#fff}}.pt small{{display:block;font:700 10px Inter;letter-spacing:2px;color:#ffd24a}}
.nm{{position:absolute;left:10px;right:10px;bottom:18px;z-index:2;font:800 15px/1.15 Inter;text-align:center}}.nm em{{display:block;font:600 11px Inter;font-style:normal;color:#ffd24a;margin-top:3px}}
.ft{{position:absolute;left:56px;right:56px;gap:28px;white-space:nowrap;bottom:40px;display:flex;justify-content:space-between;font:700 15px Inter;color:rgba(255,255,255,.8)}}
</style></head><body><div class="lines"></div><div class="hd"><img src="{emb}"><div><div class="k">WCG eFOOTBALL CLUB</div><h1>PLAYERS OF THE WEEK</h1></div><div class="wk"><b>{E(spec["week"].upper())}</b><span>{E(spec.get("srcs","ALL COMMUNITIES"))}</span></div></div>
<div class="g">{grid_cards()}</div><div class="ft"><span>wcgefootball.com</span><span>{E(spec.get("foot","Points: 3 per win · 1 per draw · 5 per MOTM · 0.5 per goal"))}</span></div></body></html>'''
tmp=os.path.join(R,'tools/potw/_render.html');open(tmp,'w').write(body)
out=os.path.join(R,spec.get('out','tools/potw/out.jpg'));os.makedirs(os.path.dirname(out),exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':900},device_scale_factor=1.5)
    pg.goto('file://'+tmp);pg.wait_for_timeout(900);pg.screenshot(path=out,type='jpeg',quality=88);b.close()
os.remove(tmp);print('saved',out)
