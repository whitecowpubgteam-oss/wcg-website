"""COBEG win milestones poster (Facebook): who reached 200+, and who is closest to the next 50-win milestone.
Usage (repo root, site served on :8765): python3 tools/cobeg/make_poster.py out.jpg "23 December 2026"
Matches needed = wins needed / (wins / matches played), rounded up: an estimate, always labelled "about"."""
import os,sys,math,html as H
from playwright.sync_api import sync_playwright
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(os.path.join(D,'..','..'));K=os.path.join(R,'tools','rank')
out,day=sys.argv[1:3];RED='#e11b22';GOLD='#ffcf3d'
SHOW={'Al Vèè':'Alvee'};NOPIC={'Redwanul Islam'}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    pg.route('**/*',lambda r:r.continue_() if 'localhost:8765' in r.request.url else r.abort())
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(2500)
    C=pg.evaluate("CBALL.map(r=>({n:r[0],p:r[2],w:r[3],f:(wcgPhoto(r[0])||'').split('?')[0]}))")
    C.sort(key=lambda r:-r['w']);e=H.escape;nm=lambda r:e(SHOW.get(r['n'],r['n']))
    def pic(r,cls):
        return f'<img class="{cls}" src="file://{R}/{r["f"]}">' if r['f'] and r['n'] not in NOPIC else f'<div class="{cls} in">{e(r["n"][0])}</div>'
    steps=''.join(f'<div class="st"><b>{t}</b><span>WINS</span><i>{sum(r["w"]>=t for r in C)} player{"s" if sum(r["w"]>=t for r in C)!=1 else ""}</i></div>' for t in (50,100,150,200,250,300))
    done=''.join(f'<div class="ac{" top" if i==0 else ""}"><div class="ph">{pic(r,"pi")}<em>{r["w"]//50*50} WINS ✓</em></div><h3>{nm(r)}</h3><p>{r["w"]} wins · {r["p"]} matches</p></div>' for i,r in enumerate(C[:5]))
    nx=lambda w:(w//50+1)*50
    near=sorted([r for r in C if r['w']>=30],key=lambda r:(nx(r['w'])-r['w'],-r['w']))[:6]
    rows=''
    for r in near:
        t=nx(r['w']);g=t-r['w'];m=math.ceil(g*r['p']/r['w'])
        rows+=f'<div class="nx">{pic(r,"av")}<div class="mid"><h3>{nm(r)}</h3><p><b>{g} wins</b> to reach <b>{t}</b></p><div class="bar"><i style="width:{r["w"]/t*100:.0f}%"></i></div><small>{r["w"]} / {t}</small></div><div class="mt"><small>ABOUT</small><b>{m}</b><small>MATCHES</small></div></div>'
    doc=f'''<meta charset=utf-8><style>
@font-face{{font-family:B;src:url(file://{K}/barlowcondensed-800-normal.ttf.woff2)}}@font-face{{font-family:I;src:url(file://{K}/inter-wght-normal.ttf.woff2);font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I;color:#fff;background:radial-gradient(ellipse 90% 45% at 50% 0,#8d0d14,#2a0709 60%,#0f0f12)}}
h3{{font:800 25px/1.05 B}}
.wm{{position:absolute;right:-70px;top:-50px;height:430px;opacity:.1}}
.hd{{position:absolute;left:44px;top:34px;right:44px;display:flex;gap:22px;align-items:center}}.hd img{{height:118px}}
.hd h1{{font:800 82px/.9 B}}.hd h1 span{{color:{GOLD}}}.hd p{{font:600 21px I;color:#e8dcdc;margin-top:9px}}
.lad{{position:absolute;left:44px;right:44px;top:186px;display:grid;grid-template-columns:repeat(6,1fr);gap:9px;align-items:end;height:150px}}
.st{{background:#17171b;border-top:5px solid {RED};border-radius:9px 9px 0 0;text-align:center;padding-top:9px;display:flex;flex-direction:column}}
.st:nth-child(1){{height:104px}}.st:nth-child(2){{height:113px}}.st:nth-child(3){{height:122px}}.st:nth-child(4){{height:131px}}.st:nth-child(5){{height:140px}}.st:nth-child(6){{height:150px;border-color:{GOLD}}}
.st b{{font:800 44px/.95 B}}.st span{{font:700 11px I;letter-spacing:2px;color:#b5b8bf}}.st i{{font:normal 700 15px I;color:{GOLD};margin-top:5px}}
.sec{{position:absolute;left:44px;right:44px;font:800 34px/1 B;display:flex;align-items:center;gap:14px}}.sec::after{{content:"";flex:1;height:3px;background:{RED}}}
.done{{position:absolute;left:44px;right:44px;top:410px;display:grid;grid-template-columns:1.24fr 1fr 1fr 1fr 1fr;gap:13px;align-items:end}}
.ph{{position:relative}}.pi{{display:block;width:100%;height:218px;object-fit:cover;object-position:50% 18%;border-radius:12px;border:3px solid {RED}}}.top .pi{{height:250px;border-color:{GOLD}}}
.ph em{{position:absolute;left:50%;bottom:-13px;transform:translateX(-50%);white-space:nowrap;background:{GOLD};color:#17171b;font:800 21px/1 B;padding:5px 13px 4px;border-radius:99px}}
.ac h3{{text-align:center;margin-top:22px;white-space:nowrap}}.ac p{{text-align:center;font:600 14px I;color:#c9ccd2;margin-top:4px}}
.nxt{{position:absolute;left:44px;right:44px;top:826px;display:grid;grid-template-columns:1fr 1fr;gap:13px}}
.nx{{background:#1b1b20;border:1px solid #37373e;border-radius:14px;height:130px;display:flex;align-items:center;gap:14px;padding:0 0 0 14px;overflow:hidden}}
.av{{width:88px;height:88px;flex:none;border-radius:50%;object-fit:cover;object-position:50% 20%;border:3px solid {GOLD}}}.in{{display:grid;place-items:center;background:#33333a;font:800 44px B}}
.mid{{flex:1;min-width:0}}.mid p{{font:600 15px I;color:#d5d8dd;margin:4px 0 8px}}.mid p b{{color:{GOLD}}}.bar{{height:8px;border-radius:9px;background:#3a3a42;overflow:hidden}}.bar i{{display:block;height:100%;background:{GOLD}}}.mid small{{font:600 12px I;color:#a6a9b0}}
.mt{{width:104px;height:100%;background:{RED};display:flex;flex-direction:column;align-items:center;justify-content:center}}.mt b{{font:800 58px/.9 B}}.mt small{{font:700 11px I;letter-spacing:1.5px}}
.nt{{position:absolute;left:44px;right:44px;top:1257px;text-align:center;font:500 14.5px/1.35 I;color:#c4c7cd}}
.ft{{position:absolute;left:0;right:0;bottom:0;height:46px;background:{RED};display:flex;justify-content:space-between;align-items:center;padding:0 44px;font:700 16px I}}
</style><img class="wm" src="file://{K}/emblem.png"><div class="hd"><img src="file://{K}/emblem.png"><div><h1>COBEG WIN <span>MILESTONES</span></h1><p>Every 50 wins is a new milestone. How close are you?</p></div></div>
<div class="lad">{steps}</div><div class="sec" style="top:363px">ALREADY ACHIEVED</div><div class="done">{done}</div>
<div class="sec" style="top:776px">NEXT UP: ALMOST THERE</div><div class="nxt">{rows}</div>
<div class="nt">“About” matches is an estimate from each player’s own wins per match on COBEG. Win more, get there sooner!</div>
<div class="ft"><span>COBEG all-time stats · {e(day)}</span><span>wcgefootball.com</span></div>'''
    t=os.path.join(D,'_p.html');open(t,'w').write(doc)
    pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);pg.goto('file://'+t);pg.wait_for_timeout(800);pg.screenshot(path=t+'.png');b.close()
Image.open(t+'.png').convert('RGB').save(out,quality=93,subsampling=0,progressive=True);os.remove(t);os.remove(t+'.png')
print([(r['n'],nx(r['w'])-r['w']) for r in near])
