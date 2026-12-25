"""Monthly "WCG on eKickHub" podium poster. Usage (repo root, local server on port 8765):
  python3 tools/ekickhub/make.py ekickhub/YYYY-MM-DD.jpg [--publish]
Reads window.EK (index.html, between EK-START and EK-END; refresh it first). Podium = best 3 WCG players with a cut-out, strip = next 4."""
from playwright.sync_api import sync_playwright
import re,sys,os,json,html,subprocess,unicodedata
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
out=sys.argv[1];src=open('index.html',encoding='utf-8').read();ek=src[src.index('/*EK-START*/'):src.index('/*EK-END*/')]
EK=json.loads(subprocess.run(['node','-e','const window={};'+ek+';console.log(JSON.stringify(window.EK))'],capture_output=True,text=True,check=True).stdout)
KEY={'nazmulnayem':'nazmul'};key=lambda n:(lambda k:KEY.get(k,k))(re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower()))
R='http://localhost:8765/tools/';FACE=eval(re.search(r"FACE=(\{.*?\})\nKEY",open('tools/bigwins/make.py').read(),re.S).group(1))
CUT={os.path.basename(f).rsplit('.',1)[0]:f for f in FACE}
A=[(CUT[key(p[0])],p) for p in EK['pl'] if key(p[0]) in CUT][:7];assert len(A)==7,'fewer than 7 players with a cut-out'
def two(n):
    w=n.split();return n if len(n)<15 else ' '.join(w[:len(w)//2])+'<br>'+' '.join(w[len(w)//2:])
T=[(f,two(p[0]),p[1],p[7],p[2],p[3],p[6]) for f,p in A[:3]];L=[(f,p[0],p[1],p[7],p[2],p[3]) for f,p in A[3:]]
def cut(f,cx,top,head,ex=''):
    x,t,c=FACE[f];s=head/(c-t);return f'<img src="{R}{f}" style="position:absolute;width:{300*s:.0f}px;left:{cx-x*s:.0f}px;top:{top-t*s:.0f}px;{ex}">'
# podium: x centre, width, block top, head size, head top, colours
G=[(540,372,650,196,262,'linear-gradient(#e5222a,#a90f16)','#fff'),(186,320,742,172,408,'linear-gradient(#34353c,#1b1c21)','#fff'),(894,320,778,172,444,'linear-gradient(#34353c,#1b1c21)','#fff')]
pod=''
for (f,n,rk,pt,pl,w,mo),(cx,wd,top,hd,ht,bg,fg) in list(zip(T,G))[::-1]:
    one=rk==1;z=20 if one else 10
    pod+=f'''<div style="position:absolute;left:{cx-wd/2-(60 if one else 14)}px;width:{wd+(120 if one else 28)}px;top:0;height:{top+(6 if one else -4)}px;overflow:hidden;z-index:{z}">{cut(f,wd/2+(60 if one else 14),ht,hd,'filter:drop-shadow(0 0 26px rgba(0,0,0,.55))')}</div>
<div style="position:absolute;left:{cx-wd/2-14}px;width:{wd+28}px;top:{top-10}px;height:26px;background:{'#ff6a5e' if one else '#5a5c66'};clip-path:polygon(5% 0,95% 0,100% 100%,0 100%);z-index:{z+1}"></div>
<div style="position:absolute;left:{cx-wd/2-14}px;width:{wd+28}px;top:{top+16}px;height:{1010-top-16}px;background:{bg};color:{fg};text-align:center;z-index:{z+1};padding-top:{10 if one else 8}px"><div class=s style="font-size:{124 if one else 92}px;line-height:.95;{'color:#ffd34d' if one else ''}">#{rk}</div><b style="display:block;font-size:{52 if one else 41}px;line-height:.98">{n}</b><p style="font:700 {25 if one else 21}px I;margin-top:{10 if one else 7}px">{pt} points</p><p style="font:600 {21 if one else 18}px I;opacity:.85;margin-top:3px">{w} wins in {pl} matches</p></div>'''
st=''
for i,(f,n,rk,pt,pl,w) in enumerate(L):
    st+=f'''<div style="position:absolute;left:{26+i*259}px;top:1034px;width:252px;height:236px;background:#fff;color:#141416;transform:skewX(-6deg);border-radius:10px;overflow:hidden;z-index:40"><div style="position:absolute;inset:0;transform:skewX(6deg)"><div style="position:absolute;left:-20px;right:-20px;top:0;height:134px;overflow:hidden;background:#dcd8cf">{cut(f,204,8,116)}</div><div class=s style="position:absolute;left:16px;top:4px;font-size:60px;line-height:1;color:#D71920">#{rk}</div><div style="position:absolute;left:0;right:0;top:142px;text-align:center"><b style="font-size:34px;line-height:1;white-space:nowrap">{n}</b><p style="font:700 19px/1.35 I;margin-top:3px">{pt} points</p><p style="font:600 16px/1.2 I;color:#55565c">{w} wins in {pl}</p></div></div></div>'''
H=f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:B;src:url({R}potw/barlowcondensed-800-normal.ttf.woff2)}}@font-face{{font-family:I;src:url({R}potw/inter-wght-normal.ttf.woff2);font-weight:100 900}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I;color:#fff;background:#0f0f12}}b,h1,.s{{font-family:B;font-weight:800;text-transform:uppercase}}</style>
<div style="position:absolute;inset:0;background:radial-gradient(640px 620px at 50% 40%,rgba(215,25,32,.75),transparent 72%),linear-gradient(100deg,transparent 18%,rgba(255,255,255,.07) 26%,transparent 34%),linear-gradient(80deg,transparent 66%,rgba(255,255,255,.07) 74%,transparent 82%)"></div>
<h1 style="position:absolute;left:44px;top:36px;font-size:112px;line-height:.88;z-index:30">WCG on<br><span style="text-transform:none">eKickHub</span></h1><img src="{R}potw/wlogo.png" style="position:absolute;right:40px;top:36px;height:132px;z-index:30"><p style="position:absolute;right:44px;top:186px;text-align:right;font:700 21px/1.45 I;z-index:30">All-time player ranking<br>out of {EK['of']} players<br><span style="opacity:.8">{EK['upd']}</span></p>
{pod}{st}<div style="position:absolute;left:48px;right:48px;bottom:26px;display:flex;justify-content:space-between;font:700 22px I;z-index:50"><span>WCG eFootball Club</span><span>wcgefootball.com</span></div>"""
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);g.goto('http://localhost:8765/robots.txt');g.set_content(H,wait_until='load');g.wait_for_timeout(700);os.makedirs(os.path.dirname(out),exist_ok=True);g.screenshot(path=out,type='jpeg',quality=90);b.close()
print('saved',out,[p[0] for f,p in A])
if '--publish' in sys.argv:
    s=src;m=re.search(r'^const N=(\[.*?\]);$',s,re.M);N=[x for x in json.loads(m.group(1)) if x[0]!=out];t=A[0][1];c=EK['club'][0]
    old=[x for x in N if x[3]=='eKickHub']
    if len(old)>=3:N.remove(old[-1])
    al=f"WCG on eKickHub poster, {EK['upd']}: "+', '.join(f"{p[0]} #{p[1]}" for f,p in A)
    lead=f"{t[0]} is number {t[1]} on eKickHub"
    N.insert(0,[out,al,EK['upd'],'eKickHub',lead,f"{t[0]} is #{t[1]} of {EK['of']} players in eKickHub's all-time ranking: {t[7]} points, {t[3]} wins in {t[2]} matches. WCG is #{c['rk']} of {c['of']} clubs with {c['pts']} points. Also on the poster: "+', '.join(f"{p[0]} (#{p[1]})" for f,p in A[1:])+'.'])
    s=s[:m.start(1)]+json.dumps(N,ensure_ascii=False)+s[m.end(1):];e=html.escape
    sl=(f'<!--EKH-SLIDE--><a class="fsl" href="#news" data-more="See all news" data-poster="{out}"><img loading="lazy" decoding="async" src="{out}" alt="{e(al)}" style="object-position:50% 34%">'
        f'<div class="fcap"><span class="kick">WCG on eKickHub</span><h1>{e(t[0])} is number {t[1]}</h1><span class="dt">{EK["upd"]} · tap to see the full poster</span></div></a><!--/EKH-SLIDE-->')
    s,n=re.subn(r'<!--EKH-SLIDE-->.*?<!--/EKH-SLIDE-->',lambda _:sl,s,count=1,flags=re.S)
    if not n:s=s.replace('<!--BIGWINS-SLIDE-->',sl+'\n<!--BIGWINS-SLIDE-->',1)
    c=s[s.find('id="fCar"'):];c=c[:c.find('</section>')];print('home slider slides:',c.count('class="fsl'),'(tell Romel when it reaches 8)')
    open('index.html','w',encoding='utf-8').write(s);print('published in News and the home slider')
