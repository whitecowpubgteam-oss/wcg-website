"""Group-photo posters (Romel, 2 Jan 2027: "I like group poster"). Site served on :8765, run from the repo root.
  python3 tools/group/group.py wins 200              needs /tmp/lg/club.json (wins_club_data.py) -> /tmp/lg/c200.png (wins_club_publish.py takes it from there)
  python3 tools/group/group.py community PESBD out.jpg      live numbers from the page; arrows/climber from tools/community/snap when a snapshot is 5+ days old
Always look at the picture: every face visible. Romel, 2 Jan 01:30: he LIKES this design (coloured glow, big 200), only the players must be easy to see: big, no dark fade over the bodies. 01:33: photos must look NATURAL: no brightness, contrast, colour or white edge on them."""
import json,re,sys,io,os,base64,datetime
from PIL import Image
from playwright.sync_api import sync_playwright as S
U='http://localhost:8765/';t=open('index.html',encoding='utf-8').read();TZ=datetime.timezone(datetime.timedelta(hours=6));TD=datetime.datetime.now(TZ)
H=json.loads(re.search(r'const HDS=(\{.*?\})',t).group(1));C=json.loads(re.search(r'const CUT=(\{.*?\})',t).group(1))
SO='data:image/webp;base64,'+base64.b64encode(open('tools/milestone/cut/sohel.webp','rb').read()).decode();H['sohel']=[.512,.60,0];C['Md Zihadul Islam Sohel']='sohel'
SH={'Tanvir Ahmed':'Tanvir Ahmed Tanin','Mahbubur Rahmn':'Mahbubur Rahman','Md Zihadul Islam Sohel':'Zihadul Islam Sohel','Md Nipu Sheikh':'Nipu Sheikh','Md Wahidur Zzaman':'Wahidur Zzaman','Md Yousuf Howlader':'Yousuf Howlader','Abdullah AL Rafi':'Abdullah Al Rafi','ওয়াসিফ সাবাব':'Wasif Sabab','আসিফ আহমেদ':'Asif Ahmed','Redoan Al Aziz Rafy':'Redoan Al Aziz','MD Omor':'Md Omor'}
nm=lambda n:SH.get(n,n)
# Fire + Blue background for all new posters (Romel, 2 Jan 2027). Photos natural: no glow, no light, only the soft shadow
FIRE='linear-gradient(#05080f40,#05080f40),linear-gradient(transparent 40%,#05080fee 57%),url(data:image/jpeg;base64,'+base64.b64encode(open('tools/firelook/pf.jpg','rb').read()).decode()+') 50% 0/100% 100%'
def fig(n,w,x,y,f=''):
    k=C[n];q=H[k]
    if k=='sohel':w*=1.3
    h=w/q[1];m='-webkit-mask:linear-gradient(90deg,transparent,#000 14%,#000 94%,transparent),linear-gradient(transparent,#000 7%,#000 86%,transparent);-webkit-mask-composite:source-in;mask-composite:intersect;' if k=='sohel' else '-webkit-mask:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent);' if k=='mahbuburrahman' else '-webkit-mask:linear-gradient(90deg,#000 88%,transparent 99%);' if k=='tanvirahmed-r' else ''
    return f'<img src="{SO if k=="sohel" else U+"cut/"+k+".webp"}" style="position:absolute;height:{h:.0f}px;left:{x-q[0]*h:.0f}px;top:{y-q[2]*h:.0f}px;{m}{f}">'
# x, head width, y from the base line, layer; first = the best player
SL={1:[(540,250,-20,9)],2:[(318,206,10,9),(762,206,10,8)],3:[(540,160,10,9),(216,140,44,7),(864,140,44,7)],4:[(405,134,30,9),(675,134,30,8),(146,126,44,7),(934,126,44,7)],
5:[(540,142,30,9),(306,128,20,7),(774,128,20,7),(118,112,74,6),(962,112,74,6)],6:[(418,130,56,9),(664,130,56,8),(146,118,64,7),(936,118,64,7),(284,108,-62,4),(800,108,-62,4)],7:[(540,138,56,9),(304,124,24,7),(776,124,24,7),(112,108,80,6),(968,108,80,6),(422,98,-82,3),(658,98,-82,3)]}
def squad(names,Y,base,gr=1): # gr = players bigger when the list is small
    L=list(names);sl=SL[len(L)];SEL='Md Zihadul Islam Sohel'
    if len(L)>=6 and SEL in L: # close selfie without a body: never in the back row
        i=L.index(SEL)
        if i>=(4 if len(L)==6 else 5):L[i],L[2]=L[2],L[i]
    h=''
    for n,(x,w,y,z) in zip(L,sl):
        if len(L)>2:w*=1.14 if z>5 else 1.1;y=y*1.12 if y>0 else y*1.05
        b4=z<5;w*=gr*(.99 if b4 and gr>1 else 1);y=y*gr-(50 if b4 and gr>1 else 0)
        q=H[C[n]]
        if n==SEL:y+=62
        elif z>5:w=min(w*1.16,max(w,(base-Y-y)*q[1]/(1-q[2])))  # the body goes down to the list
        bk='';
        if z<5:w=w if gr>1 else max(w,min(w*1.2,400*q[1]));y+=14;bk='-webkit-mask:linear-gradient(#000 82%,transparent);' if w/q[1]<480*gr else ''  # back row: no straight bottom edge
        h+=fig(n,w,x,Y+y,f'z-index:{z};filter:drop-shadow(0 4px 12px #0009);{bk}')
    return h
F=f'''<meta charset=utf-8><style>@font-face{{font-family:BC;font-weight:800;src:url({U}tools/potw/barlowcondensed-800-normal.ttf.woff2)}}@font-face{{font-family:IN;font-weight:100 900;src:url({U}tools/potw/inter-wght-normal.ttf.woff2)}}*{{box-sizing:border-box;margin:0}}u,i,em{{text-decoration:none;font-style:normal}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:IN;color:#fff;background:#070B12}}.hd{{position:absolute;left:0;right:0;top:24px;display:flex;justify-content:center;align-items:center;gap:10px;font-size:22px;font-weight:700;z-index:20}}.hd img{{height:50px}}.ft{{position:absolute;left:38px;right:38px;bottom:22px;display:flex;justify-content:space-between;align-items:flex-end;font-size:17.5px;line-height:1.35;color:#b9c5d6;z-index:20}}.ft b{{color:#fff;font-size:21px}}.up{{color:#2fd06b}}.dn{{color:#ff7a84}}.st{{position:absolute;inset:0 0 auto;overflow:hidden}}.fd{{position:absolute;left:0;right:0;z-index:10}}.g{{position:absolute;left:38px;right:38px;display:grid;grid-template-columns:1fr 1fr;z-index:12}}.r{{display:flex;align-items:center;gap:15px;border-radius:16px;padding:0 18px;min-width:0}}.r div{{flex:1;min-width:0}}.r b{{display:block;font:800 35px/1.05 BC;white-space:nowrap}}.r small{{font-size:16px;color:#c3cedd;font-weight:600;white-space:nowrap}}.r>span{{font-size:22px;font-weight:800;white-space:nowrap}}</style><div class=hd><img src="{U}wlogo.png">WHITECOW GAMING · WCG eFootball Club</div>'''
def shot(html,out,sc=1.5):
    with S() as s:
        b=s.chromium.launch(args=["--host-resolver-rules=MAP * 127.0.0.1:9, EXCLUDE localhost"]);g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=sc);g.goto(U+'robots.txt');g.set_content(html);g.wait_for_timeout(1700)
        bad=g.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)");assert not bad,bad
        g.evaluate("document.querySelectorAll('.r div>b').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.clientWidth&&s>18)e.style.setProperty('font-size',--s+'px','important')})")
        i=Image.open(io.BytesIO(g.screenshot())).convert('RGB');i.save(out,**({'quality':91,'optimize':True} if out.endswith('jpg') else {}));b.close();print('made',out)
GD='linear-gradient(180deg,#fff3c4,#f3c767 38%,#c98a22 72%,#ffe7a3)'
if sys.argv[1]=='wins':
    K=int(sys.argv[2]);W=[r for r in json.load(open('/tmp/lg/club.json')) if K<=r[1]<K+50];no=[r[0] for r in W if r[0] not in C];assert not no and len(W)<8,('no cut-out or more than 7 players: use wins_club.py',no,len(W))
    n=len(W);odd=n%2;rows=(n+1)//2;gh={1:200,2:150,3:118,4:84}.get(rows,84);rh=min(150,(330-12*(rows-1))/rows) if n>1 else 130;big=n<3;rh=min(rh,82);top=1262-rows*rh-(rows-1)*12;top,rh=(1068,160) if big else (top,rh)
    # Romel, 2 Jan 2027: details small and low, players big: 3+ players = compact boxes, 3 or 4 in a line
    cp=n>2;per={3:[3],4:[4],5:[2,3],6:[3,3],7:[3,4]}.get(n,[n]);rows=len(per) if cp else rows
    if cp:rh=60;top=1284-rows*rh-(rows-1)*10
    span=[12//c for c in per for _ in range(c)];TS,TT=(62,70) if cp else (78,92);base=top-(52 if cp else 90);gr=1.2 if n>4 else 1.3 if n==4 else 1.25 if cp else 1;YY={5:478,6:500,7:500}.get(n,455 if cp else 430)
    day=f'{TD.day} {TD:%B %Y}'
    chips=lambda r:'<p>'+''.join(f'<q>{a} <b>{v}</b></q>' for a,v in r[4].items() if v)+'</p>'
    L=''.join(f'<div class=r style="{f"grid-column:span {span[i]};" if cp else "grid-column:1/-1;" if odd and i==0 else ""}"><em>{r[1]}</em><div><b>{nm(r[0])}</b><small>{'' if cp else 'wins '}in {r[2]} matches</small>{chips(r) if big else ""}</div></div>' for i,r in enumerate(W))
    html=F+f'''<style>body{{background:{FIRE}}}.n{{position:absolute;left:0;right:0;top:66px;text-align:center;font:800 430px/.9 BC;letter-spacing:-6px;background:{GD};-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 5px 0 #2a0d02) drop-shadow(0 0 26px #000a)}}.st{{height:{top-78}px}}.fd{{top:{top-190}px;height:114px;background:linear-gradient(transparent,#070B12 92%)}}.t{{position:absolute;left:0;right:0;top:{top-TT}px;text-align:center;z-index:12;font:800 {TS}px/1 BC;text-shadow:0 4px 20px #000}}.t span{{color:#FFC24A}}.fd{{display:none!important}}.st{{-webkit-mask:linear-gradient(#000 84%,transparent 99%)}}.g{{top:{top}px;gap:{'10px' if cp else '12px 16px'};grid-auto-rows:{rh:.0f}px;{'grid-template-columns:repeat(12,1fr)!important' if cp else ''}}}.r{{background:#0a101ce6;border:2px solid #7a4a14}}.r em{{font:800 {62 if rows>1 else 84}px/1 BC;color:#F2BC55;min-width:106px}}.r p{{display:flex;flex-wrap:wrap;gap:4px;margin-top:7px}}.r q{{quotes:none;font-size:13.5px;font-weight:600;color:#F2BC55;background:#0a0f18;border:1px solid #4a3a1a;border-radius:6px;padding:1px 6px}}.r q:before,.r q:after{{content:none}}.r q b{{display:inline;font:700 13.5px IN}}{'.r{padding:0 12px!important;gap:10px!important;min-width:0}.r em{font-size:46px!important;min-width:0!important}.r div{min-width:0}.r div>b{font-size:27px!important;line-height:1.1!important;white-space:nowrap;overflow:hidden}.r small{font-size:14px!important;line-height:1.2!important}.ft{font-size:15px;bottom:16px}' if cp else ''}</style><div class=n>{K}</div><div class=st>{squad([r[0] for r in W],YY,base,gr)}</div><div class=fd></div><div class=t><span>{K}</span> WINS CLUB</div><div class=g>{L}</div><div class=ft><p>Official wins in COBEG, eFCOB, EFOB, GKEC, ECOB and eKickHub together.{' ' if 0 else '<br>'}{K} to {K+49} wins. A draw is not a win. Up to {day}.</p><b>wcgefootball.com</b></div>'''
    shot(html,f'/tmp/lg/c{K}.png',2)
else:
    c=sys.argv[2];out=sys.argv[3]
    J={'COBEG':("x.a&&[+String(x.a[8]).replace(/\\D/g,''),+x.a[6],+x.a[4],+x.a[3]]",'goals','All-time player ranking on COBEG.'),'eFCOB':("x.ef&&[1e6-x.ef[6],+x.ef[6],+x.ef[2],+x.ef[0]]",'points','2025/26 season on eFCOB.'),'GKEC':("x.gk&&[+x.gk.rk,+x.gk.pts,+x.gk.w,+x.gk.p]",'points','World ranking 2026 on GKEC.'),'EFOB':("x.eb&&[+x.eb.rk,+x.eb.pts,+x.eb.w,+x.eb.p]",'points','Player ranking on EFOB, all matches.'),'PESBD':("x.pb&&[+x.pb.rk,+x.pb.pts,+x.pb.w,+x.pb.p]",'points','Player ranking on PESBD, all matches.'),'ECOB':("x.ec&&[1e6-x.ec.w*1e3+x.ec.p,+x.ec.motm,+x.ec.w,+x.ec.p]",'MOTM','Most wins for WCG on ECOB, all time.'),'eKickHub':("x.ek&&[+x.ek.rk,+x.ek.pts,+x.ek.w,+x.ek.p]",'points','All-time player ranking on eKickHub.')}[c]
    with S() as s:
        b=s.chromium.launch(args=["--host-resolver-rules=MAP * 127.0.0.1:9, EXCLUDE localhost"]);g=b.new_page();g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(2500)
        R=g.evaluate("[...new Set(wcgSquadNames())].map(n=>{const x=wcgPlayerBuild(n),v="+J[0]+";return v&&v[3]>0&&v[0]>0?[n,...v]:null}).filter(Boolean)");b.close()
    R.sort(key=lambda r:r[1]);print('NO CUT-OUT in the top 7:',[r[0] for r in R[:7] if r[0] not in C]);rank=c not in('eFCOB','ECOB')
    sf=f'tools/community/snap/{c}.json';Sn=json.load(open(sf)) if os.path.exists(sf) else [];old=[s for s in Sn if (TD.date()-datetime.date.fromisoformat(s['date'])).days>=5];P=old[-1]['v'] if old and rank else {}
    mv={r[0]:P[r[0]]-r[1] for r in R if r[0] in P};best=max(mv.items(),key=lambda a:a[1],default=None)
    ar=lambda n:'' if not mv.get(n) else f'<span class={"up" if mv[n]>0 else "dn"}>{"▲" if mv[n]>0 else "▼"} {abs(mv[n])}</span>'
    pos={r[0]:i+1 for i,r in enumerate(R)};E=[r for r in R if r[0] in C][:7]
    tag=lambda r:f'#{r[1]:,}' if rank else f'{pos[r[0]]}.'
    L=''.join(f'<div class=r><em style="font-size:{56 if len(tag(r))<5 else 46}px">{tag(r)}</em><div><b>{nm(r[0])}</b><small>{r[2]:,} {J[1]} · {r[3]} wins in {r[4]}</small></div>{ar(r[0])}</div>' for r in E)
    CL=f'<div class=cl>CLIMBER OF THE WEEK <b>{nm(best[0])}</b> <span class=up>▲ {best[1]:,} places</span></div>' if best and best[1]>0 else f'<div class=cl>BEST IN THE CLUB <b>{nm(E[0][0])}</b></div>'
    nt=f'{J[2]} {TD.day} {TD:%B %Y}.'+(f' Arrows: change since {datetime.date.fromisoformat(old[-1]["date"]).day} {datetime.date.fromisoformat(old[-1]["date"]):%B}.' if mv else '')
    html=F+f'''<style>body{{background:{FIRE}}}.h{{position:absolute;left:0;right:0;top:78px;text-align:center;font:800 128px/.95 BC}}.h span{{color:#00D4FF}}.st{{height:852px}}.fd{{top:752px;height:102px;background:linear-gradient(transparent,#070B12 92%)}}.cl{{position:absolute;left:50%;transform:translateX(-50%);top:826px;z-index:12;background:#101724;border:2px solid #E5A93B;border-radius:40px;padding:10px 24px;font-size:19px;font-weight:700;white-space:nowrap;color:#E5A93B}}.cl b{{font:800 29px BC;color:#fff;margin:0 8px}}.g{{top:898px;gap:10px 14px}}.r{{background:#101724;border:2px solid #24506a;height:84px}}.r:first-child{{grid-column:1/-1;border-color:#00D4FF;background:linear-gradient(90deg,#0d4457,#101724);height:88px}}.r em{{font:800 56px BC;color:#00D4FF;min-width:122px}}</style><div class=h>WCG ON <span>{c}</span></div><div class=st>{squad([r[0] for r in E],306,846)}</div><div class=fd></div>{CL}<div class=g>{L}</div><div class=ft><p>{nt}</p><b>wcgefootball.com</b></div>'''
    shot(html,out);json.dump([[r[0],r[1],r[2],r[3],r[4],mv.get(r[0])] for r in E],open('/tmp/group_last.json','w'),ensure_ascii=False)
