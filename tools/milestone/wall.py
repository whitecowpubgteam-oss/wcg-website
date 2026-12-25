"""News picture with every milestone poster, by club. python3 tools/milestone/wall.py milestones/wall-YYYY-MM-DD.jpg"""
import sys,re,json,itertools
from playwright.sync_api import sync_playwright
sys.argv=[sys.argv[0]]+sys.argv[1:];out=sys.argv[1]
import importlib.util,os
sp=importlib.util.spec_from_file_location('m',os.path.join(os.path.dirname(os.path.abspath(__file__)),'make.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
L=json.loads(re.search(r'window\.MILEP=(\[.*?\]);/\*MILEP-END',open('index.html',encoding='utf-8').read(),re.S).group(1));seen=set();T=[]
for x in L:
    if x[0] not in seen:seen.add(x[0]);T.append(x)
G=[(k,list(v)) for k,v in itertools.groupby(T,key=lambda x:x[1])]
if len(G)>1 and len(G[0][1])==1:G=[((G[0][0],G[1][0]),G[0][1]+G[1][1])]+G[2:]
W=lambda n:min(160 if n<5 else 236,(1010-12*(n-1))/n)
avail=1350-196-54;hs=[W(len(v))*1.25 for _,v in G];gap=62;f=min(1,(avail-gap*len(G))/sum(hs));gap=62+max(0,(avail-gap*len(G)-sum(hs)*f))/len(G)*.9;h='';y=196
for (k,v),H in zip(G,hs):
    w=H*f/1.25;tw=len(v)*w+12*(len(v)-1);x=(1080-tw)/2;lab=' &amp; '.join(map(str,k)) if isinstance(k,tuple) else k
    h+=f'<div class="a t" style="left:0;right:0;top:{y}px;text-align:center;font-size:31px;line-height:46px"><span style="color:#D71920">{lab}</span> wins club</div>';y+=48
    for i,q in enumerate(v):h+=f'<img class=a src="{m.b64(q[3].split("?")[0],"image/webp")}" style="left:{x+i*(w+12):.1f}px;top:{y}px;width:{w:.1f}px;border-radius:9px;box-shadow:0 0 0 1px #dcdde1,0 8px 18px rgba(40,10,14,.22)">'
    y+=H*f+gap-48
H=m.FONT+f'''{m.slab('800px 0,1080px 0,1080px 170px','linear-gradient(200deg,#f0232c,#a80d16)')}{m.slab('768px 0,784px 0,1080px 180px,1080px 190px','#16161a')}<img class=a src="{m.LOGO}" style="left:34px;top:26px;height:132px"><div class="a t" style="left:0;right:0;top:26px;text-align:center;font-size:82px;line-height:1.2">Win <span style="color:#D71920">milestones</span></div><div class=a style="left:0;right:0;top:134px;text-align:center;font:700 24px I;color:#4b4e56">{len(T)} WCG players · COBEG, all time · download yours from your profile</div>{h}<div class=a style="left:40px;right:40px;bottom:14px;display:flex;justify-content:space-between;font:700 19px I;color:#6d7179"><span>WCG eFootball Club</span><span>COBEG stats, {m.WHEN}</span><span>wcgefootball.com</span></div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);g.set_content(H,wait_until='load');g.wait_for_timeout(500);g.screenshot(path=out,type='jpeg',quality=88);b.close()
print(out,[(k,len(v)) for k,v in G])
