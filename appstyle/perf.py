import json,statistics as S
from playwright.sync_api import sync_playwright
from PIL import Image
D={'now':open('/home/claude/wcg-website/index.html',encoding='utf-8').read(),'A':open('/tmp/proto.html',encoding='utf-8').read()}
def go(p,v,w=390,h=844,thr=0,login=True,bn=False,light=False):
    b=p.chromium.launch();c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block');g=c.new_page();kb=[0]
    g.add_init_script("localStorage.setItem('wcgIn','1');"+("localStorage.setItem('wcgLang','bn');" if bn else '')+("localStorage.setItem('wcgAppLook','light');" if light else '')+("localStorage.setItem('wcgAppMe',%s)"%json.dumps(json.dumps(dict(adm=False,name='Protham Sarker',ok=True,prof='approved',photo=''))) if login else "localStorage.setItem('wcgAppMe','null')"))
    def rt(r):
        u=r.request.url
        if r.request.resource_type=='document' and 'localhost' in u: return r.fulfill(body=D[v],content_type='text/html')
        r.continue_() if 'localhost' in u or u.startswith('data:') else r.abort()
    g.route('**/*',rt);g.on('response',lambda r:kb.__setitem__(0,kb[0]+int(r.headers.get('content-length',0))) if r.request.resource_type=='image' else 0)
    er=[];g.on('pageerror',lambda e:er.append(str(e)[:100]))
    s=c.new_cdp_session(g)
    if thr: s.send('Emulation.setCPUThrottlingRate',{'rate':thr})
    g.goto('http://localhost:8765/?apptest',wait_until='load');g.wait_for_timeout(5500 if thr else 4500)
    if g.query_selector('#wpu'): g.go_back();g.wait_for_timeout(900)
    g.add_style_tag(content='.ntoast,.stpop,#wal{display:none!important}');g.wait_for_timeout(600);return b,g,kb,er
SCR="""async()=>{const e=document.querySelector('#wapp .sc');const m=e.scrollHeight-e.clientHeight;const t=[];let l=performance.now();for(let k=0;k<150;k++){await new Promise(r=>requestAnimationFrame(r));const n=performance.now();t.push(n-l);l=n;e.scrollTop=m*(k<75?k/75:(150-k)/75)}t.shift();t.sort((a,b)=>a-b);return [1000/(t.reduce((a,b)=>a+b)/t.length),t[Math.floor(t.length*.95)],t.filter(x=>x>34).length]}"""
TAB="""async t=>{const q=a=>[...document.querySelectorAll('#wapp [data-a]')].find(e=>e.dataset.a===a);const s=performance.now();q(t).click();document.body.offsetHeight;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return performance.now()-s}"""
with sync_playwright() as p:
    for v in('now','A','now','A'):
        b,g,kb,er=go(p,v,thr=6);o=[g.evaluate(SCR)];T=[]
        for t in('tab:matches','tab:awards','tab:news','tab:more','tab:home')*2: T.append(g.evaluate(TAB,t));g.wait_for_timeout(500)
        g.evaluate("[...document.querySelectorAll('#wapp [data-a]')].find(e=>e.dataset.a==='tab:matches').click()");g.wait_for_timeout(700);o.append(g.evaluate(SCR))
        print(v,'img KB',kb[0]//1024,'home fps/p95/slow',[round(x,1) for x in o[0]],'matches',[round(x,1) for x in o[1]],'tab ms',round(S.median(T)),round(max(T)),er);b.close()
    F=[]
    for n,k in(('small',dict(w=320,h=640)),('big',dict(w=430,h=932)),('bangla',dict(bn=True)),('nologin',dict(login=False)),('light',dict(light=True))):
        b,g,kb,er=go(p,'A',**k);W=k.get('w',390)
        g.screenshot(path=f'z_{n}.png');F.append(f'z_{n}.png');ov=g.evaluate("[...document.querySelectorAll('#wapp .in *')].filter(e=>e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflowX=='visible'&&e.clientWidth&&!e.closest('.seg,.rst')).map(e=>e.className+':'+e.textContent.slice(0,25)).slice(0,6)")
        g.evaluate("[...document.querySelectorAll('#wapp [data-a]')].find(e=>e.dataset.a==='tab:awards').click()");g.wait_for_timeout(500);g.evaluate("[...document.querySelectorAll('#wapp [data-a]')].find(e=>e.dataset.a==='aw:rank').click()");g.wait_for_timeout(1300);g.screenshot(path=f'z_{n}2.png');F.append(f'z_{n}2.png');print(n,er,ov);b.close()
    w=Image.new('RGB',(310*10,672),'#444')
    for i,x in enumerate(F):
        im=Image.open(x).convert('RGB');im=im.resize((300,int(im.height*300/im.width)));w.paste(im.crop((0,0,300,672)),(310*i,0))
    w.save('z.png')
