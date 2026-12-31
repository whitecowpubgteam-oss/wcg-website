import base64,random,re,sys,subprocess,os
from playwright.sync_api import sync_playwright
pre=open('tap.py').read();pre=pre[:pre.index("def stg(ph):")];exec(pre)
b64=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
IT=[(2,150,385,810),(3,1048,365,810),(0,442,545,836),(1,750,545,836)];NM={0:('Battle Arena','Led by','Nazmul Nayem'),1:('DES Cup 2025','Led by','Yasin Mahmud'),2:('8-player title','Led by','Nafiul'),3:('5-player title','First title','Captain Nafiul')}
CSS+='''
.sg{position:relative;aspect-ratio:1200/1020;overflow:hidden;contain:strict;width:100%}.sg>.bg{position:absolute;inset:0;width:100%;height:100%}
.bm{position:absolute;top:4%;width:22%;height:86%;transform-origin:50% 0;background:var(--bm) 0 0/100% 100%;will-change:transform;animation:bm 7s ease-in-out infinite alternate}
@keyframes bm{from{transform:rotate(var(--a));opacity:.35}to{transform:rotate(var(--b));opacity:.95}}
.tr{position:absolute;opacity:0;animation:up .8s cubic-bezier(.2,.9,.3,1.15) var(--d) forwards}@keyframes up{from{opacity:0;transform:translate3d(0,46px,0) scale(.9)}to{opacity:1;transform:none}}
.tr img{width:100%;display:block}.gl{position:absolute;left:6%;right:6%;top:14%;bottom:16%;border-radius:50%;background:radial-gradient(closest-side,rgba(255,205,120,.62),transparent);animation:gl 3.2s ease-in-out var(--g) infinite alternate}@keyframes gl{from{opacity:.05;transform:scale(.9)}to{opacity:.8;transform:scale(1.12)}}
.sh1{position:absolute;inset:0;-webkit-mask:var(--m) 0 0/100% 100%;mask:var(--m) 0 0/100% 100%;overflow:hidden}.sh1 i{position:absolute;top:-10%;bottom:-10%;left:-45%;width:34%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.9),transparent);animation:sw 5s ease-in-out var(--s) infinite}@keyframes sw{0%{transform:translate3d(0,0,0) skewX(-14deg)}28%,100%{transform:translate3d(560%,0,0) skewX(-14deg)}}
.sp{position:absolute;width:22px;height:22px;margin:-11px;background:radial-gradient(closest-side,#fff,rgba(255,240,200,.75) 22%,transparent 60%),linear-gradient(transparent 46%,#fff 50%,transparent 54%),linear-gradient(90deg,transparent 46%,#fff 50%,transparent 54%);border-radius:50%;opacity:0;animation:sp 5s linear var(--s) infinite}@keyframes sp{0%,9%{opacity:0;transform:scale(0)}16%{opacity:1;transform:scale(1.25) rotate(45deg)}26%,100%{opacity:0;transform:scale(0) rotate(90deg)}}
.cf{position:absolute;top:-4%;width:7px;height:5px;animation:cf var(--t) linear var(--s) infinite}@keyframes cf{0%{transform:translate3d(0,0,0) rotate(0) rotateX(0)}100%{transform:translate3d(var(--x),380px,0) rotate(560deg) rotateX(720deg)}}
.stg .cp{opacity:0;animation:cp .6s ease-out 1.3s forwards}@keyframes cp{to{opacity:1}}
.tS{animation:bk .3s both}@keyframes bk{from{background-color:#0000}}.tS .bx{animation:bx .45s cubic-bezier(.2,.9,.3,1) both}@keyframes bx{from{transform:translate3d(0,100%,0)}to{transform:none}}
.tS .hd0 .t{animation:tt .7s cubic-bezier(.2,.9,.3,1.3) .3s both}@keyframes tt{from{transform:translateX(-50%) scale(.7);opacity:0}to{transform:translateX(-50%) scale(1);opacity:1}}
@media(prefers-reduced-motion:reduce){.sg *,.tS,.tS *{animation-duration:.01s!important;animation-iteration-count:1!important}.cf,.sp,.bm{display:none}}
.dot{position:fixed;width:46px;height:46px;margin:-23px;border-radius:50%;background:#ffffff66;border:2px solid #fff;z-index:2147483600}'''
random.seed(7)
def scene():
    h=f'<div class="sg"><img class="bg" src="{b64("an/bg.webp")}">'
    for i,(l,a,c) in enumerate([(4,-26,-10),(24,-14,4),(44,-6,10),(62,8,-8),(80,22,8)]): h+=f'<div class="bm" style="left:{l-6}%;--bm:url({b64('an/bm.webp')});--a:{a}deg;--b:{c}deg;animation-delay:-{i*1.7}s"></div>'
    for _ in range(22): t=random.uniform(6,11);h+=f'<i class="cf" style="left:{random.uniform(0,100):.0f}%;--t:{t:.1f}s;--s:-{random.uniform(0,t):.1f}s;--x:{random.randint(-50,50)}px;background:{random.choice(["#E8BE60","#D61C2A","#F5E2AA"])}"></i>'
    for n,(k,cx,w,b) in enumerate([IT[0],IT[2],IT[3],IT[1]]):
        H=w*1.4;sx,sy={0:(50,18),1:(44,17),2:(44,24),3:(48,22)}[k];s=1.6+n*.45
        h+=f'<div class="tr" style="left:{(cx-w/2)/12:.2f}%;top:{(b-H*.966)/10.2:.2f}%;width:{w/12:.2f}%;--d:{.15+n*.18:.2f}s;--g:-{n*.8}s;--s:{s:.2f}s;--m:url({b64(f"an/c{k}.webp")})"><div class="gl"></div><img src="{b64(f"an/c{k}.webp")}"><div class="sh1"><i></i></div><div class="sp" style="left:{sx}%;top:{sy}%"></div></div>'
    return h+'</div>'
def stage_html():
    xs=[(12.5,2),(36.8,0),(62.5,1),(87.3,3)]
    return '<div class="stg"><div class="tt"><img src="/wlogo.png" alt=""><h2>Trophy Cabinet</h2><p>4 times champions · Tap a trophy</p></div>'+scene()+'<div class="sh"></div>'+''.join(f'<div class="cp" style="left:{x}%"><b>{NM[k][0]}</b><span>{NM[k][1]}<br>{NM[k][2]}</span></div>' for x,k in xs)+'</div>'+PS
if __name__=='__main__':
  with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':400,'height':860},device_scale_factor=2,service_workers='block');g=c.new_page()
    g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('data:') else r.abort())
    g.goto('http://localhost:8765/',wait_until='load');g.wait_for_timeout(2500);g.evaluate("document.documentElement.dataset.wt='dark'")
    g.add_style_tag(content=CSS+'.stpop,.ntoast,#toTop,#chatB{display:none!important}html{scroll-behavior:auto!important}')
    g.evaluate("h=>{const s=document.createElement('section');s.id='trophies';s.className='cab';s.innerHTML=h;document.getElementById('matches').before(s)}",stage_html())
    for _ in range(4): g.evaluate("scrollTo({top:trophies.getBoundingClientRect().top+scrollY-120,behavior:'instant'})");g.wait_for_timeout(500)
    # cost on the phone's main thread (5 s, CPU slowed 6x)
    d=c.new_cdp_session(g);d.send('Performance.enable')
    M=lambda:{x['name']:x['value'] for x in d.send('Performance.getMetrics')['metrics']}
    for r in (1,2):
        for on in (1,0,1,0):
            if not on: g.add_style_tag(content='#trophies *{animation:none!important}')
            d.send('Emulation.setCPUThrottlingRate',{'rate':r});g.wait_for_timeout(800);a=M();n=g.evaluate("new Promise(r=>{let n=0,t=performance.now();(function f(){n++;performance.now()-t<5000?requestAnimationFrame(f):r(n/5)})()})");z=M()
            print('cpu/',r,'anim' if on else 'still','busy ms/s',round((z['TaskDuration']-a['TaskDuration'])*200),'script+layout+style',[round((z[k]-a[k])*200) for k in ('ScriptDuration','LayoutDuration','RecalcStyleDuration')],'fps',round(n))
            if not on: g.evaluate("document.head.lastElementChild.remove()")
    d.send('Emulation.setCPUThrottlingRate',{'rate':1})
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart','an/tmp.mp4'],stdin=subprocess.PIPE)
    seek="t=>{document.getAnimations().forEach(a=>{const e=a.effect.target;if(!e)return;const s=e.closest('.tS');if(e.closest('#trophies')||s){a.pause();a.currentTime=s?t-(window.__t||0):t}})}"
    for f in range(330):
        t=f*1000/30
        if f==222: g.evaluate("()=>{const d=document.createElement('div');d.className='dot';d.style.cssText='left:147px;top:380px';document.body.append(d)}")
        if f==234: g.evaluate("([h,t])=>{document.querySelector('.dot').remove();window.__t=t;document.body.insertAdjacentHTML('beforeend',h)}",[sheet(0),t])
        g.evaluate(seek,t);im=g.screenshot(type='jpeg',quality=92);ff.stdin.write(im)
        if f in (12,75,110,238,320): open(f'an/f{f}.jpg','wb').write(im)
    ff.stdin.close();print('ffmpeg',ff.wait());os.replace('an/tmp.mp4','WCG Trophy Cabinet animation demo.mp4');b.close()
