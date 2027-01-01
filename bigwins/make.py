"""WCG Big Wins poster: the five biggest individual wins of the week, from the Match Centre scorecards (window.MC).
Usage (repo root, local server on port 8765):
  python3 tools/bigwins/make.py 2026-12-25 2026-12-31 bigwins/2027-01-01.jpg [--publish] [--style B]
Rules: goal difference first, then goals scored, then newest; one (best) win per player; only wins by 2 or more.
Fewer than 3 such players = no poster. Style E (all five standing, winner in the middle in front and biggest; Romel's choice 25 Dec 2026) when all five have a cut-out in FACE; style D (winner in a bar) when only players 2-5 all have a cut-out in FACE, else style B (tiles)."""
import sys,os,re,json,html,datetime as dt,unicodedata
from playwright.sync_api import sync_playwright
a1,a2,out=sys.argv[1:4];D=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(os.path.join(D,'..','..'));U='http://localhost:8765/'
# cut-out -> [face centre x, top of head, chin], measured on the picture scaled to 300 px wide. Add a line for every new cut-out.
FACE={'potw/cut/alvee.png':(155,0,175),'potw/cut/antu.png':(145,0,155),'potw/cut/fazlerabby.png':(183,0,100),'potw/cut/mdnipusheikh.png':(163,0,150),
'potw/cut/mdwahidurzzaman.png':(140,0,165),'potw/cut/mdyousufhowlader.png':(170,0,158),'potw/cut/muhammadsabid.png':(150,0,155),'potw/cut/nazmul.png':(148,0,165),
'potw/cut/nhrony.png':(150,0,148),'potw/cut/prothamsarker.png':(155,0,135),'potw/cut/rifathossain.png':(170,5,150),'potw/cut/smtajahmed.png':(152,0,155),
'potw/cut/rakinahmedzyan.png':(158,30,202),'potw/cut/mahbuburrahmn.png':(150,34,212),'stars/cut/redoanalazizrafy.webp':(149,0,139),'stars/cut/fahimmoon.webp':(152,0,143),'stars/cut/tasriqalam.webp':(151,0,154),'stars/cut/ruhulamin.webp':(148,0,167),'stars/cut/abdullahalrafi.webp':(150,0,152),'stars/cut/fahim.webp':(142,0,150),'stars/cut/mdraju.webp':(150,0,154),'stars/cut/shojibhossain.webp':(148,0,158)}
KEY={'nazmulnayem':'nazmul'}
key=lambda n:(lambda k:KEY.get(k,k))(re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower()))
cut=lambda n:next((f for f in FACE if os.path.basename(f).rsplit('.',1)[0]==key(n)),None)
e=html.escape
f1=lambda d:f"{d.day} {d:%b}"
A,B=dt.date.fromisoformat(a1),dt.date.fromisoformat(a2)
week=(f"{A.day} – {B.day} {B:%b %Y}" if A.month==B.month else f"{f1(A)} – {f1(B)} {B.year}" if A.year==B.year else f"{f1(A)} {A.year} – {f1(B)} {B.year}")
full=(f"{A.day} – {B.day} {B:%B %Y}" if A.month==B.month else week)
with sync_playwright() as pw:
    br=pw.chromium.launch();g=br.new_page();g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort());g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(1500)
    MC,PHM=g.evaluate("[MC.map(m=>m[6]?[...m.slice(0,6),m[6].map(p=>[wcgSqName(p[0]),...p.slice(1)]),m[7]]:0).filter(Boolean),0]")
    PHM=json.loads(re.search(r'^const PH=(\{.*?\});',open(os.path.join(R,'index.html'),encoding='utf-8').read(),re.M).group(1))
    best={}
    for m in MC:
        if m[1]!='score' or not a1<=(m[7] or '')<=a2:continue
        x=re.match(r'(.+?) \d+[–-]\d+ (.+)$',m[3]);opp=x.group(2) if x.group(1).startswith('WCG') else x.group(1)
        d=dt.date.fromisoformat(m[7])
        for p in m[6]:
            n,gf,ga=p[:3]
            if gf-ga<2:continue
            w=dict(n=n,g=gf,o=ga,opp=opp,w=f"{m[2]} · {f1(d)}",k=(gf-ga,gf,m[7]))
            if n not in best or w['k']>best[n]['k']:best[n]=w
    L=sorted(best.values(),key=lambda w:w['k'],reverse=True);old5='--style' in sys.argv;P=L[:5] if old5 else L[:next((n for n in(7,5,4,3) if len(L)>=n),0)]
    for i,w in enumerate(L[:9]):print(i+1,w['n'],f"{w['g']}–{w['o']}",'v',w['opp'],w['w'],'cut' if cut(w['n']) else 'NO CUT-OUT')
    if len(P)<3:print('NO POSTER: fewer than 3 players with a win by 2 or more');sys.exit()
    HT=open(os.path.join(R,'index.html'),encoding='utf-8').read();HD0=json.loads(re.sub(r'(?<=[{,])([A-Za-z0-9_]+):',r'"\1":',re.search(r'HDS=(\{.*?\})',HT,re.S).group(1)));_a=br.new_page(viewport=dict(width=411,height=900));_a.goto(U+'?apptest',wait_until='load');_a.wait_for_timeout(2500);CT=_a.evaluate('wcgCut');_a.close()
    style='E' if len(P)==5 and all(cut(p['n']) for p in P) else 'D' if len(P)==5 and all(cut(p['n']) for p in P[1:]) else 'B'
    if '--style' in sys.argv:style=sys.argv[sys.argv.index('--style')+1]
    else:style='N'
    size=g.evaluate("async L=>Object.fromEntries(await Promise.all(L.map(u=>new Promise(r=>{const i=new Image;i.onload=()=>r([u,i.height/i.width]);i.onerror=()=>r([u,1.5]);i.src='tools/'+u}))))",list(FACE))
    def body(n,cx,top,head,floor=None,z=1):
        f=cut(n);x,t,c=FACE[f];s=head/(c-t);h=300*s*size[f];y=top-t*s
        if floor:y=max(y,floor-h)
        return y,f'<img src="{U}tools/{f}" style="position:absolute;width:{300*s:.0f}px;left:{cx-x*s:.0f}px;top:{y:.0f}px;z-index:{int(y)}">'
    def rnd(n,s,style=''):
        ph=PHM.get(n)
        if ph:return f'<img src="{U}{ph}" style="width:{s}px;height:{s}px;border-radius:50%;object-fit:cover;{style}">'
        return f'<div class=s style="width:{s}px;height:{s}px;border-radius:50%;background:#2a2b30;color:#fff;display:grid;place-items:center;font-size:{s*.45:.0f}px;{style}">{e("".join(q[0] for q in n.split()[:2]).upper())}</div>'
    logo=U+'tools/potw/wlogo.png'
    CSS=f"""@font-face{{font-family:B;src:url({U}tools/potw/barlowcondensed-800-normal.ttf.woff2)}}@font-face{{font-family:I;src:url({U}tools/potw/inter-wght-normal.ttf.woff2);font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I}}b,h1,.s{{font-family:B;font-weight:800}}b{{text-transform:uppercase;line-height:1}}.fit{{white-space:nowrap}}"""
    # .fit elements shrink until they are no wider than data-w
    FIT="document.querySelectorAll('.fit').forEach(x=>{let s=parseFloat(getComputedStyle(x).fontSize);while(s>10&&x.scrollWidth>+x.dataset.w){s-=.5;x.style.fontSize=s+'px'}})"
    foot='<div style="position:absolute;left:48px;right:48px;bottom:26px;display:flex;justify-content:space-between;font:700 22px I;z-index:9999"><span>WCG eFootball Club</span><span>wcgefootball.com</span></div>'
    t0=P[0];big=f"{t0['g']}–{t0['o']}"
    if style=='N':
        # Neon Esports Dark (1 Jan 2027): winner on top, the others in a grid (2, 3, 4 or 6), every player as a cut-out from cut/ with the head position from HDS
        norm=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
        def fig(n,w,x,y):
            k=CT.get(n) or next((v for a,v in CT.items() if norm(a)==norm(n)),None);q=HD0.get(k) if k else None
            if not q:print('NO CUT-OUT, round photo used:',n);return rnd(n,int(w*1.5),f'position:absolute;left:{x-w*.75:.0f}px;top:{y}px;border:5px solid #E5A93B')
            hh=w/q[1];return f'<img src="{U}cut/{k}.webp" style="position:absolute;height:{hh:.0f}px;left:{x-q[0]*hh:.0f}px;top:{y-q[2]*hh:.0f}px">'
        k=len(P)-1;co=3 if k in(3,6) else 2;ro=2 if k>3 else 1;gw=(1000-16*(co-1))/co;gh=(596-16*(ro-1))/ro;cd=''
        for i,p in enumerate(P[1:]):
            x=40+(i%co)*(gw+16);y=628+(i//co)*(gh+16);hw=92 if ro==2 else 150
            cd+=(f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{gw:.0f}px;height:{gh:.0f}px;border-radius:24px;overflow:hidden;background:linear-gradient(150deg,#1b2740,#101724 60%);border:2px solid #24405a">'
              f'<div style="position:absolute;right:-60px;top:-60px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle,#00D4FF40,transparent 70%)"></div>{fig(p["n"],hw,gw*.72,24)}<div style="position:absolute;inset:0;background:linear-gradient(transparent 42%,#0b111cf2 70%)"></div>'
              f'<div class=s style="position:absolute;left:18px;top:8px;font-size:{92 if ro==2 else 130}px;line-height:1;color:#00D4FF;text-shadow:0 2px 14px #000">{p["g"]}–{p["o"]}</div><div style="position:absolute;left:18px;right:14px;bottom:14px"><b class=fit data-w={gw-36:.0f} style="display:block;width:{gw-36:.0f}px;font-size:38px">{e(p["n"])}</b><p class=fit data-w={gw-36:.0f} style="width:{gw-36:.0f}px;font:600 19px/1.35 I;color:#dbe3ee;margin-top:4px">beat {e(p["opp"])}</p><p style="font:600 17px/1.35 I;color:#E5A93B">{e(p["w"])}</p></div></div>')
        H=f"""<style>{CSS}body{{background:#070B12;color:#fff}}</style><div style="position:absolute;inset:0;background:radial-gradient(700px 420px at 78% 24%,#D61C2A66,transparent),radial-gradient(600px 400px at 0 0,#00D4FF22,transparent)"></div>
<img src="{U}wsplash.webp" style="position:absolute;left:44px;top:32px;height:104px"><div style="position:absolute;left:136px;top:44px;font:800 46px/1 B">WHITECOW GAMING<div style="font:700 21px I;color:#aeb9c9;margin-top:7px">WCG eFootball Club</div></div><div style="position:absolute;right:44px;top:50px;text-align:right;font:700 24px/1.4 I;color:#dbe3ee">This week<br><span style="color:#E5A93B">{full}</span></div>
<div style="position:absolute;left:40px;top:160px;width:1000px;height:452px;border-radius:28px;overflow:hidden;background:linear-gradient(120deg,#101724 30%,#6d0f19);border:3px solid #D61C2A;box-shadow:0 0 50px #D61C2A66">{fig(t0['n'],178,760,26)}<div style="position:absolute;inset:0;background:linear-gradient(90deg,#101724 32%,#10172400 62%),linear-gradient(transparent 76%,#0b111ccc)"></div>
<h1 style="position:absolute;left:34px;top:22px;font-size:92px;line-height:1;text-transform:uppercase">Big <span style="color:#ff3344">wins</span></h1><div style="position:absolute;left:36px;top:122px;background:#E5A93B;color:#14100a;border-radius:10px;padding:8px 16px;font:800 20px I">BIGGEST WIN OF THE WEEK</div><div class=s style="position:absolute;left:30px;top:150px;font-size:210px;line-height:1;text-shadow:0 0 40px #D61C2A">{big}</div><b class=fit data-w=520 style="position:absolute;left:36px;top:352px;width:520px;font-size:56px">{e(t0['n'])}</b><p style="position:absolute;left:37px;bottom:16px;font:600 21px I;color:#dbe3ee">beat {e(t0['opp'])} · {e(t0['w'])}</p></div>{cd}
<div style="position:absolute;left:40px;right:40px;bottom:24px;display:flex;justify-content:space-between;align-items:center;font:600 18px/1.4 I;color:#aeb9c9"><span>How we count: single games from WCG scorecards this week.<br>Biggest goal difference first, then most goals. One win per player.</span><span style="font:800 24px I;color:#fff">wcgefootball.com</span></div>"""
    elif style=='E':
        # places: 2nd and 3rd inside, 4th and 5th outside, winner in the middle
        CX=[540,276,804,112,968];HD=[285,222,222,208,208];TP=[212,318,318,548,548];Z=[60,20,20,40,40];FL=[1090,900,900,1090,1090]
        def fig(i,p):
            f=cut(p['n']);x,t,c=FACE[f];s=HD[i]/(c-t);y=max(TP[i]-t*s,FL[i]-300*s*size[f])
            return f'<img src="{U}tools/{f}" style="position:absolute;width:{300*s:.0f}px;left:{CX[i]-x*s:.0f}px;top:{y:.0f}px;z-index:{Z[i]};filter:drop-shadow(0 0 {22 if i==0 else 12}px rgba(40,0,4,.55))">'
        im=''.join(fig(i,p) for i,p in enumerate(P))
        BX=[(380,964,320,312),(208,1066,164,210),(708,1066,164,210),(36,1066,164,210),(880,1066,164,210)]
        cap=''
        for i,p in enumerate(P):
            x,y,ww,hh=BX[i];big1=i==0
            cap+=(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{ww}px;height:{hh}px;background:{"#141416" if big1 else "#fff"};color:{"#fff" if big1 else "#141416"};border-radius:{24 if big1 else 18}px;text-align:center;z-index:5000;{"box-shadow:0 0 0 6px #fff" if big1 else ""}">'
              +(f'<div style="position:absolute;left:50%;top:-24px;transform:translateX(-50%);background:#D71920;color:#fff;border-radius:99px;padding:6px 20px;font:800 19px I;white-space:nowrap;box-shadow:0 0 0 5px #fff">BIGGEST WIN</div>' if big1 else '')
              +f'<div class=s style="font-size:{172 if big1 else 92}px;line-height:{1.0 if big1 else 1.05};margin-top:{14 if big1 else 4}px;color:{"#fff" if big1 else "#D71920"}">{p["g"]}–{p["o"]}</div>'
              +f'<b class=fit data-w={ww-(30 if big1 else 14)} style="display:block;width:{ww-(30 if big1 else 14)}px;margin:0 auto;font-size:{48 if big1 else 30}px">{e(p["n"])}</b>'
              +f'<p class=fit data-w={ww-14} style="width:{ww-14}px;margin:{8 if big1 else 5}px auto 0;font:600 {20 if big1 else 15}px/1.35 I">beat {e(p["opp"])}</p><p style="font:600 {20 if big1 else 15}px/1.35 I">{e(p["w"])}</p></div>')
        H=f"""<style>{CSS}body{{background:#D71920;color:#fff}}</style><div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#ff6a5e 0,#D71920 46%,#8f0d13 100%)"></div>
<div class=s style="position:absolute;left:-40px;right:-40px;top:250px;text-align:center;font-size:560px;line-height:.8;color:rgba(255,255,255,.13);letter-spacing:-8px">WINS</div>
<h1 style="position:absolute;left:44px;top:40px;font-size:150px;line-height:.86;text-transform:uppercase">Big wins</h1><div style="position:absolute;right:166px;top:62px;text-align:right;font:700 25px/1.4 I">This week<br>{full}</div><img src="{logo}" style="position:absolute;right:40px;top:40px;height:116px">
<div style="position:absolute;inset:0;overflow:hidden">{im}<div style="position:absolute;left:0;right:0;top:880px;bottom:0;background:linear-gradient(transparent,#2a0305 45%);z-index:4000"></div></div>{cap}{foot}"""
    elif style=='D':
        # winner: cut-out on a red block at the left of the black bar, head a little above the bar; round photo only when there is no cut-out
        hc=cut(t0['n']);hx=290 if hc else 224;hero=''
        if hc:
            x,tp,c=FACE[hc];k=164/(c-tp)
            hero=f'<div style="position:absolute;left:36px;top:150px;width:236px;height:276px;overflow:hidden;border-radius:0 0 0 24px;z-index:50"><div style="position:absolute;left:0;right:0;top:46px;bottom:0;background:linear-gradient(#ff5a4f,#b3141b);border-radius:24px 0 0 24px"></div><img src="{U}tools/{hc}" style="position:absolute;width:{300*k:.0f}px;left:{118-x*k:.0f}px;top:{26-tp*k:.0f}px"></div>'
        im=''.join(body(p['n'],156+i*256,[530,455,530,455][i],245,1062)[1] for i,p in enumerate(P[1:]))
        cap=''.join(f'<div style="position:absolute;left:{36+i*256}px;top:1062px;width:240px;height:214px;background:#fff;color:#141416;border-radius:18px;text-align:center;z-index:5000"><div class=s style="font-size:112px;line-height:1.02;color:#D71920">{p["g"]}–{p["o"]}</div><b class=fit data-w=216 style="display:inline-block;max-width:216px;font-size:33px">{e(p["n"])}</b><p class=fit data-w=222 style="width:222px;margin:3px auto 0;font:600 16px/1.35 I">beat {e(p["opp"])}</p><p style="font:600 16px/1.35 I">{e(p["w"])}</p></div>' for i,p in enumerate(P[1:]))
        H=f"""<style>{CSS}body{{background:#D71920;color:#fff}}</style><div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 58%,#ff5a4f 0,#D71920 46%,#8f0d13 100%)"></div>
<div class=s style="position:absolute;left:0;right:0;top:404px;text-align:center;font-size:420px;line-height:.8;color:rgba(255,255,255,.13);letter-spacing:-6px">WINS</div>
<h1 style="position:absolute;left:44px;top:40px;font-size:150px;line-height:.86;text-transform:uppercase">Big wins</h1><div style="position:absolute;right:166px;top:62px;text-align:right;font:700 25px/1.4 I">This week<br>{full}</div><img src="{logo}" style="position:absolute;right:40px;top:40px;height:116px">
<div style="position:absolute;left:36px;right:36px;top:196px;height:230px;background:#141416;border-radius:24px;overflow:hidden">{'' if hc else rnd(t0['n'],166,'position:absolute;left:30px;top:32px;border:5px solid #fff')}<div style="position:absolute;left:{hx}px;top:0;height:180px;width:{694-hx}px;display:flex;align-items:center"><b style="font-size:{72 if len(t0['n'])>9 else 100}px;line-height:.92">{e(t0['n'])}</b></div><div class=s style="position:absolute;right:34px;top:-4px;font-size:226px;line-height:1">{big}</div><p style="position:absolute;left:{hx+2}px;bottom:16px;font:600 20px I;opacity:.85">beat {e(t0['opp'])} · {e(t0['w'])}</p></div>{hero}
<div style="position:absolute;inset:0;overflow:hidden">{im}<div style="position:absolute;left:0;right:0;top:930px;bottom:0;background:linear-gradient(transparent,#2a0305 45%);z-index:4000"></div></div>{cap}{foot}"""
    else:
        n=len(P)-1;box=[(40,610,492,320),(548,610,492,320),(40,946,492,320),(548,946,492,320)]
        if n==3:box[2]=(40,946,1000,320)
        if n==2:box=[(40,610,492,656),(548,610,492,656)]
        t=''
        for i,p in enumerate(P[1:]):
            x,y,w,h=box[i];c=cut(p['n']);k=1.45 if h>400 else 1
            pic=body(p['n'],w-116*k,(250 if h>400 else 22),215*k)[1] if c else rnd(p['n'],int(166*k),f'z-index:902;position:absolute;right:24px;top:{250 if h>400 else 22}px;border:5px solid #fff')
            t+=f'''<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:28px;overflow:hidden;color:#fff;background:{['#D71920','#1b1b1e','#1b1b1e','#D71920'][i]}">{pic}<div style="position:absolute;inset:0;background:linear-gradient(transparent 45%,rgba(0,0,0,.82));z-index:900"></div>
<div style="position:absolute;left:22px;top:6px;font-size:{150*k:.0f}px;line-height:1;z-index:901" class=s>{p['g']}–{p['o']}</div><div style="position:absolute;left:24px;bottom:18px;z-index:901"><b class=fit data-w={270 if w<600 and c else w-60} style="display:block;max-width:{270 if w<600 and c else w-60}px;font-size:44px">{e(p['n'])}</b><p style="font:600 20px/1.35 I">beat {e(p['opp'])}<br>{e(p['w'])}</p></div></div>'''
        H=f"""<style>{CSS}body{{background:#f3f0e9;color:#1b1b1e}}</style><h1 style="position:absolute;left:40px;top:34px;font-size:132px;line-height:.9;text-transform:uppercase">Big <span style="color:#D71920">wins</span></h1><div style="position:absolute;right:170px;top:62px;text-align:right;font:700 26px/1.4 I">This week<br>{full}</div><img src="{logo}" style="position:absolute;right:40px;top:44px;height:112px">
<div style="position:absolute;left:40px;top:196px;width:1000px;height:396px;background:#fff;border-radius:28px;overflow:hidden"><div class=s style="position:absolute;left:36px;top:2px;font-size:400px;line-height:.98;color:#D71920;letter-spacing:-10px">{big}</div>{rnd(t0['n'],172,'position:absolute;right:60px;top:30px;border:6px solid #D71920')}
<div style="position:absolute;right:44px;bottom:26px;text-align:right;width:400px"><b style="font-size:62px;line-height:.92;display:block">{e(t0['n'])}</b><p style="font:600 21px/1.4 I;margin:6px 0 0 -120px">beat {e(t0['opp'])} · {e(t0['w'])}</p></div></div>{t}{foot}"""
    q=br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);q.goto(U+'robots.txt');q.set_content('<!doctype html><meta charset=utf-8>'+H,wait_until='load');q.evaluate('document.fonts.ready');q.wait_for_timeout(500);q.evaluate(FIT)
    op=os.path.join(R,out);os.makedirs(os.path.dirname(op),exist_ok=True);q.screenshot(path=op,type='jpeg',quality=90);br.close()
print('style',style,'saved',out,'|',week)
if '--publish' in sys.argv:
    s=open(os.path.join(R,'index.html'),encoding='utf-8').read();m=re.search(r'^const N=(\[.*?\]);$',s,re.M);N=[x for x in json.loads(m.group(1)) if x[0]!=out]
    old=[x for x in N if x[3]=='Big Wins']
    if len(old)>=4:N.remove(old[-1])
    names=[p['n'] for p in P]
    N.insert(next((i for i,x in enumerate(N) if not x[0].startswith(('events/','news-rewards'))),0),[out,f"WCG Big Wins poster, {week}: "+', '.join(f"{p['n']} {p['g']}–{p['o']}" for p in P),week,'Big Wins',f'Big Wins: {week}',f"{t0['n']} had the biggest win of the week, {big} against {t0['opp']}. Also on the poster: "+', '.join(f"{p['n']} ({p['g']}–{p['o']})" for p in P[1:])+'.'])
    s=s[:m.start(1)]+json.dumps(N,ensure_ascii=False)+s[m.end(1):]
    # home slider (#fCar): one Big Wins slide, always replaced, in front of the Players of the Week slide
    al=html.escape(next(x[1] for x in N if x[0]==out));sl=(f'<!--BIGWINS-SLIDE--><a class="fsl" href="#news" data-more="See all news" data-poster="{out}"><img loading="lazy" decoding="async" src="{out}" alt="{al}" style="object-position:50% 40%">'
        f'<div class="fcap"><span class="kick">WCG Big Wins</span><h2>{e(t0["n"])} wins&nbsp;{big}</h2><span class="dt">{week} · tap to see the full poster</span></div></a><!--/BIGWINS-SLIDE-->')
    s,n=re.subn(r'<!--BIGWINS-SLIDE-->.*?<!--/BIGWINS-SLIDE-->',lambda _:sl,s,count=1,flags=re.S)
    if not n:s=s.replace('<!--POTW-SLIDE-->',sl+'\n<!--POTW-SLIDE-->',1)
    c=s[s.find('id="fCar"'):];c=c[:c.find('</section>')];print('home slider slides:',c.count('class="fsl'),'(tell Romel when it reaches 8)')
    open(os.path.join(R,'index.html'),'w',encoding='utf-8').write(s);print('published in News and the home slider')
