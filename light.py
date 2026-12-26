"""Light copies of big posters, so the site opens fast on mobile data. Runs by itself at the start of tools/health.py.
Every News / home slider picture wider than 1080 px or over 220 KB gets a 1080 px WebP next to it in light/.
The slider and the News cards show the light one; tapping still opens the full-quality poster (data-poster / News link).
Also sets today's date for the home page in sitemap.xml."""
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
    if 'light/'+f not in [x.split('?')[0] for x in L.values()]:os.remove('light/'+f)
car=re.sub(r'(data-poster="([^"]+)"[^>]*><img [^>]*?src=")[^"]+"',lambda m:m[1]+L.get(m[2],m[2])+'"',car)
s=s[:a]+car+s[b:]
s=re.sub(r'/\*LT-START\*/.*?/\*LT-END\*/',lambda _:'/*LT-START*/window.LT='+json.dumps(L,ensure_ascii=False)+';/*LT-END*/',s,flags=re.S)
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
x=open('sitemap.xml').read();y=re.sub(r'(wcgefootball\.com/</loc><lastmod>)[\d-]+',lambda m:m[1]+datetime.date.today().isoformat(),x)
if x!=y:open('sitemap.xml','w').write(y)
print('light posters',len(L),'|',sum(os.path.getsize(p.split('?')[0]) for p in L)//1024,'KB ->',sum(os.path.getsize(p.split('?')[0]) for p in L.values())//1024,'KB')
