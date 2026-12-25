"""WCG win milestone posters (design K, Romel's choice 25 Dec 2026): one per player, for the highest COBEG milestone he has reached
(50/100/150/200/250/300...). White, WCG logos behind, stat boxes, medal, "Road to N wins". Numbers come from CBALL in index.html.
  python3 tools/milestone/make.py                 all players in players.json whose milestone poster does not exist yet
  python3 tools/milestone/make.py --all           make all again
  python3 tools/milestone/make.py "Md. Raju"      only this player
  add --publish to write window.MILEP in index.html (player profiles, website and app). See README.md. Needs no local server."""
import re,json,sys,os,io,base64,html,unicodedata,datetime
import cv2,numpy as np
from PIL import Image,ImageFilter,ImageEnhance
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));os.chdir(R)
D='tools/milestone/';PL=json.load(open(D+'players.json',encoding='utf-8'));IDX=open('index.html',encoding='utf-8').read()
CB={c[0]:c for c in json.loads(re.search(r'const CBALL=window\.CBALL=(\[.*?\]);?\s*/\*CBALL-END',IDX,re.S).group(1).rstrip(';'))}
WHEN=re.search(r'WCG squad, (\d+ \w+ \d{4})',IDX).group(1)
b64=lambda f,m:f'data:{m};base64,'+base64.b64encode(open(f,'rb').read()).decode()
def tone(im,chin,cr=0):
    """natural face: soft highlights, no colour cast. Changes light and colour only, never the face."""
    a=np.array(im);y=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2YCrCb).astype(np.float32);L,Cr,Cb=y[...,0],y[...,1],y[...,2]
    sk=((Cr>134)&(Cb<130)&(L>45)&(a[...,3]>60)).astype(np.uint8)*255;sk[int(chin*1.4):]=0;W=a.shape[1]
    q=max(9,int(W*.05)|1);sk=cv2.morphologyEx(sk,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(q,q)));m=cv2.GaussianBlur(sk,(0,0),W/200)/255.
    v=sk>200
    if v.sum()<500:return im,None
    p50,p90=np.percentile(L[v],(50,90));mc=np.median(Cr[v]);mb=np.median(Cb[v])
    k=118;st=np.clip((190-k)/max(p90-k,1),.72,1);L2=np.where(L>k,k+(L-k)*st,L)
    hi=np.clip((L-180)/70,0,1)*.3;Cr2=Cr*(1-hi)+min(mc,152)*hi;Cb2=Cb*(1-hi)+mb*hi
    lim=154 if not cr else cr
    if mc>lim:f=(lim-128)/(mc-128);Cr2=128+(Cr2-128)*f
    if mb<106:Cb2=128+(Cb2-128)*(22/(128-mb))
    o=np.dstack([L*(1-m)+L2*m,Cr*(1-m)+Cr2*m,Cb*(1-m)+Cb2*m]).clip(0,255).astype(np.uint8)
    return Image.fromarray(np.dstack([cv2.cvtColor(o,cv2.COLOR_YCrCb2RGB),a[...,3]]),'RGBA'),(round(p50),round(p90),round(mc),round(mb),round(float(st),2))
FONT=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:A;src:url({b64(D+"fonts/Anton-Regular.ttf","font/ttf")})}}@font-face{{font-family:I;src:url({b64("tools/potw/inter-wght-normal.ttf.woff2","font/woff2")});font-weight:100 900}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I;background:linear-gradient(180deg,#fff,#fff 55%,#f3f4f6);color:#16161a}}.a{{position:absolute}}.t{{font-family:A;font-weight:400;text-transform:uppercase;white-space:nowrap}}</style>'''
LOGO=b64('tools/potw/wlogo.png','image/png');WM=b64(D+'watermark.webp','image/webp')
METAL={50:('#ffe2c7','#d08a4e','#8f4f1f','#f3c49a','#b06a30','bronze'),100:('#ffffff','#c9ced6','#868d98','#eef1f5','#9aa1ab','silver')}
def medal(M):
    a,b,c,d,ln,_=METAL.get(M,('#fff1b8','#f5c542','#c98a12','#ffe28a','#e0ab2a','gold'))
    r=''.join(f'<path d="M100 14 L106 26 L94 26Z" transform="rotate({x} 100 100)" fill="{c}"/>' for x in range(0,360,12))
    return f'<svg width="172" height="186" viewBox="0 0 200 216" style="display:block"><defs><linearGradient id="go" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".35" stop-color="{b}"/><stop offset=".65" stop-color="{c}"/><stop offset="1" stop-color="{d}"/></linearGradient></defs><path d="M62 130 L44 212 L76 196 L96 214 L104 140Z" fill="#b20f18"/><path d="M138 130 L156 212 L124 196 L104 214 L96 140Z" fill="#D71920"/>{r}<circle cx="100" cy="100" r="78" fill="url(#go)"/><circle cx="100" cy="100" r="64" fill="#fff"/><circle cx="100" cy="100" r="59" fill="none" stroke="{ln}" stroke-width="2.5"/><text x="100" y="112" text-anchor="middle" font-family="A" font-size="54" fill="#D71920">{M}</text><text x="100" y="136" text-anchor="middle" font-family="A" font-size="19" letter-spacing="3" fill="#1a1a1d">CLUB</text><text x="100" y="62" text-anchor="middle" font-size="17" fill="{ln}">★ ★ ★</text></svg>'
def road(M,w):
    L=list(range(50,max(300,M+50)+1,50));s=100/(len(L)-1);c=METAL.get(M,('','#ffd75e','#c98a12'));h=''
    for n,v in enumerate(L):
        cur=v==M;nx=v>M;r=46 if cur else 26
        st='background:#fff;border:4px solid #c9cbd0' if nx else (f'background:linear-gradient(135deg,{c[1]},{c[2]});border:4px solid #fff;box-shadow:0 0 0 3px {c[2]}' if cur else 'background:#D71920;border:4px solid #fff;box-shadow:0 0 0 2px #D71920')
        h+=f'<div class=a style="left:{n*s}%;top:0;transform:translate(-50%,-50%);width:{r}px;height:{r}px;border-radius:50%;{st};display:grid;place-items:center;color:#fff;font-size:22px">{"★" if cur else ""}</div><div class="a t" style="left:{n*s}%;top:22px;transform:translateX(-50%);font-size:{27 if cur else 22}px;color:{"#8f939b" if nx else "#D71920" if cur else "#1a1a1d"}">{v}</div>'
    p=(M/50-1+(w-M)/50)*s
    return f'<div class=a style="left:0;right:0;top:-4px;height:8px;border-radius:9px;background:#dfe0e4"></div><div class=a style="left:0;width:{p}%;top:-4px;height:8px;border-radius:9px;background:#D71920"></div>'+h
def ring(p,txt):
    C=2*3.14159*60
    return f'<svg width="176" height="162" viewBox="0 0 176 162" style="display:block;margin:4px auto 0"><defs><linearGradient id="r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5a48"/><stop offset="1" stop-color="#a80d16"/></linearGradient></defs><circle cx="88" cy="80" r="60" fill="none" stroke="#ecedf0" stroke-width="17"/><circle cx="88" cy="80" r="60" fill="none" stroke="url(#r)" stroke-width="17" stroke-linecap="round" stroke-dasharray="{C*p} {C}" transform="rotate(-90 88 80)"/><text x="88" y="92" text-anchor="middle" font-family="A" font-size="32" fill="#16161a">{txt}</text></svg>'
def card(css,h,label,body,w=212):return f'<div class=a style="{css};width:{w}px;height:{h}px;z-index:6;background:#fff;border-radius:16px;box-shadow:0 0 0 1.5px #e6e7ea,0 14px 30px rgba(30,20,25,.16);overflow:hidden;text-align:center;padding-top:13px"><div class=a style="left:0;right:0;top:0;height:6px;background:linear-gradient(90deg,#D71920,#ff5a48)"></div><div style="font:800 17px/1.3 I;letter-spacing:.8px;text-transform:uppercase;color:#7b7f88;white-space:nowrap">{label}</div>{body}</div>'
big=lambda v:f'<div class=t style="font-size:66px;line-height:1.14">{v}</div>'
slab=lambda pts,c:f'<div class=a style="inset:0;background:{c};clip-path:polygon({pts})"></div>'
def poster(name,P):
    c=CB[name];pl,w,g=c[2],c[3],c[4];M=w//50*50;nx=M+50
    im=Image.open(P['cut']).convert('RGBA');cx,top,chin=P['face'];f=im.width/300
    if P.get('flip'):im=im.transpose(Image.FLIP_LEFT_RIGHT)
    if P.get('levels'): # faded photo: normal black and white points again
        lo,hi=P['levels'];al=im.getchannel('A');im=im.convert('RGB').point(lambda v:max(0,min(255,(v-lo)*255/(hi-lo)))) ;im=ImageEnhance.Color(im).enhance(P.get('col',1));im.putalpha(al)
    im=im.crop((0,int(top*f),im.width,im.height));H=im.height/f;chin-=top
    im,info=tone(im,chin*f,P.get('cr',0));print(f'{name}: {M} wins | light {info}')
    k=min(4,1500/im.width);
    if k>1:a=im.getchannel('A').resize((int(im.width*k),int(im.height*k)),Image.LANCZOS);im=im.convert('RGB').resize(a.size,Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,45,2));im.putalpha(a)
    bio=io.BytesIO();im.save(bio,'PNG');pic='data:image/png;base64,'+base64.b64encode(bio.getvalue()).decode()
    bust=P.get('bust',False);sd='#a80d16,#f0232c'
    WMK='<div class=a style="inset:0;overflow:hidden">'+''.join(f'<img class=a src="{WM}" style="left:{x*300-165+(y%2)*150}px;top:{y*262-50}px;width:196px;opacity:.68;transform:rotate(-14deg)">' for y in range(-1,5) for x in range(0,6))+'<div class=a style="left:-120px;top:-130px;width:460px;height:430px;background:radial-gradient(closest-side,#fff 58%,transparent)"></div></div>'
    gpg=f'{g/pl:.2f}';wp=float(c[5].strip('%'));wl='Wins' if w==M else 'Wins now'
    if not bust:
        ty=P.get('top',214);need=(1098-ty)/H;s=max(278/chin,need);s=P.get('s',s);by=1052
        px=541-cx*s+P.get('dx',0)
        boxes=''.join(card(f'left:26px;top:{y}px',126,l,big(v)) for y,l,v in((500,'Matches played',pl),(640,wl,w),(780,'Goals',f'{g:,}'),(920,'Goals per game',gpg)))+card('right:26px;top:500px',206,'Win rate',ring(wp/100,c[5]))+card('right:26px;top:720px',126,'COBEG rank',big(c[6]))+f'<div class=a style="right:46px;top:858px;z-index:6;filter:drop-shadow(0 12px 14px rgba(60,30,0,.3))">{medal(M)}</div>'
        low=slab('0 700px,0 1080px,300px 1080px',f'linear-gradient(20deg,{sd})')+slab('0 660px,0 683px,318px 1080px,336px 1080px','#16161a')+slab('0 640px,0 646px,349px 1080px,354px 1080px','#D71920')
    else: # pictures that stop at the chest: the name band sits higher and the boxes go in a row under it
        by=846;ty=P.get('top',214);s=P.get('s',max(2.15,(by+46-ty)/H));px=540-150*s+P.get('dx',0)
        W5=192;boxes=''.join(card(f'left:{26+i*209}px;top:1040px',130,l,big(v),W5).replace('font:800 17px','font:800 15.5px') for i,(l,v) in enumerate((('Played',pl),(wl,w),('Goals',f'{g:,}'),('Goals / game',gpg),('COBEG rank',c[6]))))+card('right:26px;top:588px',250,'Win rate','<div style="height:18px"></div>'+ring(wp/100,c[5]))+card('left:26px;top:588px',250,'Milestone',f'<div style="margin:6px 0 0 20px">{medal(M)}</div>')
        low=slab('0 560px,0 880px,250px 880px',f'linear-gradient(20deg,{sd})')+slab('0 522px,0 545px,268px 880px,286px 880px','#16161a')+slab('0 502px,0 508px,298px 880px,303px 880px','#D71920')
    nm=html.escape(P.get('show',name))
    return M,FONT+f'''<svg class=a width=1080 height=1350 style="left:0;top:0"><defs><pattern id=ln width=26 height=26 patternUnits=userSpaceOnUse patternTransform="rotate(32)"><rect width=1.5 height=26 fill="#16161a" opacity=".055"/></pattern></defs><rect width=1080 height=1350 fill="url(#ln)"/></svg>{WMK}
{slab('760px 0,1080px 0,1080px 250px','linear-gradient(200deg,#f0232c,#a80d16)')}{slab('716px 0,738px 0,1080px 267px,1080px 284px','#16161a')}{slab('690px 0,697px 0,1080px 299px,1080px 305px','#D71920')}{low}
<div class=a style="inset:0;background:radial-gradient(420px 520px at 50% 50%,rgba(215,25,32,.13),transparent 75%)"></div>
<div class=a id=num style="left:160px;top:84px;transform-origin:0 0;filter:drop-shadow(0 16px 16px rgba(60,10,14,.3))"><span class=t style="display:inline-block;font-size:400px;line-height:1;letter-spacing:6px;background:linear-gradient(180deg,#f0232c 10%,#cf1019 55%,#8d0810);-webkit-background-clip:text;color:transparent">{M}</span></div>
<img class=a src="{pic}" style="left:{px:.0f}px;top:{ty}px;width:{300*s:.0f}px;z-index:3;filter:drop-shadow(0 10px 24px rgba(30,10,14,.38))">
<img class=a src="{LOGO}" style="left:30px;top:26px;height:118px;z-index:7"><div class="a t" style="right:34px;top:34px;font-size:30px;letter-spacing:1.5px;color:#fff;z-index:7;text-align:right;line-height:1.25">COBEG<br>all time</div>
<div class="a t" style="right:54px;top:376px;font-size:78px;line-height:1;letter-spacing:2px;transform:skewX(-12deg);z-index:6;color:#fff;background:#16161a;padding:8px 24px 12px;border-radius:8px;box-shadow:0 12px 22px rgba(30,10,14,.3)">Wins</div>{boxes}
<div class=a style="left:0;right:0;top:{by}px;bottom:0;background:#fff;clip-path:polygon(0 44px,100% 0,100% 100%,0 100%);z-index:4"></div>
<div class=a style="left:0;right:0;top:{by+10}px;height:160px;background:linear-gradient(100deg,#8d0810,#D71920 45%,#f0232c);clip-path:polygon(0 44px,100% 0,100% 116px,0 160px);z-index:5"></div>
<div class=a style="left:0;right:0;top:{by+17}px;height:146px;z-index:7;transform:rotate(-2.33deg);display:grid;place-items:center"><span class="t fit" style="font-size:{P.get('fs',112)}px;line-height:1.3;letter-spacing:3px;color:#fff;text-shadow:0 6px 10px rgba(60,0,4,.45);transform:skewX(-8deg)">{nm}</span></div>
<div class=a style="left:250px;right:110px;top:1262px;z-index:7">{road(M,w)}</div><div class="a t" style="left:40px;top:1238px;font-size:27px;line-height:1.15;z-index:7">Road to<br><span style="color:#D71920">{nx} wins</span></div>
<div class=a style="left:40px;right:40px;bottom:8px;display:flex;justify-content:space-between;font:700 17px I;color:#7b7f88;z-index:7"><span>WCG eFootball Club</span><span>COBEG stats, {WHEN}</span><span>wcgefootball.com</span></div>'''
if __name__=='__main__':
    A=[x for x in sys.argv[1:] if not x.startswith('--')];os.makedirs('milestones/s',exist_ok=True);done=[]
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        for n,P in PL.items():
            if n not in CB or CB[n][3]<50:continue
            M=CB[n][3]//50*50;o=f'milestones/{P["key"]}-{M}.jpg'
            if A and n not in A or (not A and '--all' not in sys.argv and os.path.exists(o)):continue
            _,h=poster(n,P);g.set_content(h,wait_until='load');g.wait_for_timeout(350)
            g.evaluate("(()=>{const n=document.getElementById('num'),w=n.offsetWidth,t=n.textContent.length<3?560:760;n.style.left=(540-t/2)+'px';n.style.transform=`scale(${t/w},1)`;const f=document.querySelector('.fit');let z=parseFloat(getComputedStyle(f).fontSize);while(z>40&&f.offsetWidth>960){z-=2;f.style.fontSize=z+'px'}})()")
            g.screenshot(path=o,type='jpeg',quality=88);t=Image.open(o);t.resize((720,900),Image.LANCZOS).save(o.replace('milestones/','milestones/s/').replace('.jpg','.webp'),quality=84,method=6);done.append(o)
        b.close()
    print(len(done),'posters')
    if '--publish' in sys.argv:
        L=[]
        for n,P in PL.items():
            if n not in CB:continue
            for f in sorted((x for x in os.listdir('milestones') if re.fullmatch(re.escape(P['key'])+r'-\d+\.jpg',x)),key=lambda x:-int(x.rsplit('-',1)[1][:-4])):
                M=int(f.rsplit('-',1)[1][:-4]);L.append([n,M,'milestones/'+f+'?v='+str(int(os.path.getmtime('milestones/'+f)))[-7:],'milestones/s/'+f[:-4]+'.webp?v='+str(int(os.path.getmtime('milestones/'+f)))[-7:]])
        L.sort(key=lambda x:-x[1]);s=open('index.html',encoding='utf-8').read()
        s,k=re.subn(r'window\.MILEP=\[.*?\];/\*MILEP-END\*/',lambda _:'window.MILEP='+json.dumps(L,ensure_ascii=False)+';/*MILEP-END*/',s,flags=re.S);assert k==1
        open('index.html','w',encoding='utf-8').write(s);print('on profiles:',len(L))
