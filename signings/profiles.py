"""Romel, 1 Jan 2027: new pictures of the 5 signings everywhere: round photo (p/, PH), app cut-out (cut/, CUT + HDS), signing poster in each profile and in My cards (SIGNP).
Safe to run again. New signing: add a line to PL, run draw.py first (signings/<key>.jpg), then this. App code twice: index.html and tools/app/app.html."""
import re,json,os,subprocess
from PIL import Image,ImageFilter,ImageEnhance,ImageDraw,ImageChops
T='tools/signings/';Dt='1 January 2027'
# squad name, new file key, cut-out, bottom crop, signings/ poster, head width in the round photo
PL=[("Alamin Hossain","alamin2","p1",1195,"alamin-hossain",232),("Showroar Islam Shajib","showroar2","p2",1040,"showroar-islam-shajib",236),("Inzamul Hassan","inzamul2","p3",1120,"inzamul-hassan",262),("আসিফ আহমেদ","asif2","p4",1542,"asif-ahmed",268),("Fahim Moon M","fahimmoon2","p5",2560,"fahim-moon-m",232)]
CF={}
for n,k,src,bot,po,hw in PL:
    im=Image.open(T+src+'.png').convert('RGBA');im=im.crop((0,0,im.width,bot));im=im.crop(im.getchannel('A').point(lambda v:255*(v>20)).getbbox())
    if k=='asif2':q=Image.new('RGBA',(im.width,round(im.height*1.1)));q.paste(im,(0,q.height-im.height));im=q # wide shoulders: stay inside the card frame
    h=760;w=round(im.width*h/im.height);im.resize((w,h),3).save(f'cut/{k}.webp',quality=88,method=6);CF[k]=im
P='index.html';A='tools/app/app.html';s=open(P,encoding='utf-8').read();a=open(A,encoding='utf-8').read()
def put(t,name,key,val,tail=''):
    m=re.search(r'const '+name+r'=(\{.*?\})(?=;)',t,re.S);d=json.loads(m[1]);d[key]=val
    return t[:m.start(1)]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+t[m.end(1):]
for n,k,*_ in PL:
    s=put(s,'PH',n,f'p/{k}.webp');s=put(s,'CUT',n,k);a=put(a,'CUT',n,k)
open(P,'w',encoding='utf-8').write(s)
H=json.loads(subprocess.check_output(['python3','tools/appstyle/heads.py']))
for n,k,src,bot,po,hw in PL:
    q=H[k];s=put(s,'HDS',k,q[:3]);a=put(a,'HDS',k,q[:3]);im=CF[k];f=max(hw/(q[1]*im.height),(600-54)/(im.height*(1-q[2])));im=im.resize((round(im.width*f),round(im.height*f)),3)
    bg=Image.open(T+'stad.jpg').convert('RGB');z=bg.width/1080;bg=bg.crop((int(190*z),int(150*z),int(890*z),int(850*z))).resize((600,600),3).filter(ImageFilter.GaussianBlur(7))
    g=Image.new('L',(600,600));ImageDraw.Draw(g).ellipse((60,20,540,500),fill=235);bg=Image.composite(Image.new('RGB',(600,600),'#c4182a'),bg,g.filter(ImageFilter.GaussianBlur(70)))
    x=round(300-q[0]*im.height);sh=Image.new('L',(600,600));sh.paste(im.getchannel('A'),(x,64-round(q[2]*im.height)));bg=Image.composite(Image.new('RGB',(600,600),'#12040a'),bg,sh.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.6)));bg.paste(im,(x,54-round(q[2]*im.height)),im);bg.save(f'p/{k}.webp',quality=88,method=6)
# poster in the profile
sg=json.dumps([[n,Dt,f'signings/{po}.jpg',f'signings/{po}-640.webp'] for n,k,src,bot,po,hw in PL],ensure_ascii=False)
B='''/*SIGNP-START*/ /* signing posters of new players: [squad name, date, poster, small picture]. tools/signings/profiles.py */
window.SIGNP='''+sg+''';
window.wcgSignOf=n=>{const q=window.wcgSqName(n);return (window.SIGNP||[]).filter(x=>k(x[0])?k(x[0])===k(q):x[0]===q)};
window.wcgSignHtml=(n,mine)=>{const L=window.wcgSignOf(n);if(!L.length)return '';return '<div class="pstar pmile"><h4>✍️ '+(mine?'My ':'')+'Signing poster</h4> <div class="pstl">'+L.map(x=>'<figure><a href="'+x[2]+'" target="_blank" rel="noopener"><img src="'+x[3]+'" alt="WCG eFootball Club signing poster" loading="lazy" decoding="async"></a><figcaption><b>Welcome to WCG</b><br><span style="opacity:.8;font-size:12px">'+x[1]+'</span><br><a class="btn sm fill" href="'+x[2]+'" download="WCG-signing-'+x[2].replace(/^.*\\//,'')+'">'+wcgDl+'Download poster</a></figcaption></figure>').join('')+'</div></div>'};
/*SIGNP-END*/
'''
s=re.sub(r'/\*SIGNP-START\*/.*?/\*SIGNP-END\*/\n','',s,flags=re.S);s=s.replace('/*STARP-START*/',B+'/*STARP-START*/',1)
def once(t,old,new,mark):
    if mark in t:return t
    assert t.count(old)==1,(old,t.count(old));return t.replace(old,new)
s=once(s,"(window.wcgStarHtml?window.wcgStarHtml(mine.name,1):'')","(window.wcgStarHtml?window.wcgStarHtml(mine.name,1):'')+(window.wcgSignHtml?window.wcgSignHtml(mine.name,1):'')",'wcgSignHtml(mine.name')
s=once(s,"h+=window.wcgStarHtml?window.wcgStarHtml(n):'';","h+=window.wcgStarHtml?window.wcgStarHtml(n):'';h+=window.wcgSignHtml?window.wcgSignHtml(n):'';",'wcgSignHtml(n)')
def app(t):
    t=once(t,"f:f('Star',x[1])}))}catch(x){}return o};","f:f('Star',x[1])}))}catch(x){}\n try{wcgSignOf(n).forEach(x=>o.push({t:'New signing',s:x[1],i:x[2],th:x[3],f:f('Signing',x[1])}))}catch(x){}return o};","wcgSignOf(n).forEach")
    t=once(t,"[/^potw\\//,'#1c9a5b','#04170e','we']","[/^potw\\//,'#1c9a5b','#04170e','we'],[/^signings\\//,'#d61c2a','#25060a','']","[/^signings")
    return once(t," return {i,x,t,n,u,d,w,"," else if(/^signings\\//.test(r)){n=String((x[1].split(': ')[1]||'').split(', ').length);u='new players'}\n return {i,x,t,n,u,d,w,","/^signings\\//.test(r)")
s=app(s);a=app(a);tr={"Signing poster":"সাইনিং পোস্টার","My Signing poster":"আমার সাইনিং পোস্টার","New signing":"নতুন খেলোয়াড়","Welcome to WCG":"WCG-তে স্বাগতম","new players":"নতুন খেলোয়াড়"}
key='"New signings": "নতুন খেলোয়াড়"';assert s.count(key)==1
s=s.replace(key,', '.join([json.dumps(x)+': '+json.dumps(y,ensure_ascii=False) for x,y in tr.items() if json.dumps(x)+':' not in s]+[key]))
open(P,'w',encoding='utf-8').write(s);open(A,'w',encoding='utf-8').write(a);print({k:H[k] for _,k,*_ in PL})
