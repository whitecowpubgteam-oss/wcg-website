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
with sync_playwright() as p:
    B=p.chromium.launch();g=B.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    for i,k in enumerate(L):
        g.set_content(poster(k,i));g.evaluate("Promise.all([document.fonts.load('800 50px BC'),document.fonts.load('600 20px IN')])");g.wait_for_timeout(500);print(k,len(C[k]),g.evaluate("[document.querySelector('.ft').getBoundingClientRect().bottom,[...document.querySelectorAll('.c')].filter(x=>x.scrollHeight>x.clientHeight+1).length,[...document.querySelectorAll('.c b')].filter(x=>x.scrollWidth>x.parentNode.clientWidth-8).map(x=>x.textContent)]"));g.screenshot(path=f'c{k}.png');Image.open(f'c{k}.png').convert('RGB').save(f'/home/claude/out/WCG {k} wins club.jpg',quality=92)
    B.close()
for nm,ks in(('s1',L[:4]),('s2',L[4:])):
    S=Image.new('RGB',(1640,2050),'#888')
    for i,k in enumerate(ks):S.paste(Image.open(f'c{k}.png').convert('RGB').resize((810,1012)),((i%2)*820+5,(i//2)*1022+5))
    S.save(nm+'.png')
