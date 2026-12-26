"""WCG Best XI + 7 subs, green pitch (Romel, 25 Dec 2026). python3 tools/bestxi/points.py, then
  python3 tools/bestxi/make.py "December 2026" bestxi/2026-12.jpg [--publish]"""
import sys,json,io,base64,os,html,importlib.util
from PIL import Image,ImageFilter,ImageEnhance
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));sys.path.insert(0,'tools/milestone')
a=sys.argv;sys.argv=['x'];sp=importlib.util.spec_from_file_location('m','tools/milestone/make.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
import re
m.PL.setdefault('Redoan Al Aziz Rafy',{'cut':'tools/stars/cut/redoanalazizrafy.webp','face':[150,0,150]})
ALL=json.load(open('tools/bestxi/now.json'));NOPIC=[z['n'] for z in ALL[:18] if z['n'] not in m.PL];print('NO PHOTO, TELL ROMEL:',NOPIC);ALL=[z for z in ALL if z['n'] in m.PL];Z=ALL[:11];SUB=ALL[11:18];print('SUBS',[(z['n'],round(z['s'],1),z['w'],z['mt']) for z in SUB])
SH={'Md. Raju':'Md. Raju','Md Yousuf Howlader':'Yousuf Howlader','Md Wahidur Zzaman':'Wahidur Zzaman','Abdullah AL Rafi':'Abdullah Rafi','Md Nipu Sheikh':'Nipu Sheikh','S M Taj Ahmed':'S M Taj Ahmed'}
SH.update({'Al Vèè':'Alvee','Rakin Ahmed Zyan':'Rakin Zyan','Nizamul Islam Ramim':'Nizamul Ramim','Fa Him':'FaHim'});MAP={z['n']:(z['n'],SH.get(z['n'],z['n'])) for z in ALL[:18]}
IX=m.IDX;gfs={}
for z in Z: # goals a game: COBEG + eFCOB + EFOB (the communities that show goals)
    P=gl=0;c=m.CB[z['n']];P+=c[2];gl+=c[4]
    if z.get('ef'):P+=z['ef'][0];gl+=z['ef'][1]
    if z.get('eb'):P+=z['eb'][0];gl+=z['eb'][1]
    gfs[z['n']]=gl/P
T=[dict(n=z['n'],pts=z['s'],p=z['p'],w=z['w'],gf=gfs[z['n']],ga=z['r']['ga']/z['r']['p'],mt=z['mt'],k=len(z['c'])) for z in Z]
F=sorted(T,key=lambda x:-x['gf'])[:3];rest=[x for x in T if x not in F];rest.sort(key=lambda x:x['ga']);G=rest[:1];D=rest[1:5];M=rest[5:]
order=lambda L:sorted(L,key=lambda x:-x['pts'])
f=order(F);F=[f[1],f[0],f[2]];q=order(M);M=[q[1],q[0],q[2]];d=order(D);D=[d[2],d[0],d[1],d[3]]
for k,L in(('FWD',F),('MID',M),('DEF',D),('GK',G)):print(k,[(x['n'],x['pts'],round(x['gf'],2),round(x['ga'],2)) for x in L])
def pic(n):
    c=MAP[n][0]
    if not c:return None
    P=m.PL[c];im=Image.open(P['cut']).convert('RGBA');cx,top,chin=P['face'];k=im.width/300
    if P.get('flip'):im=im.transpose(Image.FLIP_LEFT_RIGHT)
    if P.get('levels'):
        lo,hi=P['levels'];al=im.getchannel('A');im=ImageEnhance.Color(im.convert('RGB').point(lambda v:max(0,min(255,(v-lo)*255/(hi-lo))))).enhance(P.get('col',1));im.putalpha(al)
    im=im.crop((0,int(top*k),im.width,im.height));im,_=m.tone(im,(chin-top)*k);b=io.BytesIO();im.save(b,'PNG');return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),cx,chin-top,im.height/k
def man(x,X,Y,role,st,hd):
    # X centre, Y = top of head, hd = head height
    r=pic(x['n']);star=x is top
    if r:
        u,cx,ch,H=r;z=hd/ch;h=min(hd*1.95,H*z);c=(cx+150)/2
        fig=f'<div class=a style="left:{X-125}px;top:{Y-14}px;width:250px;height:{h+14:.0f}px;overflow:hidden;-webkit-mask:linear-gradient(#000 82%,transparent)"><img class=a src="{u}" style="left:{125-c*z:.1f}px;top:14px;width:{300*z:.1f}px;filter:drop-shadow(0 0 7px rgba(0,0,0,.45))"></div>'
    else:
        h=hd*1.95;q=hd*1.62;fig=f'<img class=a src="{m.b64("p/41.webp","image/webp")}" style="left:{X-q/2:.0f}px;top:{Y+8:.0f}px;width:{q:.0f}px;height:{q:.0f}px;border-radius:50%;object-fit:cover;border:5px solid #fff;box-shadow:0 6px 16px rgba(0,0,0,.45)">'
    val=x['w'];lab=f"wins · {x['w']/x['p']*100:.0f}% · {x['mt']} MOTM"
    w=214;py=Y+hd*1.95-22
    return fig+f'''<div class=a style="left:{X-w/2}px;top:{py:.0f}px;width:{w}px;border-radius:12px;overflow:hidden;box-shadow:0 8px 18px rgba(0,0,0,.42);text-align:center"><div class=t style="background:{'linear-gradient(100deg,#c98a12,#ffd75e 50%,#c98a12);color:#1a1a1d' if star else st['plate']};height:40px;display:grid;place-items:center"><span class=fit data-w={w-18} style="font-size:26px;letter-spacing:.6px">{'★ ' if star else ''}{html.escape(MAP[x['n']][1])}</span></div><div style="background:#fff;color:#16161a;font:800 14.5px/25px I"><b style="color:#D71920">{val}</b> {lab}</div></div>
<div class="a t" style="left:{min(X+58,982)}px;top:{Y+hd*.55:.0f}px;background:#16161a;color:#fff;border:2.5px solid #fff;border-radius:9px;font-size:21px;line-height:1;padding:5px 9px 6px;box-shadow:0 4px 10px rgba(0,0,0,.4)">{x['pts']:.1f}<span style="font:800 10px I;margin-left:3px">PTS</span></div>'''
top=max(T,key=lambda x:x['pts'])
def pitch(st):
    # perspective pitch drawn as SVG
    A,B,C,E=(150,226),(930,226),(1116,1092),(-36,1092)
    def P(u,v):
        k=.63;vv=v/(v+(1-v)/k) if 0 else v # rows stay evenly spaced so nobody overlaps
        l=A[0]+(E[0]-A[0])*vv;r=B[0]+(C[0]-B[0])*vv;return l+(r-l)*u,A[1]+(E[1]-A[1])*vv
    poly=lambda L:' '.join(f'{x:.1f},{y:.1f}' for x,y in(P(*q) for q in L))
    o=''.join(f'<polygon points="{poly([(0,i/10),(1,i/10),(1,(i+1)/10),(0,(i+1)/10)])}" fill="{st["g"][i%2]}"/>' for i in range(10))
    import math
    ln=lambda L,c=0:f'<poly{"gon" if c else "line"} points="{poly(L)}" fill="none" stroke="#fff" stroke-opacity=".62" stroke-width="4"/>'
    o+=ln([(.025,.012),(.975,.012),(.975,.988),(.025,.988)],1)+ln([(.025,.5),(.975,.5)])+ln([(.5+.15*math.cos(t/30*math.pi),.5+.1*math.sin(t/30*math.pi)) for t in range(61)])
    for f in(0,1):
        y=lambda v:v if not f else 1-v
        o+=ln([(.24,y(.012)),(.24,y(.15)),(.76,y(.15)),(.76,y(.012))])+ln([(.37,y(.012)),(.37,y(.062)),(.63,y(.062)),(.63,y(.012))])
    return f'<svg class=a width=1080 height=1350 style="left:0;top:0">{o}</svg>'
ARG=[x for x in a[1:] if not x.startswith('--')];MONTH,OUT=ARG;import datetime;UPTO=datetime.date.today().strftime('%-d %b %Y') # the numbers are all-time totals, so say up to when
TALL=1768 # poster height: team 1300 + the explanation panel
ST={'A red':dict(bg='#fff',ink='#16161a',g=('#b3121a','#c51821'),plate='#16161a;color:#fff',hl='#D71920'),'B green':dict(bg='linear-gradient(180deg,#1a0305,#5a090e 30%,#120204)',ink='#fff',g=('#17703a','#1d8145'),plate='linear-gradient(100deg,#8d0810,#D71920);color:#fff',hl='#ff4a43')}
def explain():
    """everything a player could ask (Romel, 26 Dec 2026: "explain everything in poster, i dont want any one ask questions")"""
    n=datetime.date.today();nx=(n.replace(day=1)+datetime.timedelta(days=32)).replace(day=28).strftime('%-d %B %Y')
    mw=max(z['w'] for z in ALL);mm=max(z['mt'] for z in ALL)
    row=lambda a,b:f'<div style="display:flex;gap:10px;padding:5px 0;border-top:1px solid #3a3b42"><b style="width:92px;flex:none">{a}</b><span style="color:#d5d6da">{b}</span></div>'
    first=f"each player's first match → {UPTO}"
    pt=lambda v,t,d:f'<div style="display:flex;gap:12px;margin-top:9px;align-items:flex-start"><div class=t style="width:52px;flex:none;background:#D71920;color:#fff;border-radius:8px;text-align:center;font-size:25px;line-height:38px">{v}</div><div style="line-height:1.27"><b style="font-size:17px">{t}</b><br><span style="color:#d5d6da">{d}</span></div></div>'
    qa=lambda q,a_:f'<div style="width:492px"><span class=q>{q}</span><span style="color:#e4e5e8">{a_}</span></div>'
    hd=lambda t:f'<div class=t style="font-size:25px;line-height:1.3;letter-spacing:.8px;margin-bottom:5px">{t}</div>'
    return f'''<div class=a style="left:0;right:0;top:1301px;bottom:0;background:#1d1e22;border-top:5px solid #D71920;color:#fff;font:600 15.5px/1.3 I">
<div class=a style="left:36px;top:13px;width:492px">{hd('From when to when?')}{row('COBEG',first)}{row('ECOB',first)}{row('EFOB',first)}{row('eKickHub',first)}{row('eFCOB',f'season 2025/26 → {UPTO}')}{row('GKEC',f'2026 ranking → {UPTO}')}</div>
<div class=a style="left:552px;top:13px;width:492px">{hd('Points out of 100')}{pt(50,'Win rate','A draw is half a win. A few matches are not enough.')}{pt(25,'Number of wins',f'More wins, more points. Most in the club: {mw}.')}{pt(15,'Man of the Match awards',f'More MOTM, more points. Most in the club: {mm}.')}{pt(10,'Communities played','All 6 = 10 points. You need 5 matches in each.')}</div>
<div class=a style="left:36px;top:253px;width:1008px;display:flex;flex-wrap:wrap;gap:9px 24px;border-top:2px solid #D71920;padding-top:11px;font-size:15px;line-height:1.28">
{qa('I have more wins. Why am I on the bench?','Win rate counts double. 230 wins at 60% can beat 300 at 50%.')}{qa('What are the numbers under each name?','All wins, how many % of matches were won, and MOTM awards.')}
{qa('Is this my real position?','No. Best scorers are in front, best defenders at the back.')}{qa('What is not counted?','PESBD, TTSBD and later matches. A clear photo is also needed.')}
{qa('When is the next one?',f'{nx}. Play and win more, and you can come in.')}{qa('Is your number wrong?','Send Romel a screenshot from the community and we will check it.')}</div></div>'''
def page(k):
    st=ST[k];lite=k[0]=='A'
    WMK=''.join(f'<img class=a src="{m.WM}" style="left:{x*300-165+(y%2)*150}px;top:{y*262-50}px;width:196px;opacity:{.6 if lite else 0};transform:rotate(-14deg)">' for y in range(0,5) for x in range(0,5))
    rows=[('FWD',F,[240,540,840],[256,236,256],82),('MID',M,[225,540,855],[463,447,463],82),('DEF',D,[140,405,675,940],[668,680,680,668],82),('GK',G,[540],[884],82)]
    who=''.join(man(x,X,Y,r,st,hd) for r,L,XS,YS,hd in rows for x,X,Y in zip(L,XS,YS))
    side=''.join(f'<div class="a t" style="left:14px;top:{y}px;transform:rotate(-90deg);transform-origin:0 100%;color:#fff;opacity:0;font-size:22px">{t}</div>' for t,y in(('',0),))
    bench=''
    for i,z in enumerate(SUB):
        X=87+i*151;u,cx,ch,H=pic(z['n']);q=60/ch;c=(cx+150)/2
        bench+=f'''<div class=a style="left:{X-68}px;top:1140px;width:136px;height:104px;border-radius:12px 12px 0 0;overflow:hidden;background:linear-gradient(160deg,#3a3b42,#1d1d22)"><img class=a src="{u}" style="left:{68-c*q:.1f}px;top:9px;width:{300*q:.1f}px"></div><div class=a style="left:{X-68}px;top:1244px;width:136px;text-align:center;border-radius:0 0 12px 12px;overflow:hidden"><div class=t style="background:#D71920;color:#fff;height:29px;display:grid;place-items:center"><span class=fit data-w=124 style="font-size:19px">{html.escape(MAP[z['n']][1])}</span></div><div style="background:#fff;color:#16161a;font:800 12px/20px I"><b style="color:#D71920">{z['w']}</b> wins · {z['mt']} MOTM</div></div><div class="a t" style="left:{X+26}px;top:1132px;background:#ffd75e;color:#16161a;border-radius:7px;font-size:16px;line-height:1;padding:4px 7px 5px">{z['s']:.1f}</div>'''
    return m.FONT+f'''<style>body{{background:{st['bg']};color:{st['ink']};height:{TALL}px!important;position:relative;overflow:hidden}}.q{{color:#ffd75e;font:800 17px/1.25 I;display:block;margin-bottom:1px}}</style>{WMK}
{m.slab('800px 0,1080px 0,1080px 200px','linear-gradient(200deg,#f0232c,#a80d16)') if lite else ''}{m.slab('768px 0,784px 0,1080px 211px,1080px 222px','#16161a') if lite else ''}
<div style="position:absolute;inset:0;filter:drop-shadow(0 -4px 22px rgba(60,0,6,.4))">{pitch(st)}</div><div class=a style="left:0;right:0;top:226px;bottom:0;background:radial-gradient(560px 620px at 50% 42%,rgba(255,255,255,.2),transparent 75%),linear-gradient(transparent 70%,rgba(20,0,4,.62))"></div>
<img class=a src="{m.LOGO}" style="left:30px;top:26px;height:150px">
<div class="a t" style="left:212px;top:18px;font-size:112px;line-height:1.16;letter-spacing:1px">WCG <span style="color:{st['hl']}">Best XI</span></div>
<div class=a style="left:216px;top:150px;font:800 25px I;color:{'#4b4e56' if lite else '#f3c9cb'}">Career totals, 6 communities · up to {UPTO}</div>
<div class="a t" style="right:32px;top:26px;text-align:right;color:#fff;font-size:30px;line-height:1.25">4-3-3<br><span style="font-size:21px">{sum(x['w'] for x in T):,} wins</span></div>
{who}<div class=a style="right:34px;top:962px;width:300px;text-align:right;color:#fff;font:700 14.5px/1.42 I;text-shadow:0 2px 6px rgba(0,0,0,.6)"><b style="font-size:17px;color:#ffd75e">★ Captain: {MAP[top['n']][1]}</b><br>{top['w']} wins in {top['p']} matches<br>{top['mt']} MOTM awards in {top['k']} communities</div>
<div class=a style="left:0;right:0;top:1092px;bottom:0;background:#141416;border-top:5px solid #D71920"></div><div class="a t" style="left:0;right:0;top:1099px;text-align:center;color:#fff;font-size:24px;letter-spacing:4px;line-height:32px">Substitutes</div>{bench}{explain()}<div class=a style="left:36px;right:36px;bottom:13px;display:flex;justify-content:space-between;font:700 18px I;color:#fff"><span>WCG eFootball Club</span><span>wcgefootball.com</span></div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':TALL},device_scale_factor=2);k='B green'
    g.set_content(page(k),wait_until='load');g.wait_for_timeout(400);g.evaluate("document.querySelectorAll('.fit').forEach(x=>{let z=parseFloat(getComputedStyle(x).fontSize);while(z>10&&x.offsetWidth>+x.dataset.w){z-=.5;x.style.fontSize=z+'px'}})")
    os.makedirs(os.path.dirname(OUT),exist_ok=True);g.screenshot(path=OUT,type='jpeg',quality=90);b.close()
print('saved',OUT)
if '--publish' in a:
    s=open('index.html',encoding='utf-8').read();mm=re.search(r'^const N=(\[.*?\]);$',s,re.M);N=[x for x in json.loads(mm.group(1)) if x[0]!=OUT]
    old=[x for x in N if x[3]=='Best XI']
    if len(old)>=3:N.remove(old[-1])
    nm=lambda z:MAP[z['n']][1];c=Z[0];alt=f"WCG Best XI, {MONTH}: "+', '.join(nm(z) for z in Z)+'. Subs: '+', '.join(nm(z) for z in SUB)
    N.insert(0,[OUT,alt,MONTH,'Best XI',f'WCG Best XI: {MONTH}',f"Our best team from COBEG, eFCOB, GKEC, ECOB, EFOB and eKickHub together. It uses career totals up to {UPTO}, not one month. Captain: {nm(c)}, {c['w']} wins and {c['mt']} MOTM awards. On the bench: "+', '.join(nm(z) for z in SUB)+'. Points out of 100: win rate 50, wins 25, MOTM 15, number of communities 10.'])
    s=s[:mm.start(1)]+json.dumps(N,ensure_ascii=False)+s[mm.end(1):]
    sl=f'<!--BESTXI-SLIDE--><a class="fsl on" href="#news" data-more="See all news" data-poster="{OUT}"><img fetchpriority="high" decoding="async" src="{OUT}" alt="{html.escape(alt)}" style="object-position:50% 40%"><div class="fcap"><span class="kick">WCG Best XI</span><h1>{html.escape(nm(c))} leads our best team</h1><span class="dt">Career stats up to {UPTO} · tap to see the full squad</span></div></a><!--/BESTXI-SLIDE-->'
    s,n=re.subn(r'<!--BESTXI-SLIDE-->.*?<!--/BESTXI-SLIDE-->',lambda _:sl,s,count=1,flags=re.S)
    if not n:s=s.replace('<!--MILE-SLIDE-->',sl+'\n<!--MILE-SLIDE-->',1)
    open('index.html','w',encoding='utf-8').write(s);x=s[s.find('id="fCar"'):];x=x[:x.find('</section>')];print('published; home slider slides:',x.count('class="fsl'))
    os.replace('tools/bestxi/now.json','tools/bestxi/last.json')
