import base64,json,io,sys,datetime,os;os.chdir("/tmp/lg");DAY=(datetime.datetime.utcnow()+datetime.timedelta(hours=6)).strftime("%-d %B %Y")
from PIL import Image
from playwright.sync_api import sync_playwright
R='/home/claude/wcg-website/';b=lambda f:base64.b64encode(open(f,'rb').read()).decode();D=json.load(open('club.json'));K=json.load(open(R+'tools/milestone/players.json'))
SH={'ওয়াসিফ সাবাব':'Wasif Sabab','Mahbubur Rahmn':'Mahbubur Rahman','Tanvir Ahmed':'Tanvir Ahmed Tanin','Abdullah AL Rafi':'Abdullah Al Rafi','Redoan Al Aziz Rafy':'Redoan Al Aziz','MD Omor':'Md Omor','Md Zihadul Islam Sohel':'Zihadul Islam Sohel','Touhidul Islam Roudra':'Touhidul Roudra','Montasir Masud Sajal':'Montasir Sajal','Md Yousuf Howlader':'Md Yousuf Howlader'}
def ph(p):
    i=Image.open(R+p.split('?')[0]).convert('RGB');s=min(i.size);i=i.crop(((i.width-s)//2,0,(i.width+s)//2,s))
    if s<400:i=i.resize((480,480),Image.LANCZOS)
    a=io.BytesIO();i.save(a,'JPEG',quality=93);return 'data:image/jpeg;base64,'+base64.b64encode(a.getvalue()).decode()
def cut(n):
    i=Image.open(R+K[n]['cut']).convert('RGBA');a=io.BytesIO();i.save(a,'PNG');return 'data:image/png;base64,'+base64.b64encode(a.getvalue()).decode(),i.height/i.width,K[n]['face']
C={}
for r in D:C.setdefault(r[1]//50*50,[]).append(r)
L=sorted(C)
MET={50:('#ffe0c2','#c9793a','#8a4a1c','#f0b27e'),100:('#ffffff','#b9c0ca','#7f8794','#eef1f5')};GOLD=('#fff3c0','#d9a036','#a06d12','#ffe9a3')
# columns, photo size per number of players
LAY={1:(1,0),2:(2,0),4:(2,172),6:(3,196),7:(4,176),12:(4,146)}
def poster(k,idx):
    P=C[k];n=len(P);cols,sz=LAY[n];c=MET.get(k,GOLD);mg=f'linear-gradient(135deg,{c[0]},{c[1]} 35%,{c[3]} 58%,{c[2]} 85%,{c[3]})';br=lambda r:''.join(f'<q>{a} <u>{v}</u></q>' for a,v in r[4].items() if v)
    H=''
    for r in P:
        nm=SH.get(r[0],r[0])
        if n<=2:
            u,ra,f=cut(r[0]);fw=(560 if n==1 else 470);s=fw/300;hh=(f[2]-f[1])*s
            H+=f'<div class="c big"><div class="pic"><img src="{u}" style="width:{fw}px;left:calc(50% - {f[0]*s}px);top:26px"></div><div class="tx"><b>{nm}</b><i>{r[1]}</i><small>wins in {r[2]} matches</small><p>{br(r)}</p></div></div>'
        else:H+=f'<div class="c"><img src="{ph(r[3])}" style="width:{sz}px;height:{sz}px"><b>{nm}</b><i>{r[1]}</i><small>wins · {r[2]} played</small>'+(f'<p>{br(r)}</p>' if n<=7 else '')+'</div>'
    nx=L[idx+1] if idx+1<len(L) else None;rng=f'{k} to {k+49} wins'
    return f'''<style>@font-face{{font-family:BC;font-weight:800;src:url(data:font/woff2;base64,{b(R+'tools/potw/barlowcondensed-800-normal.ttf.woff2')})}}@font-face{{font-family:IN;font-weight:100 900;src:url(data:font/woff2;base64,{b(R+'tools/potw/inter-wght-normal.ttf.woff2')})}}
*{{box-sizing:border-box;margin:0}}q{{quotes:none}}q:before,q:after{{content:none}}u{{text-decoration:none}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:IN;color:#fff;background:radial-gradient(circle at 50% 22%,#d31d26,#7d0c12 48%,#1a0406);display:flex;flex-direction:column;padding:30px 36px 26px}}body:before{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,#0000 0 46px,#ffffff08 46px 60px)}}body>*{{position:relative}}h1,b,i,em{{font-family:BC;font-weight:800;font-style:normal}}
.hd{{display:flex;align-items:center;gap:16px}}.hd img{{height:92px}}.hd b{{font-size:37px;line-height:1}}.hd small{{display:block;font-size:22px;font-weight:600;color:#ffd9db;margin-top:4px}}.hd em{{margin-left:auto;background:#0f1013;border-radius:14px;padding:11px 20px;font-size:32px;line-height:1;color:{c[3]}}}
.ti{{display:flex;align-items:center;justify-content:center;gap:24px;margin:2px 0 14px}}.ti h1{{font-size:252px;line-height:.86;background:{mg};-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 8px 10px #0008);padding:0 6px}}.ti div{{font:800 92px/.9 BC}}.ti span{{display:inline-block;font:700 25px IN;background:{mg};color:#17191d;border-radius:99px;padding:8px 20px;margin-top:14px}}
.g{{flex:1;display:flex;flex-wrap:wrap;gap:14px;justify-content:center;min-height:0}}.c{{width:calc((100% - {14*(cols-1)}px)/{cols});background:#0f1013e8;border-radius:24px;border:3px solid {c[1]};display:flex;flex-direction:column;align-items:center;justify-content:{'flex-start' if n in(4,6,7) else 'center'};text-align:center;padding:{ {7:20,4:14}.get(n,10)}px 8px 8px;height:calc((100% - {14*(-(-n//cols)-1)}px)/{-(-n//cols)});overflow:hidden}}
.c>img{{border-radius:50%;object-fit:cover;border:4px solid {c[3]};margin-bottom:7px}}.c b{{font-size:{ {4:42,6:34,7:30,12:29}.get(n,60)}px;line-height:1.04;white-space:nowrap}}.c i{{font-size:{ {4:80,6:78,7:66,12:52}.get(n,150)}px;line-height:.95;color:{c[3]}}}.c small{{font-size:{ {4:23,6:20,7:18.5,12:18}.get(n,28)}px;font-weight:600;color:#d6d9df}}.c p{{margin-top:8px;display:flex;flex-wrap:wrap;gap:4px 5px;justify-content:center}}.c q{{font-size:{ {4:19,6:16.5,7:15.5}.get(n,24)}px;font-weight:600;background:#ffffff17;border-radius:7px;padding:3px 7px;white-space:nowrap;color:#e6e8ec}}.c q u{{color:{c[3]};font-weight:800}}
.big{{padding:0;display:block;position:relative;border-width:4px}}.pic{{position:absolute;inset:0;overflow:hidden;background:radial-gradient(circle at 50% 30%,#e8232b,#8a0d14)}}.pic img{{position:absolute;max-width:none;filter:drop-shadow(0 10px 18px #0008)}}.tx{{position:absolute;left:0;right:0;bottom:0;padding:120px 14px 20px;background:linear-gradient(#0f101300,#0f1013 30%)}}.big b{{display:block;font-size:{84 if n==1 else 58}px}}.big i{{display:block;font-size:{190 if n==1 else 140}px}}.big small{{font-size:{30 if n==1 else 25}px}}.big q{{font-size:{27 if n==1 else 20}px;padding:5px 11px}}
.ft{{display:flex;align-items:center;gap:20px;margin-top:14px}}.ft p{{flex:1;font-size:18.5px;line-height:1.35;font-weight:500;color:#e8d5d6}}.ft div{{background:{mg};color:#17191d;border-radius:14px;padding:10px 20px;font:800 30px/1 BC;text-align:center;white-space:nowrap}}.ft div small{{display:block;font:700 16px IN;margin-bottom:3px}}</style>
<div class="hd"><img src="data:image/png;base64,{b('emblem.png')}"><div><b>WCG eFOOTBALL CLUB</b><small>Wins from 6 communities together</small></div><em>PART {idx+1} OF {len(L)}</em></div>
<div class="ti"><h1>{k}</h1><div>WINS<br>CLUB<br><span>{n} player{"s" if n>1 else ""} · {rng}</span></div></div><div class="g">{H}</div>
<div class="ft"><p>COBEG, ECOB, EFOB, eKickHub: all matches. eFCOB: 2025/26 season. GKEC: 2026.<br>Data: {DAY} · wcgefootball.com</p><div><small>{"NEXT" if nx else "WELL DONE"}</small>{f"{nx} WINS CLUB" if nx else "ALL 40 PLAYERS"}</div></div>'''
# Style N, Neon Esports Dark (since 1 Jan 2027; poster() above is the old red design). Any number of players: first card is wide when the number is odd, 3 columns from 9 players.
import re,unicodedata
IDX=open(R+'index.html',encoding='utf-8').read();norm=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
HD0=json.loads(re.sub(r'(?<=[{,])([A-Za-z0-9_]+):',r'"\1":',re.search(r'HDS=(\{.*?\})',IDX,re.S).group(1)));CT={};U='http://localhost:8765/'
def fig(r,w,x,y):
    n=r[0];k=CT.get(n) or (norm(n) and next((v for a,v in CT.items() if norm(a)==norm(n)),None));q=HD0.get(k) if k else None
    if not q and norm(n)=='mdzihadulislamsohel': # his only photo is a close selfie: cut-out just for posters, head at the top edge of the card (2 Jan 2027)
        q=[.512,.60,0];w*=1.3;x+=22;h=w/q[1];return f'<img src="data:image/webp;base64,{b(R+"tools/milestone/cut/sohel.webp")}" style="position:absolute;height:{h:.0f}px;left:{x-q[0]*h:.0f}px;top:-4px;-webkit-mask:linear-gradient(90deg,transparent,#000 16%,#000 94%,transparent),linear-gradient(#000 70%,transparent 96%);-webkit-mask-composite:source-in;mask-composite:intersect">'
    if not q:print('NO CUT-OUT, round photo used:',n);return f'<img src="{ph(r[3])}" style="position:absolute;width:{w*1.45:.0f}px;height:{w*1.45:.0f}px;border-radius:50%;left:{x-w*.72:.0f}px;top:{y}px;border:4px solid #E5A93B">'
    h=w/q[1];return f'<img src="{U}cut/{k}.webp" style="position:absolute;height:{h:.0f}px;left:{x-q[0]*h:.0f}px;top:{y-q[2]*h:.0f}px{";-webkit-mask:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent)" if k=="mahbuburrahman" else ""}">'
def neon(k,idx):
    P=C[k];n=len(P);co=1 if n==1 else 3 if n>8 else 2;wide=co==2 and n%2 or n==1;rows=-(-(n+(1 if co==2 and wide else 0))//co);T0=372;G=14;H=(1228-T0-G*(rows-1))/rows;cd='';slot=0
    for i,r in enumerate(P):
        big=wide and i==0;W=1000 if big else (1000-G*(co-1))/co;x=40+(slot%co)*((1000-G*(co-1))/co+G);y=T0+slot//co*(H+G);slot+=co if big else 1
        hw=min(H*.34,W*.27,230) if n>2 else 300 if n==1 else 215;sm=H<260;sh=' '.join(f'<q>{a} <u>{v}</u></q>' for a,v in r[4].items() if v);f=max(.62,min(1,H/400,W/490));num=(150*f if H>260 else H*.34) if not big else min(200,H*.5)
        tw=W*(.94 if H>330 else .62)
        cd+=(f'<div class=c style="left:{x:.0f}px;top:{y:.0f}px;width:{W:.0f}px;height:{H:.0f}px;{"border-color:#D61C2A;box-shadow:0 0 40px #D61C2A55" if i==0 else ""}"><div class=gl></div>{fig(r,hw,W*(.76 if W<700 else .8 if n>1 else .68),H*.07)}'
          +(f'<div style="position:absolute;inset:0;background:linear-gradient(transparent 40%,#0b111cf5 72%)"></div>' if H>330 else f'<div style="position:absolute;inset:0;background:linear-gradient(90deg,#101724 34%,#10172400 66%)"></div>')
          +f'<div class=nu style="font-size:{num:.0f}px">{r[1]}<small style="font-size:{15 if sm else max(17,24*f):.0f}px">wins in {r[2]} matches</small></div><div class=tx style="width:{tw:.0f}px"><b class=fit data-w={tw-20:.0f} style="width:{tw-20:.0f}px;font-size:{30 if sm else max(30,52*f):.0f}px">{SH.get(r[0],r[0])}</b><p style="font-size:{12.5 if sm else max(13.5,20*f):.1f}px;{"margin-top:4px;gap:3px 4px" if sm else ""}">{sh}</p></div></div>')
    nx=L[idx+1] if idx+1<len(L) else None
    return f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:BC;font-weight:800;src:url({U}tools/potw/barlowcondensed-800-normal.ttf.woff2)}}@font-face{{font-family:IN;font-weight:100 900;src:url({U}tools/potw/inter-wght-normal.ttf.woff2)}}
*{{box-sizing:border-box;margin:0}}q{{quotes:none}}u{{text-decoration:none;color:#fff;font-weight:800}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:IN;color:#fff;background:radial-gradient(800px 460px at 80% 14%,#D61C2A55,transparent),radial-gradient(600px 400px at 0 0,#00D4FF22,transparent),#070B12}}
.fit{{white-space:nowrap}}.c{{position:absolute;border-radius:24px;overflow:hidden;background:linear-gradient(150deg,#1b2740,#101724 60%);border:2px solid #24405a}}.gl{{position:absolute;right:-40px;top:-60px;width:340px;height:340px;border-radius:50%;background:radial-gradient(circle,#00D4FF3d,transparent 70%)}}
.nu{{position:absolute;left:20px;top:10px;font-family:BC;font-weight:800;line-height:.98;color:#00D4FF;text-shadow:0 2px 16px #000}}.nu small{{display:block;font-family:IN;font-weight:600;color:#dbe3ee;line-height:1.25}}.tx{{position:absolute;left:20px;bottom:14px}}.tx b{{display:block;font-family:BC;font-weight:800;text-transform:uppercase;line-height:1.02}}.tx p{{display:flex;flex-wrap:wrap;gap:5px 6px;margin-top:8px}}.tx q{{background:#0b1220e0;border:1px solid #2b4560;border-radius:8px;padding:3px 8px;font-weight:600;color:#E5A93B;white-space:nowrap}}</style>
<img src="{U}wsplash.webp" style="position:absolute;left:44px;top:32px;height:104px"><div style="position:absolute;left:136px;top:44px;font:800 46px/1 BC">WHITECOW GAMING<div style="font:700 21px IN;color:#aeb9c9;margin-top:7px">WCG eFootball Club</div></div><div style="position:absolute;right:44px;top:50px;text-align:right;font:700 24px/1.4 IN;color:#dbe3ee">Wins Club {idx+1} of {len(L)}<br><span style="color:#E5A93B">Up to {DAY}</span></div>
<div style="position:absolute;left:40px;top:146px;display:flex;gap:26px"><div style="font:800 232px/.94 BC;background:linear-gradient(160deg,#fff3c0,#E5A93B 45%,#a06d12);-webkit-background-clip:text;color:transparent">{k}</div><div style="padding-top:24px;font:800 92px/.92 BC">WINS<br><span style="color:#ff3344">CLUB</span></div></div>
<div style="position:absolute;right:44px;top:186px;width:400px;text-align:right;font:600 24px/1.42 IN;color:#dbe3ee"><b style="display:inline-block;background:#E5A93B;color:#14100a;border-radius:10px;padding:7px 16px;font:800 24px IN;margin-bottom:10px">{n} player{"s" if n>1 else ""}</b><br>Everyone who has {k} to {k+49} wins<br>for WCG, six communities together</div>{cd}
<div style="position:absolute;left:40px;right:40px;bottom:22px;display:flex;justify-content:space-between;align-items:center;font:600 16.5px/1.42 IN;color:#aeb9c9"><span>How we count: official wins added together. COBEG, ECOB, EFOB, eKickHub: all matches.<br>eFCOB: 2025/26 season. GKEC: 2026. A draw is not a win. PESBD and TTSBD: not counted.</span><span style="font:800 23px/1.3 IN;color:#fff;text-align:right">wcgefootball.com{f'<br><span style="font-size:17px;color:#E5A93B">Next: {nx} Wins Club</span>' if nx else ""}</span></div>"""
os.makedirs('/home/claude/out',exist_ok=True)
with sync_playwright() as p:
    B=p.chromium.launch();a=B.new_page(viewport=dict(width=411,height=900));a.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort());a.goto(U+'?apptest',wait_until='load');a.wait_for_timeout(2500);CT.update(a.evaluate('wcgCut'));a.close()
    g=B.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);g.goto(U+'robots.txt')
    for i,k in enumerate(L):
        if len(sys.argv)>1 and str(k) not in sys.argv[1:]:continue
        g.set_content(neon(k,i),wait_until='load');g.wait_for_timeout(600);g.evaluate("document.querySelectorAll('.fit').forEach(x=>{let s=parseFloat(getComputedStyle(x).fontSize);while(s>10&&x.scrollWidth>+x.dataset.w){s-=.5;x.style.fontSize=s+'px'}})")
        print(k,len(C[k]),'overlaps:',g.evaluate("[...document.querySelectorAll('.c')].filter(c=>c.querySelector('.nu').getBoundingClientRect().bottom>c.querySelector('.tx').getBoundingClientRect().top).length"));g.screenshot(path=f'c{k}.png');Image.open(f'c{k}.png').convert('RGB').save(f'/home/claude/out/WCG {k} wins club.jpg',quality=92)
    B.close()
