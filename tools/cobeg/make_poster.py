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
.sec{{position:absolute;left:44px;right:44px;font:800 38px/1 B;display:flex;align-items:center;gap:14px}}.sec::after{{content:"";flex:1;height:3px;background:{RED}}}.sec.s{{font-size:29px}}
.nxt{{position:absolute;left:44px;right:44px;top:234px;display:grid;grid-template-columns:1fr 1fr;gap:14px}}
.nx{{background:#1b1b20;border:1px solid #37373e;border-radius:16px;height:174px;display:flex;align-items:center;gap:15px;padding:0 0 0 15px;overflow:hidden}}.nx h3{{font-size:29px}}
.av{{width:114px;height:114px;flex:none;border-radius:50%;object-fit:cover;object-position:50% 20%;border:4px solid {GOLD}}}.in{{display:grid;place-items:center;background:#33333a;font:800 56px B}}
.mid{{flex:1;min-width:0}}.mid p{{font:600 17px I;color:#d5d8dd;margin:6px 0 10px}}.mid p b{{color:{GOLD};font-weight:800}}.bar{{height:10px;border-radius:9px;background:#3a3a42;overflow:hidden}}.bar i{{display:block;height:100%;background:{GOLD}}}.mid small{{display:block;margin-top:5px;font:600 13px I;color:#b0b3ba}}
.mt{{width:112px;height:100%;background:{RED};display:flex;flex-direction:column;align-items:center;justify-content:center}}.mt b{{font:800 76px/.9 B}}.mt small{{font:700 12px I;letter-spacing:1.5px}}
.how{{position:absolute;left:44px;right:44px;top:800px;height:132px;background:#f3f3f4;color:#17171b;border-radius:16px;display:grid;grid-template-columns:1.25fr 1fr 1fr 1fr;align-items:center;overflow:hidden}}
.how div{{text-align:center;border-left:2px solid #d9d9dd;padding:0 8px}}.how div:first-child{{border:0;text-align:left;padding:0 10px 0 22px}}.how h4{{font:800 30px/1 B}}.how p{{font:600 14.5px/1.3 I;color:#55585f;margin-top:5px}}.how b{{display:block;font:800 46px/.95 B;color:{RED}}}.how span{{font:700 14px I;color:#33353b}}
.done{{position:absolute;left:44px;right:44px;top:1004px;display:grid;grid-template-columns:repeat(5,1fr);gap:10px}}
.ac{{text-align:center}}.pi{{width:92px;height:92px;border-radius:50%;object-fit:cover;object-position:50% 15%;border:3px solid {RED};display:block;margin:0 auto}}.top .pi{{border-color:{GOLD}}}
.ph em{{display:inline-block;position:relative;margin-top:-14px;background:{GOLD};color:#17171b;font:800 17px/1 B;padding:4px 10px 3px;border-radius:99px}}.ac h3{{font-size:21px;margin-top:4px}}.ac p{{font:600 12.5px I;color:#c0c3c9;margin-top:2px}}
.lad{{position:absolute;left:44px;right:44px;top:1194px;display:grid;grid-template-columns:repeat(6,1fr);gap:8px}}
.st{{background:#1b1b20;border-top:4px solid {RED};border-radius:8px;text-align:center;padding:6px 0 7px}}.st b{{font:800 27px/1 B}}.st span{{font:700 10px I;letter-spacing:1px;color:#b5b8bf;margin-left:4px}}.st i{{display:block;font:normal 700 13px I;color:{GOLD}}}.st:last-child{{border-color:{GOLD}}}
.nt{{position:absolute;left:44px;right:44px;top:1268px;text-align:center;font:500 14px/1.35 I;color:#c4c7cd}}
.ft{{position:absolute;left:0;right:0;bottom:0;height:46px;background:{RED};display:flex;justify-content:space-between;align-items:center;padding:0 44px;font:700 16px I}}
</style><img class="wm" src="file://{K}/emblem.png"><div class="hd"><img src="file://{K}/emblem.png"><div><h1>COBEG WIN <span>MILESTONES</span></h1><p>Every 50 wins is a new milestone. How close are you?</p></div></div>
<div class="sec" style="top:180px">NEXT UP: ALMOST THERE</div><div class="nxt">{rows}</div>
<div class="how"><div><h4>WHAT ABOUT YOU?</h4><p>Matches it takes to win 50 more, if you win:</p></div><div><b>125</b><span>4 out of 10</span></div><div><b>100</b><span>5 out of 10</span></div><div><b>84</b><span>6 out of 10</span></div></div>
<div class="sec s" style="top:958px">ALREADY ACHIEVED</div><div class="done">{done}</div><div class="lad">{steps}</div>
<div class="nt">“About” matches is an estimate from each player’s own wins per match on COBEG. Win more, get there sooner!</div>
<div class="ft"><span>COBEG all-time stats · {e(day)}</span><span>wcgefootball.com</span></div>'''
    t=os.path.join(D,'_p.html');open(t,'w').write(doc)
    pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);pg.goto('file://'+t);pg.wait_for_timeout(800);pg.screenshot(path=t+'.png');b.close()
Image.open(t+'.png').convert('RGB').save(out,quality=93,subsampling=0,progressive=True);os.remove(t);os.remove(t+'.png')
print([(r['n'],nx(r['w'])-r['w']) for r in near])
