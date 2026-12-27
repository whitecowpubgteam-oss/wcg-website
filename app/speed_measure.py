# app speed on a slowed-down phone: 4x slower CPU, 1.6 Mbit/s, 150 ms
import sys,json,time
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/tmp/ph');from base import AP,AU,FS,data
ME="()=>{const x=document.querySelector('#wpu .x');x&&x.click();window.wcgNoPop=1}"
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2.6,is_mobile=True,has_touch=True);g=c.new_page();n=c.new_cdp_session(g);n.send('Network.enable');n.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':200000,'uploadThroughput':90000});n.send('Emulation.setCPUThrottlingRate',{'rate':4})
    B={'n':0,'k':0,'u':[]};R={}
    n.on('Network.responseReceived',lambda e:R.__setitem__(e['requestId'],e['response']['url']))
    def fin(e):
        u=R.get(e['requestId'],'')
        if 'localhost' in u and e['encodedDataLength']>0:B['n']+=1;B['k']+=e['encodedDataLength'];B['u'].append((int(e['encodedDataLength']/1024),u.split('8765/')[-1][:60]))
    n.on('Network.loadingFinished',fin)
    g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort())
    def snap(l):print(f"{l:34} {B['n']:3} files {B['k']/1024:7.0f} KB",'| biggest',sorted(B['u'])[-3:]);B.update(n=0,k=0,u=[])
    def imgs(sel):return g.evaluate("""s=>[...document.querySelectorAll(s)].filter(i=>{const r=i.getBoundingClientRect();return r.top<innerHeight&&r.bottom>0}).every(i=>i.complete&&i.naturalWidth>0)""",sel)
    def wait(sel,t0,mx=20):
        while time.time()-t0<mx and not imgs(sel):g.wait_for_timeout(40)
        return time.time()-t0
    U='http://localhost:8765/?src=app'
    t=time.time();g.goto(U,wait_until='commit');g.wait_for_selector('#wapp .hero',state='attached',timeout=40000);print('1st open: Home ready %.2f s'%(time.time()-t));g.wait_for_timeout(9000);g.evaluate(ME);g.wait_for_timeout(400);snap('first open (10 s)')
    for a,l in(('tab:matches','Matches'),('mt:res','Results'),('mt:sc','Scorecards'),('tab:awards','Awards'),('aw:star','Awards Stars'),('tab:news','News')):
        t0=time.time();j=g.evaluate("""a=>{const b=[...document.querySelectorAll('[data-a="'+a+'"]')].pop(),t=performance.now();b.click();document.body.offsetHeight;return performance.now()-t}""",a);w=wait('#wapp .in img',t0);g.wait_for_timeout(1500);print(f'{l:14} draw {j:5.0f} ms, pictures on screen {w:.2f} s');snap('  '+l)
    g.click('[data-a="tab:matches"]');g.click('[data-a="mt:up"]') if g.locator('[data-a="mt:up"]').count() else 0
    g.evaluate("document.querySelector('[data-a=all]')?.click()");g.wait_for_timeout(600)
    f=g.evaluate("""()=>new Promise(r=>{const s=document.querySelector('#wapp .sc');let l=performance.now(),d=[],n=0;(function k(t){d.push(t-l);l=t;s.scrollTop+=60;if(++n<120)requestAnimationFrame(k);else{d=d.slice(2).sort((a,b)=>a-b);r({median:d[d.length>>1],p95:d[Math.floor(d.length*.95)],slow:d.filter(x=>x>34).length})}})(l)})""");print('scroll 75 matches',{k:round(v,1) for k,v in f.items()});B.update(n=0,k=0,u=[])
    if '--sw' in sys.argv:
        g.evaluate("navigator.serviceWorker.register('/firebase-messaging-sw.js').then(()=>navigator.serviceWorker.ready).then(q=>q.active.postMessage('wcg-save'))");g.wait_for_timeout(5000)
        g.goto('about:blank');g.goto(U);g.wait_for_timeout(9000);g.evaluate(ME)
        for a in ('tab:matches','mt:sc','tab:awards','aw:star','tab:news'):g.evaluate("a=>[...document.querySelectorAll('[data-a=\"'+a+'\"]')].pop().click()",a);g.wait_for_timeout(2500)
        g.goto('about:blank');B.update(n=0,k=0,u=[])
    t=time.time();g.goto(U,wait_until='commit');g.wait_for_selector('#wapp .top',state='attached',timeout=40000);print('2nd open: Home ready %.2f s'%(time.time()-t));g.wait_for_timeout(5000);snap('second open')
    c.close();b.close()
