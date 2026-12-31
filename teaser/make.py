"""Facebook teaser for a WCG poster: shows the numbers, hides the players (black shadows with "?"), sends people to the website.
Usage (repo root, local server on port 8765), after the real poster is on the site:
  python3 tools/teaser/make.py bigwins|potw|stars|rank|community|bestxi <out.png>
Reads the newest data from index.html. Never put the teaser on the website: Romel posts it on Facebook instead of the full poster."""
import sys,os,re,json,unicodedata
from playwright.sync_api import sync_playwright
kind,out=sys.argv[1:3];D=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(os.path.join(D,'..','..'));U='http://localhost:8765/tools/'
FACE=eval(re.search(r"FACE=(\{.*?\})\nKEY",open(os.path.join(R,'tools/bigwins/make.py')).read(),re.S).group(1));KEY={'nazmulnayem':'nazmul'}
key=lambda n:(lambda k:KEY.get(k,k))(re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower()))
num=lambda x:str(int(float(x))) if float(x)==int(float(x)) else str(x)
s=open(os.path.join(R,'index.html'),encoding='utf-8').read()
with sync_playwright() as pw:
    b=pw.chromium.launch();g=b.new_page();g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort());g.goto('http://localhost:8765/',wait_until='domcontentloaded');g.wait_for_timeout(1200)
    A=g.evaluate("k=>window[k]||[]",{'potw':'POTWP','stars':'STARP','rank':'RANKP','bigwins':'MC','community':'MC','bestxi':'MC'}[kind])
    if kind=='bigwins':
        N=[x for x in json.loads(re.search(r'^const N=(\[.*?\]);$',s,re.M).group(1)) if x[3]=='Big Wins'][0]
        W=re.findall(r'(?:: |, )([^:,]+?) (\d+–\d+)(?=,|$)',N[1]);top=W[0][1]
        H,S,C,foot=f'Who won<br>{top}?',f'Our {len(W)} biggest wins this week. Can you guess the players?',[(n,v,'') for n,v in W[1:5]],f'See all {len(W)} players on'
    elif kind=='bestxi':   # the team published last by tools/bestxi/make.py
        J=json.load(open(os.path.join(R,'tools/bestxi/last.json')))[:4];H,S,C,foot='Who is in<br>our Best XI?','11 players, 7 subs, 6 communities. Can you guess the team?',[(z['n'],str(z['w']),'wins') for z in J],'See the full team on'
    elif kind=='community':   # the poster published last by tools/community/make.py
        J=json.load(open(os.path.join(R,'tools/community/last.json')));T=J['top'];one=T[0][1]=='#1'
        H=('Who is<br>number 1?' if one else 'Our best<br>on <span style="text-transform:none">%s?</span>'%J['comm']);S=f"WCG on {J['comm']}. Can you guess our top players?";C=[(n,v,l) for n,v,l in T[:4]];foot=f'See our top {len(T)} on'
    else:
        per=A[0][1];L=[x for x in A if x[1]==per]
        if kind=='potw':H,S,C,foot='Who leads<br>the week?',f'{len(L)} players made our Players of the Week. Are you one of them?',[(x[0],num(x[3]),'points') for x in L[:4]],f'See all {len(L)} players on'
        if kind=='stars':H,S,C,foot='Who are<br>the stars?',f'WCG Stars of {per}. Can you guess who they are?',[(x[0],str(x[2]).split(' · ')[0],'') for x in L[:4]],'See the stars on'
        if kind=='rank':H,S,C,foot='Who is<br>number 1?',f'WCG Club Rank, {per}. Are you in the top {len(L)}?',[(x[0],'#'+str(x[2]),'%.2f points'%float(x[4])) for x in L[:4]],f'See the top {len(L)} on'
    size=g.evaluate("async L=>Object.fromEntries(await Promise.all(L.map(u=>new Promise(r=>{const i=new Image;i.onload=()=>r([u,i.height/i.width]);i.onerror=()=>r([u,1.5]);i.src='tools/'+u}))))",list(FACE))
    m=len(C);step=1008/m;im=q=cap=''
    for i,(n,v,l) in enumerate(C):
        cx=36+step*(i+.5);top=[540,465][i%2];f=next((f for f in FACE if os.path.basename(f).rsplit('.',1)[0]==key(n)),None)
        if f:
            x,t,c=FACE[f];k=245/(c-t);y=max(top-t*k,1000-300*k*size[f]);im+=f'<img src="{U}{f}" style="position:absolute;width:{300*k:.0f}px;left:{cx-x*k:.0f}px;top:{y:.0f}px;filter:brightness(0)">'
        else:
            y=top;im+=f'<svg style="position:absolute;left:{cx-250:.0f}px;top:{y}px" width="500" height="620" viewBox="0 0 500 620"><path d="M170 122c-10-40-14-74 8-94 14-20 40-32 78-28 40-2 72 22 78 58 3 22-2 44-5 64 14-4 18 14 13 32-4 16-12 22-19 20-10 42-38 72-73 72s-63-30-73-72c-7 2-15-4-19-20-5-18-1-36 12-32z"/><path d="M205 210h90v62c0 22 34 30 86 44 70 20 100 58 106 150l10 154H3l10-154c6-92 36-130 106-150 52-14 86-22 86-44z"/></svg>'
        q+=f'<div class=s style="position:absolute;left:{cx-60:.0f}px;width:120px;text-align:center;top:{y+48:.0f}px;font-size:150px;line-height:1;z-index:900">?</div>'
        w=step-16;cap+=f'<div style="position:absolute;left:{cx-w/2:.0f}px;top:944px;width:{w:.0f}px;height:150px;background:#fff;color:#141416;border-radius:18px;text-align:center;z-index:2000;display:flex;flex-direction:column;align-items:center;justify-content:center"><div class="s fit" data-w={w-28:.0f} data-h={92 if l else 124} style="max-width:{w-28:.0f}px;font-size:{100 if l else 122}px;line-height:.95;color:#D71920">{v}</div>{f"<div style=\'font:700 23px I\'>{l}</div>" if l else ""}</div>'
    P=f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:B;src:url({U}potw/barlowcondensed-800-normal.ttf.woff2)}}@font-face{{font-family:I;src:url({U}potw/inter-wght-normal.ttf.woff2);font-weight:100 900}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I;color:#fff;background:#D71920}}h1,.s{{font-family:B;font-weight:800;text-transform:uppercase}}</style>
<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,#ff5a4f 0,#D71920 48%,#8f0d13 100%)"></div><h1 style="position:absolute;left:44px;top:44px;font-size:{190 if kind=="potw" else 200}px;line-height:.86">{H}</h1><img src="{U}potw/wlogo.png" style="position:absolute;right:40px;top:40px;height:128px">
<p style="position:absolute;left:48px;top:400px;font:700 29px I">{S}</p><div style="position:absolute;left:0;right:0;top:0;height:1040px;overflow:hidden">{im}{q}</div><div style="position:absolute;left:0;right:0;top:860px;bottom:0;background:linear-gradient(transparent,#2a0305 24%);z-index:1500"></div>{cap}
<div style="position:absolute;left:36px;right:36px;bottom:40px;height:186px;background:#fff;color:#141416;border-radius:24px;z-index:2000;display:flex;flex-direction:column;align-items:center;justify-content:center"><p style="font:700 27px I;margin-bottom:4px">{foot}</p><div class=s style="font-size:104px;line-height:1;text-transform:none;color:#D71920">wcgefootball.com</div></div>"""
    g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);g.goto('http://localhost:8765/robots.txt');g.set_content(P,wait_until='load');g.wait_for_timeout(500)
    g.evaluate("document.querySelectorAll('.fit').forEach(x=>{let s=parseFloat(getComputedStyle(x).fontSize);while(s>18&&(x.scrollWidth>+x.dataset.w||x.scrollHeight>+x.dataset.h)){s-=1;x.style.fontSize=s+'px'}})")
    g.screenshot(path=out);b.close();print('saved',out,C)
