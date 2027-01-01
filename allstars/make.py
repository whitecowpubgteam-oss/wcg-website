"""WCG "One club. N stars" poster (design A1 "pop-out": heads come out of the cards; Romel's choice 25 Dec 2026): one WCG player from each community, with score, opponent and opponent's club.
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
    if 0:print('NO CUT-OUT:',p[1],'(round photo used)' if p[1] in PH else '(initials used)')
def figure(nm,cut,hd):
    if cut:
        x,t,ce=FACE[cut];s=hd/(ce-t)
        return f'<img src="{U}tools/{cut}" class=a style="width:{300*s:.0f}px;left:{140-x*s:.0f}px;top:{8-t*s:.0f}px;filter:drop-shadow(0 0 9px rgba(0,0,0,.38)) drop-shadow(10px 6px 14px rgba(0,0,0,.45))">'
    if PH.get(nm):return f'<img src="{U}{PH[nm]}" class=a style="left:34px;top:14px;width:{hd:.0f}px;height:{hd:.0f}px;border-radius:50%;object-fit:cover;border:5px solid #fff">'
    return f'<div class="s a" style="left:34px;top:14px;width:{hd:.0f}px;height:{hd:.0f}px;border-radius:50%;border:5px solid #fff;background:#2a2b30;display:grid;place-items:center;font-size:{hd*.42:.0f}px">{html.escape("".join(q[0] for q in nm.split()[:2]).upper())}</div>'
e=html.escape;n=len(P);W={4:'four',5:'five',6:'six',7:'seven',8:'eight'}[n]
CSS=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:B;src:url({U}tools/potw/barlowcondensed-800-normal.ttf.woff2)}}@font-face{{font-family:I;src:url({U}tools/potw/inter-wght-normal.ttf.woff2);font-weight:100 900}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I}}b,h1,.s{{font-family:B;font-weight:800}}b,h1{{text-transform:uppercase;line-height:.95}}.fit{{white-space:nowrap}}.a{{position:absolute}}</style>'''
logo=lambda st:f'<img src="{U}tools/potw/wlogo.png" class=a style="{st}">'
foot=lambda c:f'<div class=a style="left:42px;right:42px;bottom:20px;display:flex;justify-content:space-between;font:700 22px I;color:{c};z-index:9000"><span>WCG eFootball Club</span><span>wcgefootball.com</span></div>'
CSS+='<style>.g{position:absolute;font-family:B;font-weight:800;line-height:.8;white-space:nowrap;-webkit-text-stroke:2px rgba(255,255,255,.17);color:transparent}</style>'
HT=lambda c:f'radial-gradient({c} 1.7px,transparent 2.2px) 0 0/13px 13px'
H0=226;gap=48;rows=(n+1)//2;ch=(1290-H0-gap*(rows-1))/rows
A1=CSS+f'<style>body{{background:#f3f0e9;color:#141416}}</style><div class=a style="inset:0;background:{HT("rgba(215,25,32,.16)")};-webkit-mask:linear-gradient(120deg,#000,transparent 38%,transparent 68%,#000)"></div><h1 class="a fit" data-w=880 style="left:38px;top:28px;width:880px;font-size:108px;line-height:.86">One club. <span style="color:#D71920">'+W.capitalize()+' stars.</span></h1>'+logo('right:34px;top:26px;height:126px')+'<p class=a style="left:42px;top:136px;font:700 26px I">Our star from each community · '+week+'</p>'
for i,q in enumerate(P):
    r,k=divmod(i,2);red=(r+k)%2==0;x=292 if n%2 and i==n-1 else 36+k*513;y=H0+r*(ch+gap);hd=ch*.56;pic=figure(q[1],q[6],hd)
    bg='linear-gradient(115deg,#ff4038 0,#D71920 42%,#97101a 42.3%,#6d0a12)' if red else 'linear-gradient(115deg,#4b4c54 0,#26272c 42%,#141417 42.3%,#0a0a0c)'
    A1+=f'''<div class=a style="left:{x}px;top:{y:.0f}px;width:495px;height:{ch:.0f}px;border-radius:26px;overflow:hidden;background:{bg};box-shadow:0 14px 30px rgba(40,0,6,.28)"><div class=a style="inset:0;background:{HT("rgba(255,255,255,.13)")};-webkit-mask:linear-gradient(300deg,#000,transparent 55%)"></div><div class=g style="right:-6px;bottom:{ch*.30:.0f}px;font-size:{min(210,int(860/len(q[0])))}px">{q[0]}</div></div>
<div class=a style="left:{x}px;top:{y-44:.0f}px;width:495px;height:{ch+44:.0f}px;border-radius:0 0 26px 26px;overflow:hidden;color:#fff">{pic}
<div class=a style="left:0;right:0;bottom:0;height:46%;background:linear-gradient(transparent,rgba(8,2,3,.94) 60%)"></div>
<div class=a style="right:18px;top:{62 if rows<4 else 58}px;background:#fff;color:{'#D71920' if red else '#141416'};border-radius:99px;font:800 22px I;padding:6px 18px">{q[0]}</div>
<div class=s style="position:absolute;right:20px;top:{100 if rows<4 else 98}px;font-size:{ch*.5:.0f}px;line-height:1;text-shadow:5px 5px 0 {'#5d0810' if red else '#D71920'}">{q[2]}</div>
<div class=a style="left:22px;right:18px;bottom:14px"><b class=fit data-w={455 if rows<4 else 285} style="display:block;width:{455 if rows<4 else 285}px;font-size:48px">{e(q[1])}</b><p class=fit data-w=455 style="width:455px;font:700 20px/1.35 I;margin-top:4px">beat {e(q[3])}</p><p class=fit data-w=455 style="width:455px;font:600 17px/1.35 I;color:#ffcfca">{e(q[4])} · {q[5]}</p></div></div>'''
A1+=foot('#141416')
D=A1
# Style N, Neon Esports Dark (1 Jan 2027; the only style used now): best win on top, the others in a grid; cut-outs from cut/ with the head position from HDS
norm=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
HD0=json.loads(re.sub(r'(?<=[{,])([A-Za-z0-9_]+):',r'"\1":',re.search(r'HDS=(\{.*?\})',IDX,re.S).group(1)))
def neon(CT):
    def fig(n,w,x,y):
        k=CT.get(n) or next((v for a,v in CT.items() if norm(a)==norm(n)),None);q=HD0.get(k) if k else None
        if not q:
            print('NO CUT-OUT, round photo used:',n);return f'<img src="{U}{PH[n]}" class=a style="width:{w*1.5:.0f}px;height:{w*1.5:.0f}px;border-radius:50%;object-fit:cover;left:{x-w*.75:.0f}px;top:{y}px;border:5px solid #E5A93B">'
        hh=w/q[1];return f'<img src="{U}cut/{k}.webp" class=a style="height:{hh:.0f}px;left:{x-q[0]*hh:.0f}px;top:{y-q[2]*hh:.0f}px">'
    k=n-1;co=3 if k in(3,5,6) else 2 if k<7 else 4;ro=1 if k<4 else 2;gh=(596-16*(ro-1))/ro;cd='';t=P[0]
    for i,p in enumerate(P[1:]):
        r=i//co;m=min(co,k-r*co);gw=(1000-16*(m-1))/m;x=40+(i-r*co)*(gw+16);y=628+r*(gh+16);hw=92 if ro==2 else 150
        cd+=(f'<div class=a style="left:{x:.0f}px;top:{y:.0f}px;width:{gw:.0f}px;height:{gh:.0f}px;border-radius:24px;overflow:hidden;background:linear-gradient(150deg,#1b2740,#101724 60%);border:2px solid #24405a">'
          f'<div class=a style="right:-60px;top:-60px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle,#00D4FF40,transparent 70%)"></div>{fig(p[1],hw,gw*.74,24)}<div class=a style="inset:0;background:linear-gradient(transparent 42%,#0b111cf2 70%)"></div>'
          f'<div class=a style="left:18px;top:16px;background:#E5A93B;color:#14100a;border-radius:9px;padding:6px 14px;font:800 20px I">{e(p[0])}</div><div class=s style="position:absolute;left:18px;top:52px;font-size:{92 if ro==2 else 124}px;line-height:1;color:#00D4FF;text-shadow:0 2px 14px #000">{p[2]}</div>'
          f'<div class=a style="left:18px;right:14px;bottom:13px"><b class=fit data-w={gw-36:.0f} style="display:block;width:{gw-36:.0f}px;font-size:38px">{e(p[1])}</b><p class=fit data-w={gw-36:.0f} style="width:{gw-36:.0f}px;font:600 19px/1.35 I;color:#dbe3ee;margin-top:4px">beat {e(p[3])}</p><p class=fit data-w={gw-36:.0f} style="width:{gw-36:.0f}px;font:600 17px/1.35 I;color:#E5A93B">{e(p[4])} · {p[5]}</p></div></div>')
    return CSS+f"""<style>body{{background:#070B12;color:#fff}}</style><div class=a style="inset:0;background:radial-gradient(700px 420px at 78% 24%,#D61C2A66,transparent),radial-gradient(600px 400px at 0 0,#00D4FF22,transparent)"></div>
<img src="{U}wsplash.webp" class=a style="left:44px;top:32px;height:104px"><div class=a style="left:136px;top:44px;font:800 46px/1 B">WHITECOW GAMING<div style="font:700 21px I;color:#aeb9c9;margin-top:7px">WCG eFootball Club</div></div><div class=a style="right:44px;top:50px;text-align:right;font:700 24px/1.4 I;color:#dbe3ee">One star from each community<br><span style="color:#E5A93B">{week}</span></div>
<div class=a style="left:40px;top:160px;width:1000px;height:452px;border-radius:28px;overflow:hidden;background:linear-gradient(120deg,#101724 30%,#6d0f19);border:3px solid #D61C2A;box-shadow:0 0 50px #D61C2A66">{fig(t[1],178,800,26)}<div class=a style="inset:0;background:linear-gradient(90deg,#101724 32%,#10172400 66%),linear-gradient(transparent 76%,#0b111ccc)"></div>
<h1 class=a style="left:34px;top:22px;font-size:84px;line-height:1;white-space:nowrap">One club <span style="color:#ff3344">{W} stars</span></h1><div class=a style="left:36px;top:118px;background:#E5A93B;color:#14100a;border-radius:10px;padding:8px 18px;font:800 22px I">{e(t[0])} · BEST WIN</div><div class=s style="position:absolute;left:30px;top:150px;font-size:210px;line-height:1;text-shadow:0 0 40px #D61C2A">{t[2]}</div><b class="a fit" data-w=560 style="left:36px;top:352px;width:560px;font-size:56px">{e(t[1])}</b><p class=a style="left:37px;bottom:16px;font:600 21px I;color:#dbe3ee">beat {e(t[3])} · {e(t[4])} · {t[5]}</p></div>{cd}
<div class=a style="left:40px;right:40px;bottom:24px;display:flex;justify-content:space-between;align-items:center;font:600 18px/1.4 I;color:#aeb9c9"><span>How we choose: a player's biggest single-game win in each community.<br>One place per player. Only communities with results we could read.</span><span style="font:800 24px I;color:#fff">wcgefootball.com</span></div>"""
with sync_playwright() as p:
    b=p.chromium.launch();_a=b.new_page(viewport=dict(width=411,height=900));_a.goto(U+'?apptest',wait_until='load');_a.wait_for_timeout(2500);D=neon(_a.evaluate('wcgCut'));_a.close();g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);g.goto(U+'robots.txt');g.set_content(D,wait_until='load');g.wait_for_timeout(600)
    g.evaluate("document.querySelectorAll('.fit').forEach(x=>{let s=parseFloat(getComputedStyle(x).fontSize);while(s>10&&x.scrollWidth>+x.dataset.w){s-=.5;x.style.fontSize=s+'px'}})")
    os.makedirs(os.path.dirname(R+out),exist_ok=True);g.screenshot(path=R+out,type='jpeg',quality=90);b.close()
print('saved',out)
if '--publish' in sys.argv:
    s=IDX;m=re.search(r'^const N=(\[.*?\]);$',s,re.M);N=[x for x in json.loads(m.group(1)) if x[0]!=out]
    old=[x for x in N if x[3]=='All communities']
    if len(old)>=4:N.remove(old[-1])
    t=P[0];alt=f"One club, {W} stars, {week}: "+', '.join(f"{q[1]} {q[2]} ({q[0]})" for q in P)
    N.insert(next((i for i,x in enumerate(N) if not x[0].startswith(('events/','news-rewards'))),0),[out,alt,week,'All communities',f'One club, {W} stars: {week}',f"Our star from each community. {t[1]} won {t[2]} against {t[3]} ({t[4]}) on {t[0]}. Also on the poster: "+', '.join(f"{q[1]} ({q[0]}, {q[2]} v {q[3]})" for q in P[1:])+'.'])
    s=s[:m.start(1)]+json.dumps(N,ensure_ascii=False)+s[m.end(1):]
    sl=(f'<!--ALLSTARS-SLIDE--><a class="fsl" href="#news" data-more="See all news" data-poster="{out}"><img loading="lazy" decoding="async" src="{out}" alt="{e(alt)}" style="object-position:50% 40%">'
        f'<div class="fcap"><span class="kick">All communities</span><h2>One club. {W.capitalize()} stars.</h2><span class="dt">{week} · tap to see the full poster</span></div></a><!--/ALLSTARS-SLIDE-->')
    s,k=re.subn(r'<!--ALLSTARS-SLIDE-->.*?<!--/ALLSTARS-SLIDE-->',lambda _:sl,s,count=1,flags=re.S)
    if not k:
        assert '<!--COMM-SLIDE-->' in s;s=s.replace('<!--COMM-SLIDE-->',sl+'\n<!--COMM-SLIDE-->',1)
    c=s[s.find('id="fCar"'):];c=c[:c.find('</section>')];print('home slider slides:',c.count('class="fsl'),'(tell Romel when it reaches 8)')
    open(R+'index.html','w',encoding='utf-8').write(s);print('published in News and the home slider')
