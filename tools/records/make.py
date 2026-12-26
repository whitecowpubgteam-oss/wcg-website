"""WCG Record Holders: monthly poster + the "How we calculated this" text that opens under it. See README.md.
  python3 tools/bestxi/points.py && python3 tools/records/make.py "26 Dec 2026" records/2026-12.jpg [--publish]"""
import sys,json,io,base64,importlib.util,os,re,html
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));sys.path.insert(0,'tools/milestone')
ar=sys.argv;sys.argv=['x'];sp=importlib.util.spec_from_file_location('m','tools/milestone/make.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from PIL import Image,ImageEnhance
from playwright.sync_api import sync_playwright
UPTO,OUT=ar[1],ar[2];E=html.escape
D=json.load(open('tools/bestxi/now.json' if os.path.exists('tools/bestxi/now.json') else 'tools/bestxi/last.json'))
CA=json.load(open('tools/records/career.json'));S=open('index.html',encoding='utf-8').read()
PER=json.loads(re.search(r'^window\.RANKP=(\[.*\]);',S,re.M).group(1))[0][1].replace(' to ',' → ')
SH={'Md Wahidur Zzaman':'Wahidur Zzaman','Abdullah AL Rafi':'Abdullah Rafi','Fa Him':'FaHim','Md Yousuf Howlader':'Yousuf Howlader','Al Vèè':'Alvee','Rakin Ahmed Zyan':'Rakin Zyan','Md Nipu Sheikh':'Nipu Sheikh','Nizamul Islam Ramim':'Nizamul Ramim'}
nm=lambda t:SH.get(t['n'],t['n'])
top=lambda f,c=lambda t:True:sorted([t for t in D if c(t)],key=lambda t:(-f(t),-t['w']))[:3]
WI=top(lambda t:t['w']);MO=top(lambda t:t['mt']);WR=top(lambda t:t['w']/t['p'],lambda t:t['p']>=100);XI=top(lambda t:t['s']);CR=top(lambda t:t['r']['pts'],lambda t:t.get('r'))
R,W,A,P,F=(x[0] for x in (WI,MO,WR,XI,CR));print('HOLDERS',[nm(t) for t in (R,W,A,P,F)])
for t in (R,W,A,P,F):
    if t['n'] not in m.PL:sys.exit('NO PHOTO, TELL ROMEL: '+t['n'])
def car(t): # official total with COBEG's All-Time box swapped for its Career box
    c=CA.get(t['n'])
    if not c or 'COBEG' not in t['c']:return None
    o=t['c']['COBEG'];assert c[0]>=o[0] and c[1]>=o[1],'career box older than the official box: read it again '+t['n']
    return (t['p']+c[0]-o[0],t['w']+c[1]-o[1]) if c[0]>o[0] else None
def per(t):
    k=list(t['c']);return f'All time → {UPTO} · '+(f'{len(k)} communities' if len(k)>4 else ', '.join(k))
def ex(t,rate=0):
    c=car(t);return '' if not c else f"With COBEG unofficial matches: {c[1]} wins in {c[0]}"+(f", {100*c[1]/c[0]:.0f}%" if rate else '')
pct=lambda t:f"{100*t['w']/t['p']:.1f}%"
rows=[(R,'Most wins',R['w'],'wins',f"{R['p']} official matches",per(R),ex(R)),
(W,'Most Man of the Match',W['mt'],'MOTM',f"{W['p']} official matches",per(W),''),
(A,'Best win rate',f"{100*A['w']/A['p']:.0f}%",'won',f"{A['w']} wins in {A['p']} matches · 100+ matches only",per(A),ex(A,1)),
(P,'Top score in WCG Best XI',f"{P['s']:.1f}",'of 100',f"{P['w']} wins in {P['p']} matches",per(P),''),
(F,'Number 1 in Club Rank',f"{F['r']['pts']:.0f}",'points',f"{F['r']['w']} wins in {F['r']['p']} matches",PER+' · club sheet','')]
def pic(n):
    q=m.PL[n];im=Image.open(q['cut']).convert('RGBA');cx,tp,chin=q['face'];k=im.width/300
    if q.get('flip'):im=im.transpose(Image.FLIP_LEFT_RIGHT)
    if q.get('levels'):
        lo,hi=q['levels'];al=im.getchannel('A');im=ImageEnhance.Color(im.convert('RGB').point(lambda v:max(0,min(255,(v-lo)*255/(hi-lo))))).enhance(q.get('col',1));im.putalpha(al)
    im=im.crop((0,int(tp*k),im.width,im.height));im,_=m.tone(im,(chin-tp)*k);b=io.BytesIO();im.save(b,'PNG');return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),cx,chin-tp
h=''
for i,(t,rec,num,un,sub,pr,xx) in enumerate(rows):
    y=236+i*204;u,cx,ch=pic(t['n']);z=88/ch;c=(cx+150)/2
    h+=f'''<div class=a style="left:36px;top:{y+22}px;width:1008px;height:168px;border-radius:18px;background:linear-gradient(100deg,#34373d,#17181b 55%,#24262a);border:1.5px solid #5b5f66;overflow:hidden"><div class=a style="right:-40px;top:-20px;width:300px;height:230px;background:linear-gradient(120deg,#a80d16,#e01b22);transform:skewX(-14deg)"></div></div>
<div class=a style="left:44px;top:{y-4}px;width:216px;height:194px;overflow:hidden;border-radius:0 0 0 17px"><img class=a src="{u}" style="left:{108-c*z:.1f}px;top:8px;width:{300*z:.1f}px;filter:drop-shadow(0 0 9px rgba(0,0,0,.6))"></div>
<div class=a style="left:278px;top:{y+(29 if xx else 36)}px;width:510px"><div style="font:800 19px/1 I;color:#ff5a55;letter-spacing:.3px">{rec}</div><div class=t style="font-size:46px;line-height:1.2;margin-top:3px">{E(nm(t))}</div><div style="font:700 18px/1.3 I;color:#fff;margin-top:1px">{sub}</div><div style="font:600 16px/1.3 I;color:#b9bdc4;margin-top:4px">{pr}</div>{f'<div style="font:700 16px/1.3 I;color:#ffd75e;margin-top:3px">{xx}</div>' if xx else ''}</div>
<div class=a style="right:44px;top:{y+40}px;width:216px;text-align:center"><div class=t style="font-size:88px;line-height:1.08">{num}</div><div style="font:800 21px/1 I;margin-top:3px">{un}</div></div>'''
pg=m.FONT+f'''<style>body{{background:radial-gradient(900px 620px at 50% 20%,#3a3d43,#0d0e10 75%);color:#fff}}</style>
<div class=a style="inset:0;background:repeating-linear-gradient(45deg,#ffffff06 0 2px,transparent 2px 9px)"></div>
<img class=a src="{m.LOGO}" style="left:34px;top:26px;height:158px">
<div class=t style="position:absolute;left:226px;top:14px;font-size:112px;line-height:1.16">Record <span style="color:#ff4a43">holders</span></div>
<div class=a style="left:230px;top:148px;font:700 25px/1.3 I;color:#d8dade">The best of WCG. Every record shows its dates.</div>{h}
<div class=a style="left:36px;right:36px;top:1262px;font:600 16.5px/1.45 I;color:#d8dade"><b style="color:#fff">COBEG:</b> big numbers use the official All-Time box. Yellow lines use the Career box (with unofficial matches).<br><b style="color:#fff">Others:</b> ECOB, EFOB, eKickHub all time. eFCOB season 2025/26. GKEC 2026. PESBD and TTSBD not counted.<br><b style="color:#fff">How we calculated it:</b> wcgefootball.com → News → tap this poster</div>'''
os.makedirs(os.path.dirname(OUT) or '.',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);g.set_content(pg,wait_until='load');g.wait_for_timeout(400);g.screenshot(path=OUT,type='jpeg',quality=91);b.close()
# ---- the explanation: [heading, text or list] ----
ORD=['COBEG','eFCOB','GKEC','ECOB','EFOB','eKickHub'];sm=lambda t,i:' + '.join(f"{k} {t['c'][k][i]}" for k in ORD if k in t['c'])
nx=lambda L,f,u='':'Next: '+', '.join(f"{nm(t)} {f(t)}{u}" for t in L[1:3])+'.'
with sync_playwright() as p: # MOTM by community, as the site itself shows it
    import subprocess,time;sv=subprocess.Popen(['python3','-m','http.server','8767'],stdout=-3,stderr=-3);time.sleep(1.5)
    b=p.chromium.launch();g=b.new_page();g.route('**/*',lambda r:r.continue_() if 'localhost:8767' in r.request.url else r.abort());g.goto('http://localhost:8767/');g.wait_for_timeout(2500)
    mt=g.evaluate("n=>moTxt(wcgPlayerBuild(n).mo)",W['n']);g.unroute_all(behavior='ignoreErrors');b.close();sv.terminate()
assert sum(int(x.rsplit(' ',1)[1]) for x in mt.split(' · '))==W['mt']
rc=car(R);uno=f" COBEG's Career box also counts unofficial matches. With them he has {rc[1]} wins in {rc[0]} matches (small line on the poster)." if rc else ''
ac=car(A);auno=f" With COBEG unofficial matches: {ac[1]} wins in {ac[0]}, {100*ac[1]/ac[0]:.1f}% (small line on the poster)." if ac else ''
fr=F['r']
HOW=[['Which dates?',f"COBEG, ECOB, EFOB and eKickHub: all time, up to {UPTO}. eFCOB: season 2025/26. GKEC: 2026. Club Rank: {PER} only."],
[f"Most wins: {nm(R)}, {R['w']}",f"We add his official wins from every community: {sm(R,1)} = {R['w']}. "+nx(WI,lambda t:t['w'])+uno],
[f"Most Man of the Match: {nm(W)}, {W['mt']}",f"We add every MOTM award: {mt.replace(' · ',' + ')} = {W['mt']}. "+nx(MO,lambda t:t['mt'])],
[f"Best win rate: {nm(A)}, {pct(A)}",f"Wins divided by matches: {A['w']} ÷ {A['p']} = {pct(A)}. A draw is not a win. Only players with 100 or more official matches can take this record, so a few lucky games are not enough. "+nx(WR,pct)+auno],
[f"Top score in Best XI: {nm(P)}, {P['s']:.1f} of 100",f"Win rate {P['q']:.1f} of 50 + wins {P['e']:.1f} of 25 + MOTM {P['m']:.1f} of 15 + communities {P['v']:.1f} of 10 = {P['s']:.1f}. Here a draw counts as half a win (ECOB does not show draws), and the win rate part is adjusted so a few lucky games are not enough. "+nx(XI,lambda t:f"{t['s']:.1f}")],
[f"Number 1 in Club Rank: {nm(F)}, {fr['pts']:.2f} points",f"The points come from our club sheet (Player Performance Database). In {PER} he played {fr['p']} matches: {fr['w']} wins, {fr['d']} draws, {fr['l']} losses. "+nx(CR,lambda t:f"{t['r']['pts']:.2f}")],
['Why is the big number lower than my COBEG Career number?',"COBEG shows two boxes. All-Time has official matches. Career has the same matches plus unofficial ones. We never add the two boxes together, because that would count the same match twice. Records use official matches so it is fair for everyone."],
['Not counted',"PESBD and TTSBD, because we can't read full player stats there."]]
BN=[['কোন সময়ের হিসাব?',f"COBEG, ECOB, EFOB, eKickHub: শুরু থেকে {UPTO} পর্যন্ত। eFCOB: ২০২৫/২৬ সিজন। GKEC: ২০২৬। Club Rank: শুধু {PER}।"],
[f"সবচেয়ে বেশি জয়: {nm(R)}, {R['w']}",f"সব কমিউনিটির অফিসিয়াল জয় যোগ করা হয়েছে: {sm(R,1)} = {R['w']}।"+(f" COBEG-এর আনঅফিসিয়াল ম্যাচসহ {rc[0]} ম্যাচে {rc[1]} জয় (পোস্টারের ছোট লাইন)।" if rc else '')],
[f"সবচেয়ে বেশি MOTM: {nm(W)}, {W['mt']}",f"সব MOTM যোগ করা হয়েছে: {mt.replace(' · ',' + ')} = {W['mt']}।"],
[f"সেরা জয়ের হার: {nm(A)}, {pct(A)}",f"জয় ÷ ম্যাচ: {A['w']} ÷ {A['p']} = {pct(A)}। ড্র জয় হিসেবে ধরা হয় না। কমপক্ষে ১০০টি অফিসিয়াল ম্যাচ খেলতে হবে।"],
[f"Best XI-এ সর্বোচ্চ স্কোর: {nm(P)}, {P['s']:.1f}",f"১০০-এর মধ্যে: জয়ের হার {P['q']:.1f}/50 + জয় {P['e']:.1f}/25 + MOTM {P['m']:.1f}/15 + কমিউনিটি {P['v']:.1f}/10।"],
[f"Club Rank-এ ১ নম্বর: {nm(F)}, {fr['pts']:.2f}",f"আমাদের ক্লাব শিটের পয়েন্ট। {PER}: {fr['p']} ম্যাচ, {fr['w']} জয়, {fr['d']} ড্র, {fr['l']} হার।"],
['আমার COBEG Career সংখ্যা বেশি কেন?',"COBEG-এ দুটি বক্স আছে। All-Time মানে অফিসিয়াল ম্যাচ। Career মানে সেই একই ম্যাচের সঙ্গে আনঅফিসিয়াল ম্যাচও। দুটি যোগ করলে একই ম্যাচ দুইবার গোনা হবে, তাই যোগ করা হয় না। রেকর্ডে শুধু অফিসিয়াল ম্যাচ ধরা হয়।"]]
for t in (R,A):assert sum(c[1] for c in t['c'].values())==t['w'] and sum(c[0] for c in t['c'].values())==t['p']
json.dump(HOW,open('/tmp/how.json','w'),ensure_ascii=False,indent=1);print(json.dumps(HOW,ensure_ascii=False,indent=1))
if '--publish' in ar:
    s=S;mm=re.search(r'^const N=(\[.*?\]);$',s,re.M);N=[x for x in json.loads(mm.group(1)) if x[0]!=OUT];old=[x for x in N if x[3]=='Records']
    if len(old)>=3:N.remove(old[-1])
    alt=f"WCG Record Holders up to {UPTO}: "+', '.join(f"{nm(t)} {r.lower()} {n}" for t,r,n,*_ in rows)
    N.insert(0,[OUT,alt,UPTO,'Records','WCG Record Holders',f"{nm(R)} has the most wins ({R['w']}). {nm(W)} has the most MOTM awards ({W['mt']}). {nm(A)} has the best win rate ({100*A['w']/A['p']:.0f}%). {nm(P)} has the top Best XI score ({P['s']:.1f}). {nm(F)} is number 1 in Club Rank."])
    s=s[:mm.start(1)]+json.dumps(N,ensure_ascii=False)+s[mm.end(1):]
    keep={x[0] for x in N};hm=re.search(r'/\*HOW-START\*/window\.NHOW=(.*?);/\*HOW-END\*/',s);H={k:v for k,v in json.loads(hm.group(1)).items() if k in keep};H[OUT]={'en':HOW,'bn':BN}
    s=s[:hm.start(1)]+json.dumps(H,ensure_ascii=False)+s[hm.end(1):]
    sl=f'<!--REC-SLIDE--><a class="fsl" href="#news" data-more="See all news" data-poster="{OUT}"><img decoding="async" src="{OUT}" alt="{E(alt)}" style="object-position:50% 40%"><div class="fcap"><span class="kick">Record Holders</span><h1>{E(nm(R))}: {R["w"]} wins for WCG</h1><span class="dt">Up to {UPTO} · tap to see how we calculated it</span></div></a><!--/REC-SLIDE-->'
    s,n=re.subn(r'<!--REC-SLIDE-->.*?<!--/REC-SLIDE-->',lambda _:sl,s,count=1,flags=re.S)
    if not n:s=s.replace('<!--/BESTXI-SLIDE-->','<!--/BESTXI-SLIDE-->\n'+sl,1)
    open('index.html','w',encoding='utf-8').write(s);print('published')
