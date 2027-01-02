"""Group-photo posters (Romel, 2 Jan 2027: "I like group poster"). Site served on :8765, run from the repo root.
  python3 tools/group/group.py wins 200              needs /tmp/lg/club.json (wins_club_data.py) -> /tmp/lg/c200.png (wins_club_publish.py takes it from there)
  python3 tools/group/group.py community PESBD out.jpg      live numbers from the page; arrows/climber from tools/community/snap when a snapshot is 5+ days old
Always look at the picture: every face visible. Romel, 2 Jan 01:25: highlight the players, no coloured haze on them, nobody hidden: keep the neutral dark background."""
import json,re,sys,io,os,base64,datetime
from PIL import Image
from playwright.sync_api import sync_playwright as S
U='http://localhost:8765/';t=open('index.html',encoding='utf-8').read();TZ=datetime.timezone(datetime.timedelta(hours=6));TD=datetime.datetime.now(TZ)
H=json.loads(re.search(r'const HDS=(\{.*?\})',t).group(1));C=json.loads(re.search(r'const CUT=(\{.*?\})',t).group(1))
SO='data:image/webp;base64,'+base64.b64encode(open('tools/milestone/cut/sohel.webp','rb').read()).decode();H['sohel']=[.512,.60,0];C['Md Zihadul Islam Sohel']='sohel'
SH={'Mahbubur Rahmn':'Mahbubur Rahman','Md Zihadul Islam Sohel':'Zihadul Islam Sohel','Md Nipu Sheikh':'Nipu Sheikh','Md Wahidur Zzaman':'Wahidur Zzaman','Md Yousuf Howlader':'Yousuf Howlader','Abdullah AL Rafi':'Abdullah Al Rafi','ওয়াসিফ সাবাব':'Wasif Sabab','আসিফ আহমেদ':'Asif Ahmed','Redoan Al Aziz Rafy':'Redoan Al Aziz','MD Omor':'Md Omor'}
nm=lambda n:SH.get(n,n)
def fig(n,w,x,y,f=''):
    k=C[n];q=H[k]
    if k=='sohel':w*=1.3
    h=w/q[1];e_='#000,#000' if k!='mahbuburrahman' else 'transparent,#000 9%,#000 91%,transparent'
    if k=='sohel':e_='transparent,#000 14%,#000 94%,transparent'
    m=f'-webkit-mask:linear-gradient(90deg,{e_}),linear-gradient(#000 84%,transparent 100%);-webkit-mask-composite:source-in;mask-composite:intersect;'
    return f'<img src="{SO if k=="sohel" else U+"cut/"+k+".webp"}" style="position:absolute;height:{h:.0f}px;left:{x-q[0]*h:.0f}px;top:{y-q[2]*h:.0f}px;{m}{f}">'
# x, head width, y from the base line, layer; first = the best player
SEL='Md Zihadul Islam Sohel'
LT='filter:brightness(1.06) contrast(1.03);'
def front(P,acc,Y=262): # P = [(name, big number, unit, small line)], best first: 3 large players with a plate, the rest in cards
    f=P[:3];pos={1:[(540,290,0)],2:[(290,226,20),(790,226,20)],3:[(540,172,0),(196,146,66),(884,146,66)]}[len(f)];h=''
    PT=706 if len(P)>3 else 1072
    for k in range(len(f))[::-1]:
        n,v,un,sm=f[k];x,w,y=pos[k];one=k==0;y+=(72 if n==SEL and len(P)>3 else 0);W=(372 if one else 326) if len(f)==3 else 500 if len(f)==2 else 620;py=PT-(24 if one and len(f)==3 else 0)
        h+=fig(n,w,x,Y+y,f'z-index:{5 if one else 3};'+LT)+f'<div class="pl {"one" if one else ""}" style="left:{x-W/2}px;width:{W}px;top:{py}px"><b class=fit>{nm(n)}</b><em>{v}<small> {un}</small></em><p>{sm}</p></div>'
    h=f'<div style="position:absolute;left:0;top:0;width:1080px;height:{PT+(172 if len(P)>3 else 200)}px;overflow:hidden;z-index:2">{h}<div style="position:absolute;left:0;right:0;top:{PT-60}px;height:240px;z-index:6;background:linear-gradient(transparent,#090c12 62%)"></div></div>'
    R=P[3:];m=len(R)
    if m:
        g=14;W=(1012-g*(m-1))/m;big=m<4
        for k,(n,v,un,sm) in enumerate(R):
            h+=f'<div class=c style="left:{34+k*(W+g):.0f}px;width:{W:.0f}px">{fig(n,(150 if n==SEL else 104) if big else 88,W/2,(-4 if n==SEL else 14),LT)}<div class=sh></div><div class=ct><b class=fit>{nm(n)}</b><em>{v}<small> {un}</small></em><p>{sm}</p></div></div>'
    return h
CSS=lambda acc,acc2:f'''.pl{{position:absolute;z-index:8;text-align:center;background:#111722;border:2px solid {acc2};border-radius:18px;padding:13px 10px 13px}}.pl.one{{border:3px solid {acc};z-index:9;padding:18px 10px 16px}}.pl>b{{display:block;font:800 38px/1.05 BC;white-space:nowrap}}.pl.one>b{{font-size:48px}}.pl em{{display:block;font:800 58px/1 BC;color:{acc}}}.pl.one em{{font-size:74px}}em small{{font:700 19px IN;color:#fff}}.pl p,.ct p{{font-size:16px;font-weight:600;color:#c3cedd;white-space:nowrap}}
.c{{position:absolute;top:902px;height:366px;border-radius:20px;overflow:hidden;border:2px solid {acc2};background:linear-gradient(#36404f,#151b26 62%)}}.sh{{position:absolute;inset:0;background:linear-gradient(transparent 52%,#0c1119f2 74%)}}.ct{{position:absolute;left:8px;right:8px;bottom:14px;text-align:center}}.ct b{{display:block;font:800 34px/1.05 BC;white-space:nowrap}}.ct em{{display:block;font:800 52px/1 BC;color:{acc}}}'''
F=f'''<meta charset=utf-8><style>@font-face{{font-family:BC;font-weight:800;src:url({U}tools/potw/barlowcondensed-800-normal.ttf.woff2)}}@font-face{{font-family:IN;font-weight:100 900;src:url({U}tools/potw/inter-wght-normal.ttf.woff2)}}*{{box-sizing:border-box;margin:0}}u,i,em{{text-decoration:none;font-style:normal}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:IN;color:#fff;background:radial-gradient(760px 620px at 50% 40%,#3a424f,#1a202b 46%,transparent 78%),#090c12}}.h{{position:absolute;left:0;right:0;top:74px;text-align:center;font:800 116px/.95 BC;white-space:nowrap}}.fd{{height:70px;background:linear-gradient(transparent,#0a0d13)}}.hd{{position:absolute;left:0;right:0;top:24px;display:flex;justify-content:center;align-items:center;gap:10px;font-size:22px;font-weight:700;z-index:20}}.hd img{{height:50px}}.ft{{position:absolute;left:38px;right:38px;bottom:22px;display:flex;justify-content:space-between;align-items:flex-end;white-space:nowrap;font-size:16px;line-height:1.35;color:#b9c5d6;z-index:20}}.ft b{{color:#fff;font-size:21px}}.up{{color:#2fd06b}}.dn{{color:#ff7a84}}.st{{position:absolute;inset:0 0 auto;overflow:hidden}}.fd{{position:absolute;left:0;right:0;z-index:10}}.g{{position:absolute;left:38px;right:38px;display:grid;grid-template-columns:1fr 1fr;z-index:12}}.r{{display:flex;align-items:center;gap:15px;border-radius:16px;padding:0 18px;min-width:0}}.r div{{flex:1;min-width:0}}.r b{{display:block;font:800 31px/1.05 BC;white-space:nowrap}}.r small{{font-size:16px;color:#c3cedd;font-weight:600;white-space:nowrap}}.r>span{{font-size:22px;font-weight:800;white-space:nowrap}}</style><div class=hd><img src="{U}wlogo.png">WHITECOW GAMING · WCG eFootball Club</div>'''
def shot(html,out,sc=1.5):
    with S() as s:
        b=s.chromium.launch(args=["--host-resolver-rules=MAP * 127.0.0.1:9, EXCLUDE localhost"]);g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=sc);g.goto(U+'robots.txt');g.set_content(html);g.wait_for_timeout(1700)
        bad=g.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)");assert not bad,bad
        g.evaluate("document.querySelectorAll('.fit').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.clientWidth&&s>18)e.style.fontSize=--s+'px'})")
        i=Image.open(io.BytesIO(g.screenshot())).convert('RGB');i.save(out,**({'quality':91,'optimize':True} if out.endswith('jpg') else {}));b.close();print('made',out)
GD='linear-gradient(180deg,#fff3c4,#f3c767 38%,#c98a22 72%,#ffe7a3)'
if sys.argv[1]=='wins':
    K=int(sys.argv[2]);W=[r for r in json.load(open('/tmp/lg/club.json')) if K<=r[1]<K+50];no=[r[0] for r in W if r[0] not in C];assert not no and len(W)<8,('no cut-out or more than 7 players: use wins_club.py',no,len(W))
    n=len(W);odd=n%2;rows=(n+1)//2;big=n<3;rh=110 if big else 68;gp=9;top=1274-rows*rh-(rows-1)*gp
    day=f'{TD.day} {TD:%B %Y}'
    chips=lambda r:'<p>'+''.join(f'<q>{a} <b>{v}</b></q>' for a,v in r[4].items() if v)+'</p>'
    L=''.join(f'<div class=r style="{"grid-column:1/-1;" if odd and i==0 else ""}"><em>{r[1]}</em><div><b>{nm(r[0])}</b><small>wins in {r[2]} matches</small>{chips(r) if big else ""}</div></div>' for i,r in enumerate(W))
    Q=[(r[0],r[1],'wins',f'in {r[2]} matches') for r in W]
    html=F+f'''<style>{CSS('#F2BC55','#8a6a2c')}.h span{{background:{GD};-webkit-background-clip:text;color:transparent;font-size:168px;vertical-align:-14px;margin-right:10px}}.h{{top:62px}}</style><div class=h><span>{K}</span> WINS CLUB</div>{front(Q,'')}<div class=ft><p>{K} to {K+49} official wins in COBEG, eFCOB, EFOB, GKEC, ECOB and eKickHub. {day}.</p><b>wcgefootball.com</b></div>'''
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
    L=''.join(f'<div class=r><em style="font-size:{46 if len(tag(r))<6 else 36}px">{tag(r)}</em><div><b>{nm(r[0])}</b><small>{r[2]:,} {J[1]} · {r[3]} wins in {r[4]}</small></div>{ar(r[0])}</div>' for r in E)
    CL=f'<div class=cl>CLIMBER OF THE WEEK <b>{nm(best[0])}</b> <span class=up>▲ {best[1]:,} places</span></div>' if best and best[1]>0 else ''
    rows=(len(E)+1)//2;rh=68;gp=9;top=1274-rows*rh-(rows-1)*gp
    nt=f'{J[2]} {TD.day} {TD:%B %Y}.'+(f' Arrows: change since {datetime.date.fromisoformat(old[-1]["date"]).day} {datetime.date.fromisoformat(old[-1]["date"]):%B}.' if mv else '')
    Q=[(r[0],tag(r),'',f'{r[2]:,} {J[1]} · {r[3]} wins in {r[4]}'+('<br>'+ar(r[0]) if ar(r[0]) else '')) for r in E]
    html=F+f'''<style>{CSS('#00D4FF','#2c6f88')}.h span{{color:#00D4FF}}.ct p{{font-size:14.5px}}.cl{{position:absolute;left:0;right:0;text-align:center;top:190px;z-index:12;font-size:19px;font-weight:700;color:#E5A93B}}.cl b{{font:800 28px BC;color:#fff;margin:0 8px}}</style><div class=h>WCG ON <span>{c}</span></div>{CL}{front(Q,'')}<div class=ft><p>{nt}</p><b>wcgefootball.com</b></div>'''
    shot(html,out);json.dump([[r[0],r[1],r[2],r[3],r[4],mv.get(r[0])] for r in E],open('/tmp/group_last.json','w'),ensure_ascii=False)
