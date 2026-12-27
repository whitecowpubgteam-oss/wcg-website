"""Cut-out photos for the WCG card in the app: tools/milestone/players.json -> cut/<key>.webp + the CUT list in app.html.
Run it again after a new cut-out was added to players.json, then tools/app/put.py (see README.md)."""
import json,os,re
from PIL import Image,ImageEnhance
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));P={**json.load(open('tools/milestone/players.json')),**json.load(open('tools/app/extra_cuts.json'))};os.makedirs('cut',exist_ok=True)
for n,v in P.items():
    f=f"cut/{v['key']}.webp";im=Image.open(v['cut']).convert('RGBA')
    if v.get('levels'):
        lo,hi=v['levels'];al=im.getchannel('A');im=im.convert('RGB').point(lambda q:max(0,min(255,(q-lo)*255/(hi-lo))));im=ImageEnhance.Color(im).enhance(v.get('col',1));im.putalpha(al)
    im=im.crop(im.getchannel('A').getbbox());h=760;w=int(im.width*h/im.height)
    if w>900:h=int(h*900/w);w=900
    im.resize((w,h),Image.LANCZOS).save(f,'WEBP',quality=86,method=6)
M=json.dumps({n:v['key'] for n,v in P.items()},ensure_ascii=False,separators=(',',':'))
for p in('tools/app/app.html','/home/claude/appbuild/app.html'):
    if os.path.exists(p):s=open(p,encoding='utf8').read();s,k=re.subn(r'const CUT=\{.*?\};/\* players',lambda m:'const CUT='+M+';/* players',s);assert k==1;open(p,'w',encoding='utf8').write(s)
print(len(P),'cut-outs')
