"""Light copies of big posters, so the site opens fast on mobile data. Runs by itself at the start of tools/health.py.
Every News / home slider picture wider than 1080 px or over 220 KB gets a 1080 px WebP next to it in light/.
The slider and the News cards show the light one; tapping still opens the full-quality poster (data-poster / News link).
(The sitemap is written by tools/pages.py.)"""
import re,json,os,datetime
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');os.chdir(R)
s=o=open('index.html',encoding='utf-8').read()
N=json.loads(re.search(r'^const N=(\[.*?\]);$',s,re.M).group(1))
a=s.find('id="fCar"');b=s.find('</section>',a);car=s[a:b]
P=list(dict.fromkeys([n[0] for n in N]+re.findall(r'data-poster="([^"]+)"',car)));L={}
os.makedirs('light',exist_ok=True)
for p in P:
    f,_,v=p.partition('?')
    if not os.path.exists(f):continue
    im=Image.open(f)
    if im.width<=1080 and os.path.getsize(f)<=220*1024:continue
    q='light/'+re.sub(r'\.\w+$','',f).replace('/','-')+'.webp'
    if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(f):
        im=im.convert('RGB')
        if im.width>1080:im=im.resize((1080,round(im.height*1080/im.width)),Image.LANCZOS)
        im.save(q,quality=86,method=6)
    if os.path.getsize(q)<os.path.getsize(f)*.85:L[p]=q+('?'+v if v else '')
for f in os.listdir('light'):
    if 'light/'+f not in [x.split('?')[0] for x in L.values()] and f[:4] not in('h400','h640','h900'):os.remove('light/'+f)
# --- home slider (Step 2 speed, 26 Dec 2026): only the first slide loads with the page (small copy, preloaded), the others wait in data-src
import base64,io,html as H
def slide(m):
    a,tag=re.sub(r' style="--r:[^"]*"','',m[1]),m[2];p=re.search(r'data-poster="([^"]+)"',a)[1];f,_,v=p.partition('?')
    if not os.path.exists(f):return m[0]
    first=slide.n==0;slide.n+=1;im=Image.open(f);W,h=im.size;r=W/h;n=re.sub(r'\.\w+$','',f).replace('/','-');Q=[]
    for w in (400,640,900):
        q=f'light/h{w}-{n}.webp';HERO.add(q)
        if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(f):
            x=im.convert('RGB');w2=min(w,W);x.resize((w2,round(h*w2/W)),Image.LANCZOS).save(q,quality=80,method=6)
        Q.append(q+('?'+v if v else ''))
    x=im.convert('RGB');x.thumbnail((28,28));b=io.BytesIO();x.save(b,'WEBP',quality=40);bg='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
    alt=re.search(r'alt="([^"]*)"',tag)[1];st=re.search(r'style="([^"]*)"',tag);ss=f'{Q[0]} 400w, {Q[1]} 640w, {Q[2]} 900w';sz=f'(max-width:820px) {round(230*r)}px, {round(440*r)}px'
    d='' if first else 'data-'
    if first:slide.pre=f'<link rel="preload" as="image" type="image/webp" href="{Q[1]}" imagesrcset="{ss}" imagesizes="{sz}" fetchpriority="high">'
    a=re.sub(r'class="fsl( on)?(?: tall)?"',lambda k:f'class="fsl{k[1] or ""}{" tall" if r<=1.2 else ""}" style="--r:{r:.3f}"',a)
    return a+f'<div class="fbg" style="background-image:url({bg})"></div><img {"fetchpriority=\"high\" " if first else ""}decoding="async" {d}src="{Q[1]}" {d}srcset="{ss}" sizes="{sz}" width="{W}" height="{h}" alt="{alt}"'+(f' style="{st[1]}"' if st else '')+'>'
slide.n=0;slide.pre='';HERO=set()
car=re.sub(r'(<a class="fsl[^>]*data-poster="[^"]+"[^>]*>)(?:<div class="fbg"[^>]*></div>)?(<img [^>]*>)',slide,car)
s=s[:a]+car+s[b:]
s=re.sub(r'<!--HERO-PRE-->.*?<!--/HERO-PRE-->',lambda _:'<!--HERO-PRE-->'+slide.pre+'<!--/HERO-PRE-->',s,flags=re.S)
# --- small copies (sm/) of the stat cards, leader photos and scorecards for the lists; a tap still opens the full picture (data-full)
os.makedirs('sm',exist_ok=True);SM=set()
def small(f,w=560):
    q='sm/'+re.sub(r'\.\w+$','',f).replace('/','-')+'.webp';SM.add(q)
    if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(f):
        x=Image.open(f).convert('RGB')
        if x.width>w:x=x.resize((w,round(x.height*w/x.width)),Image.LANCZOS)
        x.save(q,quality=84,method=6)
    return q
def simg(m):
    t=m[0];f=re.search(r' src="((?:a|lead)/[^"?]+\.jpg)(\?[^"]*)?"',t);g=re.search(r' data-full="((?:a|lead)/[^"?]+\.jpg)(\?[^"]*)?"',t);k=f or g
    if not k or not os.path.exists(k[1]):return t
    full=k[1]+(k[2] or '');t=re.sub(r' data-full="[^"]*"','',t)
    return re.sub(r' src="[^"]*"',lambda _:f' src="{small(k[1])}{k[2] or ""}" data-full="{full}"',t,count=1)
s=re.sub(r'<img (?=[^>]*(?:src|data-full)="(?:a|lead)/)[^>]*>',lambda m:simg(m) if "'+" not in m[0] else m[0],s)
# leader photos in the lists of player photos, captains and MOTM
def lp(m):return f'"{small(m[1])}{m[2] or ""}"' if os.path.exists(m[1]) else m[0]
s='\n'.join(re.sub(r'"(lead/[\w-]+\.jpg)(\?v=\d+)?"',lp,l) if re.match(r'const (PH|CP)=|\s*\{id:"',l) else l for l in s.split('\n'))
for f in re.findall(r'"sm/lead-([\w-]+)\.webp',s):
    if os.path.exists(f'lead/{f}.jpg'):small(f'lead/{f}.jpg')
for f in re.findall(r'^\["(mc/[^"?]+)',s,re.M):
    if os.path.exists(f):small(f)
for f in os.listdir('sm'):
    if 'sm/'+f not in SM:os.remove('sm/'+f)
for f in os.listdir('light'):
    if f[:4] in('h400','h640','h900') and 'light/'+f not in HERO:os.remove('light/'+f)
# --- feed/ (27 Dec 2026): the pictures of the app's lists. Scorecards and posters 720 px, download cards 480 px; a tap opens the original.
# window.FD = {original: [height / width, short content mark]}: the app knows the shape before the picture is there, and a changed picture gets a new address
import hashlib
os.makedirs('feed',exist_ok=True);FD={}
def feed(p,w,q):
    f=p.split('?')[0]
    if not os.path.exists(f) or f in FD:return
    g='feed/'+re.sub(r'\.\w+$','',f).replace('/','-')+'.webp';im=Image.open(f)
    if not os.path.exists(g) or os.path.getmtime(g)<os.path.getmtime(f):
        x=im.convert('RGB')
        if x.width>w:x=x.resize((w,round(x.height*w/x.width)),Image.LANCZOS)
        x.save(g,quality=q,method=6)
    FD[f]=[round(im.height/im.width,3),hashlib.md5(open(g,'rb').read()).hexdigest()[:4]]
for p in P+re.findall(r'^\["(mc/[^"]+)"',s,re.M):feed(p,720,78)
for k in ('STARP','POTWP','RANKP'):
    m=re.search(r'window\.'+k+r'=(\[.*?\]);',s,re.S)
    for p in re.findall(r'"([\w/.-]+\.jpg)(?:\?[^"]*)?"',m[1] if m else ''):feed(p,480,80)
FN={'feed/'+re.sub(r'\.\w+$','',f).replace('/','-')+'.webp' for f in FD}
for f in os.listdir('feed'):
    if 'feed/'+f not in FN:os.remove('feed/'+f)
s=re.sub(r'/\*LT-START\*/.*?/\*LT-END\*/',lambda _:'/*LT-START*/window.LT='+json.dumps(L,ensure_ascii=False)+';window.FD='+json.dumps(FD,ensure_ascii=False,separators=(',',':'))+';/*LT-END*/',s,flags=re.S)
if s!=o:open('index.html','w',encoding='utf-8').write(s)
# small pictures (380 px) for the lists in the app: thumb/<name>.webp for every News picture, poster and Match Centre card
os.makedirs('thumb',exist_ok=True);T=set()
for p in P+re.findall(r'^\["(mc/[^"]+)"',s,re.M):
    f=p.split('?')[0]
    if not os.path.exists(f):continue
    q='thumb/'+re.sub(r'\.\w+$','',f).replace('/','-')+'.webp';T.add(q)
    if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(f):
        im=Image.open(f).convert('RGB');im=im.crop((0,0,im.width,min(im.height,int(im.width*1.1))));im.thumbnail((380,420),Image.LANCZOS);im.save(q,quality=78,method=6)
for f in os.listdir('thumb'):
    if 'thumb/'+f not in T:os.remove('thumb/'+f)
print('light posters',len(L),'|',sum(os.path.getsize(p.split('?')[0]) for p in L)//1024,'KB ->',sum(os.path.getsize(p.split('?')[0]) for p in L.values())//1024,'KB')
print('feed pictures',len(FD),'|',sum(os.path.getsize(f) for f in FD)//1024,'KB ->',sum(os.path.getsize(f) for f in FN)//1024,'KB')
