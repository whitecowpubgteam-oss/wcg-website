"""WCG "One club. N stars" poster (design A, Romel's choice 25 Dec 2026): one WCG player from each community, with score, opponent and opponent's club.
Usage (repo root, local server on port 8765):
  python3 tools/allstars/make.py tools/allstars/spec-2026-12-25.json [--publish]
Spec: {"out":"allstars/2026-12-25.jpg","week":"18 – 23 December 2026","date":"25 December 2026",
       "players":[[community, WCG player (site name), "9–1", opponent, opponent's club, "23 Dec"], ...]}   4 to 8 players, best win first.
How to choose the players and where to read the results: README.md."""
import re,html,json,sys,os,unicodedata
from playwright.sync_api import sync_playwright
D0=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(os.path.join(D0,'..','..'))+'/';U='http://localhost:8765/'
S=json.load(open(sys.argv[1],encoding='utf-8'));week=S['week'];out=S['out']
IDX=open(R+'index.html',encoding='utf-8').read()
FACE=eval(re.search(r"FACE=(\{.*?\})\nKEY",open(R+'tools/bigwins/make.py').read(),re.S).group(1));KEY={'nazmulnayem':'nazmul'}
PH=json.loads(re.search(r'^const PH=(\{.*?\});',IDX,re.M).group(1))
def cutof(nm):
    k=re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',nm).encode('ascii','ignore').decode().lower());k=KEY.get(k,k)
    return next((f for f in FACE if os.path.basename(f).rsplit('.',1)[0]==k),None)
P=[(*p[:6],cutof(p[1])) for p in S['players']]
assert 4<=len(P)<=8 and len({p[1] for p in P})==len(P) and len({p[0] for p in P})==len(P),'4-8 players, every player and community once'
for p in P:
    if not p[6]:print('NO CUT-OUT:',p[1],'(round photo used)' if p[1] in PH else '(initials used)')
def figure(nm,cut,ch,head):
    if cut:
        x,t,ce=FACE[cut];s=head/(ce-t)
        return f'<img src="{U}tools/{cut}" style="position:absolute;width:{300*s:.0f}px;left:{132-x*s:.0f}px;top:{20-t*s:.0f}px;filter:drop-shadow(0 0 14px rgba(0,0,0,.45))">'
    d=ch*.5
    if PH.get(nm):return f'<img src="{U}{PH[nm]}" style="position:absolute;left:28px;top:20px;width:{d:.0f}px;height:{d:.0f}px;border-radius:50%;object-fit:cover;border:5px solid #fff">'
    return f'<div class=s style="position:absolute;left:28px;top:20px;width:{d:.0f}px;height:{d:.0f}px;border-radius:50%;border:5px solid #fff;display:grid;place-items:center;font-size:{d*.45:.0f}px">{html.escape("".join(q[0] for q in nm.split()[:2]).upper())}</div>'
e=html.escape;n=len(P);rows=(n+1)//2;gap=18;H0=212;ch=(1286-H0-gap*(rows-1))//rows;c=''
for i,(co,nm,sc,op,cl,dt,cut) in enumerate(P):
    r,k=divmod(i,2);red=(r+k)%2==0;head=ch*.50;pic=figure(nm,cut,ch,head)
    c+=f'''<div style="position:absolute;left:{36+k*513}px;top:{H0+r*(ch+gap)}px;width:495px;height:{ch}px;border-radius:24px;overflow:hidden;color:#fff;background:{'radial-gradient(circle at 24% 35%,#ff4a40,#D71920 45%,#8f0d13)' if red else 'radial-gradient(circle at 24% 35%,#4a4b52,#1b1b1f 50%,#0d0d0f)'}">
{pic}
<div style="position:absolute;left:0;right:0;bottom:0;height:54%;background:linear-gradient(transparent,rgba(8,2,3,.9) 66%)"></div>
<div style="position:absolute;right:20px;top:18px;background:#fff;color:{'#D71920' if red else '#141416'};border-radius:99px;font:800 22px I;padding:6px 18px">{co}</div>
<div class=s style="position:absolute;right:24px;top:58px;font-size:{ch*.47:.0f}px;line-height:1">{sc}</div>
<div style="position:absolute;left:24px;right:20px;bottom:16px"><b class=fit data-w=450 style="display:inline-block;font-size:47px">{e(nm)}</b><p class=fit data-w=450 style="width:450px;font:600 21px/1.35 I;margin-top:5px">beat {e(op)}</p><p class=fit data-w=450 style="width:450px;font:600 18px/1.35 I;color:#ffcfca">{e(cl)} · {dt}</p></div></div>'''
W={4:'four',5:'five',6:'six',7:'seven',8:'eight'}[n]
D=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:B;src:url({U}tools/potw/barlowcondensed-800-normal.ttf.woff2)}}@font-face{{font-family:I;src:url({U}tools/potw/inter-wght-normal.ttf.woff2);font-weight:100 900}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I;background:#f3f0e9;color:#17171a}}b,h1,.s{{font-family:B;font-weight:800}}b,h1{{text-transform:uppercase;line-height:.95}}.fit{{white-space:nowrap}}</style>
<h1 style="position:absolute;left:38px;top:30px;font-size:108px;line-height:.86">One club. <span style="color:#D71920">{W} stars.</span></h1><img src="{U}tools/potw/wlogo.png" style="position:absolute;right:36px;top:30px;height:128px">
<p style="position:absolute;left:42px;top:150px;font:700 26px I">Our star from each community · {week}</p>{c}
<div style="position:absolute;left:42px;right:42px;bottom:18px;display:flex;justify-content:space-between;font:700 22px I"><span>WCG eFootball Club</span><span>wcgefootball.com</span></div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);g.goto(U+'robots.txt');g.set_content(D,wait_until='load');g.wait_for_timeout(600)
    g.evaluate("document.querySelectorAll('.fit').forEach(x=>{let s=parseFloat(getComputedStyle(x).fontSize);while(s>10&&x.scrollWidth>+x.dataset.w){s-=.5;x.style.fontSize=s+'px'}})")
    os.makedirs(os.path.dirname(R+out),exist_ok=True);g.screenshot(path=R+out,type='jpeg',quality=90);b.close()
print('saved',out)
if '--publish' in sys.argv:
    s=IDX;m=re.search(r'^const N=(\[.*?\]);$',s,re.M);N=[x for x in json.loads(m.group(1)) if x[0]!=out]
    old=[x for x in N if x[3]=='All communities']
    if len(old)>=4:N.remove(old[-1])
    t=P[0];alt=f"One club, {W} stars, {week}: "+', '.join(f"{q[1]} {q[2]} ({q[0]})" for q in P)
    N.insert(0,[out,alt,week,'All communities',f'One club, {W} stars: {week}',f"Our star from each community. {t[1]} won {t[2]} against {t[3]} ({t[4]}) on {t[0]}. Also on the poster: "+', '.join(f"{q[1]} ({q[0]}, {q[2]} v {q[3]})" for q in P[1:])+'.'])
    s=s[:m.start(1)]+json.dumps(N,ensure_ascii=False)+s[m.end(1):]
    sl=(f'<!--ALLSTARS-SLIDE--><a class="fsl" href="#news" data-more="See all news" data-poster="{out}"><img loading="lazy" decoding="async" src="{out}" alt="{e(alt)}" style="object-position:50% 40%">'
        f'<div class="fcap"><span class="kick">All communities</span><h1>One club. {W.capitalize()} stars.</h1><span class="dt">{week} · tap to see the full poster</span></div></a><!--/ALLSTARS-SLIDE-->')
    s,k=re.subn(r'<!--ALLSTARS-SLIDE-->.*?<!--/ALLSTARS-SLIDE-->',lambda _:sl,s,count=1,flags=re.S)
    if not k:
        assert '<!--COMM-SLIDE-->' in s;s=s.replace('<!--COMM-SLIDE-->',sl+'\n<!--COMM-SLIDE-->',1)
    c=s[s.find('id="fCar"'):];c=c[:c.find('</section>')];print('home slider slides:',c.count('class="fsl'),'(tell Romel when it reaches 8)')
    open(R+'index.html','w',encoding='utf-8').write(s);print('published in News and the home slider')
