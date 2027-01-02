"""Daily community poster: "WCG on <community>" (Romel, 25 Dec 2026).
  python3 tools/community/make.py COBEG|eFCOB|GKEC|EFOB|ECOB|eKickHub [--publish] [--date YYYY-MM-DD]
Repo served on :8765. Refresh that community's player numbers in index.html FIRST. Reads them from the live page code,
compares with tools/community/snap/<community>.json (arrows + Climber of the week) and with --publish updates News, the home
slider, the snapshot and tools/community/last.json (for the teaser)."""
from playwright.sync_api import sync_playwright
import re,os,sys,json,unicodedata,html,datetime,glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
c=sys.argv[1];PUB='--publish' in sys.argv;day=sys.argv[sys.argv.index('--date')+1] if '--date' in sys.argv else (datetime.datetime.utcnow()+datetime.timedelta(hours=6)).strftime('%Y-%m-%d')
nice=datetime.date.fromisoformat(day).strftime('%-d %B %Y');out=f'community/{c.lower()}-{day}.jpg';R='http://localhost:8765/tools/'
FACE=eval(re.search(r"FACE=(\{.*?\})\nKEY",open('tools/bigwins/make.py').read(),re.S).group(1))
KEY={'nazmulnayem':'nazmul','mahbuburrahman':'mahbuburrahmn'};key=lambda n:(lambda k:KEY.get(k,k))(re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower()))
CUT={os.path.basename(f).rsplit('.',1)[0]:f for f in FACE};NAME={'Mahbubur Rahmn':'Mahbubur Rahman'}
ORD=['1st','2nd','3rd','4th','5th','6th','7th'];f0=lambda x:f'{x:,}'
# row = [name, value, played, wins, extra, win%]. up=False: a smaller value is better (a rank), True: a bigger one is better
CF={'COBEG':('red','All-time player ranking',False,'#',lambda x:f'{f0(x[3])} wins',lambda x:f'{f0(x[4])} goals in {x[2]} matches',lambda x:f'{f0(x[4])} goals in {x[2]}'),
'eFCOB':('white','Top WCG players<br>Season points, 2025/26',True,'points',lambda x:f'{x[1]} points',lambda x:f'{x[3]} wins in {x[2]} matches',lambda x:f'{x[3]} wins in {x[2]}'),
'GKEC':('dark','World ranking 2026',False,'#',lambda x:f'{x[4]} points',lambda x:f'{x[3]} wins in {x[2]} matches',lambda x:f'{x[3]} wins in {x[2]}'),
'EFOB':('red','Player ranking',False,'#',lambda x:f'{x[4]} points',lambda x:f'{x[3]} wins in {x[2]} matches',lambda x:f'{x[3]} wins in {x[2]}'),
'ECOB':('white','Top WCG players<br>Most wins, all time',True,'wins',lambda x:f'{x[1]} wins',lambda x:f'{x[2]} matches, {x[5]}% won',lambda x:f'{x[2]} matches, {x[5]}%'),
'eKickHub':('dark','All-time player ranking',False,'#',lambda x:f'{x[4]} points',lambda x:f'{x[3]} wins in {x[2]} matches',lambda x:f'{x[3]} wins in {x[2]}')}
JS={'COBEG':"d.a&&[+String(d.a[8]).replace(/[^0-9]/g,'')||0,d.a[3],d.a[4],d.a[6],d.a[7]]",'eFCOB':"d.ef&&[+d.ef[6],d.ef[0],d.ef[2],d.ef[1],d.ef[5]]",'GKEC':"d.gk&&[d.gk.rk,d.gk.p,d.gk.w,d.gk.pts,d.gk.win]",'EFOB':"d.eb&&[d.eb.rk,d.eb.p,d.eb.w,d.eb.pts,d.eb.win]",'ECOB':"d.ec&&[d.ec.w,d.ec.p,d.ec.w,d.ec.motm,d.ec.win]",'eKickHub':"d.ek&&[d.ek.rk,d.ek.p,d.ek.w,d.ek.pts,d.ek.win]"}
TH={'neon':dict(bg='background:#070B12',glow='linear-gradient(#00D4FF12 1px,transparent 1px) 0 0/54px 54px,linear-gradient(90deg,#00D4FF12 1px,transparent 1px) 0 0/54px 54px,radial-gradient(620px 600px at 50% 40%,rgba(0,150,190,.62),transparent 72%),radial-gradient(520px 420px at 0 0,rgba(214,28,42,.42),transparent 75%),radial-gradient(520px 420px at 100% 62%,rgba(214,28,42,.34),transparent 75%)',ink='#fff',one='linear-gradient(#123a4c,#0a1420 70%)',top='#00D4FF',num='#00D4FF',two='linear-gradient(#18233a,#0b111c)',t2='#D61C2A',strip='#101724',sink='#fff',shead='linear-gradient(120deg,#14263c,#135069)',snum='#00D4FF',sd='rgba(0,0,0,.6)'),
'dark':dict(bg='background:#0f0f12',glow='radial-gradient(640px 620px at 50% 40%,rgba(215,25,32,.75),transparent 72%)',ink='#fff',one='linear-gradient(#e5222a,#a90f16)',top='#ff6a5e',num='#ffd34d',two='linear-gradient(#34353c,#1b1c21)',t2='#5a5c66',strip='#fff',sink='#141416',shead='#dcd8cf',snum='#D71920',sd='rgba(0,0,0,.55)'),
'red':dict(bg='background:#b0141b',glow='radial-gradient(760px 700px at 50% 38%,#ff5a4f,#D71920 48%,#8f0d13)',ink='#fff',one='linear-gradient(#26272c,#0f0f12)',top='#4b4d56',num='#ffd34d',two='linear-gradient(#f7f4ee,#d9d4c9)',t2='#fff',strip='#141416',sink='#fff',shead='#34353c',snum='#ffd34d',sd='rgba(60,0,4,.5)'),
'white':dict(bg='background:#f3f0e9',glow='radial-gradient(620px 600px at 50% 40%,rgba(215,25,32,.34),transparent 72%)',ink='#141416',one='linear-gradient(#e5222a,#a90f16)',top='#ff6a5e',num='#ffd34d',two='linear-gradient(#34353c,#1b1c21)',t2='#5a5c66',strip='#fff',sink='#141416',shead='#e3ded4',snum='#D71920',sd='rgba(60,40,30,.35)')}
def two(n):
    w=n.split();k=-2 if len(w)>2 and w[-2].lower()=='al' else -1;return n if len(n)<15 else ' '.join(w[:k])+'<br>'+' '.join(w[k:])
def cut(f,cx,top,head,ex=''):
    x,t,c=FACE[f];s=head/(c-t);return f'<img src="{R}{f}" style="position:absolute;width:{300*s:.0f}px;left:{cx-x*s:.0f}px;top:{top-t*s:.0f}px;{ex}">'
G=[(540,372,650,196,262),(186,320,742,172,408),(894,320,778,172,444)]
th,sub,up,unit,l1,l2,l2s=CF[c];th='neon' if '--old' not in sys.argv else th;t=TH[th];sf=f'tools/community/snap/{c}.json'
with sync_playwright() as p:
    b=p.chromium.launch();q=b.new_page();q.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort());q.goto('http://localhost:8765/',wait_until='domcontentloaded');q.wait_for_timeout(3000)
    A0=[x for x in q.evaluate("()=>[...new Set(wcgSquadNames().map(n=>wcgSqName(n)))].map(n=>{const d=wcgPlayerBuild(n),v="+JS[c]+";return v?[d.name,...v]:null}).filter(v=>v&&+v[1]>0&&+v[2]>0&&v[0]!=='Test Player')")]
    q.close();A0.sort(key=lambda x:(-x[1] if up else x[1],x[2]))
    S=json.load(open(sf)) if os.path.exists(sf) else [];old=[s for s in S if (datetime.date.fromisoformat(day)-datetime.date.fromisoformat(s['date'])).days>=5];prev=old[-1]['v'] if old else {}
    mv={x[0]:((x[1]-prev[x[0]]) if up else (prev[x[0]]-x[1])) for x in A0 if x[0] in prev}
    def arrow(n):
        m=mv.get(n,0);return '' if not m else (f' · +{m}' if up and m>0 else '' if up else f' · {"▲" if m>0 else "▼"}{abs(m)}')
    best=max(mv.items(),key=lambda k:k[1],default=None);climb=best if best and best[1]>0 else None
    show=lambda n:NAME.get(n,n)
    L=[x for x in A0 if key(x[0]) in CUT][:7];skip=[x[0] for x in A0[:7] if key(x[0]) not in CUT]
    if skip:print('NOT SHOWN, no cut-out photo:',skip)
    assert len(L)==7,'fewer than 7 players with a cut-out';pos={x[0]:i for i,x in enumerate(A0)}
    big=lambda i,x:(ORD[pos[x[0]]] if pos[x[0]]<7 else f'{pos[x[0]]+1}th') if up else '#'+f0(x[1])
    A=[(CUT[key(x[0])],x) for x in L];pod='';g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    for i in (2,1,0):
        f,x=A[i];cx,wd,top,hd,ht=G[i];one=i==0;z=20 if one else 10;col='#fff' if (one or th!='red') else '#141416'
        # side podiums and players run to the poster edge, shadows are never cut: no hard lines (27 Dec 2026)
        pl,pw=(cx-wd/2-14,wd+28) if one else (0,cx+wd/2+14) if i==1 else (cx-wd/2-14,1080-(cx-wd/2-14));wl,ww=(cx-wd/2-90,wd+180) if one else (-60,pw+120) if i==1 else (pl-60,pw+120);px=cx
        if not one:   # wide enough to go from the poster edge to behind the middle podium (at most 14% bigger)
            fx,ft,fc=FACE[f];sc=hd/(fc-ft);sc=min(sc*1.14,max(sc,(pw+8)/300));hd=sc*(fc-ft);lo,hi=pl+pw+4-300*sc if i==1 else 1084-300*sc,-4 if i==1 else pl-4;le=cx-fx*sc;le=(lo+hi)/2 if lo>hi else min(max(le,lo),hi);px=le+fx*sc
        pod+=f'''<div style="position:absolute;left:{wl}px;width:{ww}px;top:0;height:{top+(120 if one else 8)}px;overflow:hidden;z-index:{z}">{cut(f,px-wl,ht,hd,f"filter:drop-shadow(0 0 26px {t['sd']})"+(";-webkit-mask:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent)" if one and th=='neon' else ''))}</div>
<div style="position:absolute;left:{pl}px;width:{pw}px;top:{top-10}px;height:26px;background:{t['top'] if one else t['t2']};clip-path:{'polygon(5% 0,95% 0,100% 100%,0 100%)' if one else 'none'};z-index:{z+1}"></div>
<div style="position:absolute;left:{pl}px;width:{pw}px;top:{top+16}px;height:{1010-top-16}px;background:{t['one'] if one else t['two']};color:{col};text-align:center;z-index:{z+1};padding-top:{10 if one else 6}px"><div class=s style="font-size:{124 if one else 86}px;line-height:.95;text-transform:none;{'color:'+t['num'] if one else ('color:#D71920' if th=='red' else 'color:#E5A93B' if th=='neon' else '')}">{big(i,x)}</div><b class=fit data-w={wd+4} style="display:block;font-size:{52 if one else 40}px;line-height:.98">{two(show(x[0])) if one or i==1 else show(x[0])}</b><p style="font:700 {25 if one else 21}px I;margin-top:{10 if one else 5}px">{l1(x)}{arrow(x[0])}</p><p style="font:600 {21 if one else 18}px I;opacity:.85;margin-top:3px">{l2(x)}</p></div>'''
    st=''
    for i,(f,x) in enumerate(A[3:]):
        st+=f'''<div style="position:absolute;left:{26+i*259}px;top:1034px;width:252px;height:236px;background:{t['strip']};color:{t['sink']};transform:skewX(-6deg);border-radius:10px;overflow:hidden;z-index:40"><div style="position:absolute;inset:0;transform:skewX(6deg)"><div style="position:absolute;left:-20px;right:-20px;top:0;height:134px;overflow:hidden;background:{t['shead']}">{cut(f,212,8,116)}</div><div class=s style="position:absolute;left:16px;top:4px;font-size:54px;line-height:1;color:{t['snum']};text-transform:none">{big(i+3,x)}</div><div style="position:absolute;left:0;right:0;top:142px;text-align:center"><b class=fit data-w=226 style="display:block;font-size:34px;line-height:1;white-space:nowrap">{show(x[0])}</b><p style="font:700 19px/1.35 I;margin-top:3px">{l1(x)}{arrow(x[0])}</p><p style="font:600 16px/1.2 I;opacity:.75">{l2s(x)}</p></div></div></div>'''
    cl=''
    if climb:
        n,m=climb;w=f'+{m} {unit}' if up else f'▲ {f0(m)} place{"s" if m>1 else ""}'
        cl=f'<div style="position:absolute;right:44px;top:292px;z-index:31;background:{"#E5A93B" if th=="neon" else "#ffd34d" if th!="white" else "#141416"};color:{"#141416" if th!="white" else "#fff"};border-radius:12px;padding:9px 14px 11px;text-align:center"><div style="font:700 17px I">Climber of the week</div><b class=fit data-w=250 style="display:block;font-size:36px;line-height:1.02;white-space:nowrap">{show(n)}</b><div style="font:700 19px I;margin-top:2px">{w}</div></div>'
    H=f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:B;src:url({R}potw/barlowcondensed-800-normal.ttf.woff2)}}@font-face{{font-family:I;src:url({R}potw/inter-wght-normal.ttf.woff2);font-weight:100 900}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I;color:{t['ink']};{t['bg']}}}b,h1,.s{{font-family:B;font-weight:800;text-transform:uppercase}}</style>
<div style="position:absolute;inset:0;background:{t['glow']}"></div><h1 style="position:absolute;left:44px;top:36px;font-size:112px;line-height:.88;z-index:30">WCG on<br><span style="text-transform:none">{c}</span></h1><img src="{R}potw/wlogo.png" style="position:absolute;right:40px;top:36px;height:132px;z-index:30"><p style="position:absolute;right:44px;top:186px;text-align:right;font:700 21px/1.45 I;z-index:30">{sub}<br><span style="opacity:.8">{nice}</span></p>{cl}
{pod}{st}<div style="position:absolute;left:48px;right:48px;bottom:26px;display:flex;justify-content:space-between;font:700 22px I;z-index:50"><span>WHITECOW GAMING · WCG eFootball Club</span><span style="color:{'#00D4FF' if th=='neon' else 'inherit'}">wcgefootball.com</span></div>"""
    g.goto('http://localhost:8765/robots.txt');g.set_content(H,wait_until='load');g.wait_for_timeout(600)
    g.evaluate("document.querySelectorAll('.fit').forEach(x=>{x.style.width=x.dataset.w+'px';x.style.marginLeft='auto';x.style.marginRight='auto';let s=parseFloat(getComputedStyle(x).fontSize);while(s>12&&x.scrollWidth>+x.dataset.w){s-=.5;x.style.fontSize=s+'px'}})")
    os.makedirs('community',exist_ok=True);g.screenshot(path=out,type='jpeg',quality=86);b.close()
print('saved',out,[(x[0],x[1],mv.get(x[0])) for x in L],'climber',climb)
if '--snap' in sys.argv or PUB:
    S=[s for s in S if s['date']!=day]+[{'date':day,'v':{x[0]:x[1] for x in A0}}];json.dump(S[-12:],open(sf,'w'),ensure_ascii=False)
if PUB:
    json.dump({'comm':c,'top':[[show(x[0]),big(0,x),l1(x)] for x in L]},open('tools/community/last.json','w'),ensure_ascii=False)
    s=open('index.html',encoding='utf-8').read();m=re.search(r'^const N=(\[.*?\]);$',s,re.M);N=[x for x in json.loads(m.group(1)) if x[3]!=c]   # newest poster of each community only
    e=html.escape;t0=L[0];n0=show(t0[0]);al=f'WCG on {c} poster, {nice}: '+', '.join(f'{show(x[0])} {big(0,x)}' for x in L)
    lead=f'{n0} is number 1 on {c}' if not up and t0[1]==1 else f'{n0} leads WCG on {c}';tx=f'{n0} is '+(f'first in the club with {l1(t0)}' if up else f'ranked {big(0,t0)} with {l1(t0)}')+f', {l2(t0)}. Also on the poster: '+', '.join(f'{show(x[0])} ({l1(x) if up else big(0,x)})' for x in L[1:])+'.'
    if climb:tx+=f' Climber of the week: {show(climb[0])}, '+(f'+{climb[1]} {unit}.' if up else f'up {f0(climb[1])} place{"s" if climb[1]>1 else ""}.')
    N.insert(0,[out,al,nice,c,lead,tx]);s=s[:m.start(1)]+json.dumps(N,ensure_ascii=False)+s[m.end(1):]
    sl=(f'<!--COMM-SLIDE--><a class="fsl" href="#news" data-more="See all news" data-poster="{out}"><img loading="lazy" decoding="async" src="{out}" alt="{e(al)}" style="object-position:50% 34%">'
        f'<div class="fcap"><span class="kick" style="text-transform:none">WCG on {c}</span><h2>{e(lead)}</h2><span class="dt">{nice} · tap to see the full poster</span></div></a><!--/COMM-SLIDE-->')
    s,n=re.subn(r'<!--(EKH|COMM)-SLIDE-->.*?<!--/(EKH|COMM)-SLIDE-->',lambda _:sl,s,count=1,flags=re.S)
    if not n:s=s.replace('<!--BIGWINS-SLIDE-->',sl+'\n<!--BIGWINS-SLIDE-->',1)
    k=s[s.find('id="fCar"'):];k=k[:k.find('</section>')];print('home slider slides:',k.count('class="fsl'),'(tell Romel when it reaches 8)')
    open('index.html','w',encoding='utf-8').write(s)
    for f in sorted(glob.glob(f'community/{c.lower()}-*.jpg'))[:-2]:os.remove(f)   # keep this one and the one before
    print('published in News and the home slider')
