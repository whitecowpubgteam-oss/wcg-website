"""Speed rules of the app (27 Dec 2026): saved page first, soft update, picture shapes, long lists. Server: repo root on 8765 (see README)."""
import time,shutil
from playwright.sync_api import sync_playwright as P
U='http://localhost:8765/?src=app';S='/tmp/ph2/'
C="a=>[...document.querySelectorAll('[data-a=\"'+a+'\"]')].pop().click()"
X="()=>{const x=document.querySelector('#wpu .x');x&&x.click();window.wcgNoPop=1}"
with P() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/London');er=[]
    g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)[:200]));hold={'on':0}
    def rt(r):
        if 'localhost' not in r.request.url:return r.abort()
        if hold['on'] and r.request.resource_type=='image':time.sleep(.0);return None   # never answered: picture stays in "loading"
        r.continue_()
    g.route('**/*',rt);g.goto(U);g.wait_for_timeout(4000);g.evaluate(X)
    # shimmer picture + no jump when the pictures come
    hold['on']=1
    for t,a in(('sc',('tab:matches','mt:sc')),('news',('tab:news',)),('aw',('tab:awards','aw:mile'))):
        for q in a:g.evaluate(C,q);g.wait_for_timeout(200)
        if t=='sc':
            sh=g.evaluate("""()=>[...document.querySelectorAll('#wapp .tl.xl')].map(x=>Math.round(x.getBoundingClientRect().height))""")
        g.wait_for_timeout(300);g.screenshot(path=S+f'sk-{t}.png')
    c2=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);h=c2.new_page();h.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort());h.goto(U);h.wait_for_timeout(4000);h.evaluate(X)
    for q in('tab:matches','mt:sc'):h.evaluate(C,q)
    h.evaluate("()=>document.querySelectorAll('#wapp img').forEach(i=>i.loading='eager')");h.wait_for_timeout(3000);h2=h.evaluate("""()=>[...document.querySelectorAll('#wapp .tl.xl')].map(x=>Math.round(x.getBoundingClientRect().height))""")
    print('scorecard heights same before and after loading:',sh==h2,len(sh));h.screenshot(path=S+'ok-sc.png')
    print('not feed',h.evaluate("()=>[...document.querySelectorAll('#wapp .tl.xl img')].filter(i=>!/feed/.test(i.src)||!i.classList.contains('ok')).length"))
    # full picture on tap
    h.evaluate("document.querySelector('#wapp .tl.xl .aw,#wapp .tl.xl [data-a]').click()");h.wait_for_timeout(700);print('tap opens',h.evaluate("document.querySelector('.plb img').src.split('8765/')[1]"));h.screenshot(path=S+'ok-full.png');h.go_back();h.wait_for_timeout(400)
    # long list keeps its place on redraw
    h.evaluate(C,'mt:up');h.evaluate("()=>{const x=document.querySelector('#wapp [data-a=all]');x&&x.click()}");h.wait_for_timeout(300)
    for w in range(12):h.evaluate("document.querySelector('#wapp .sc').scrollTop+=400");h.wait_for_timeout(40)
    f="()=>{const r=document.elementsFromPoint(195,400).find(x=>x.matches('.cd'));return r?r.textContent.slice(0,40):''}";a1=h.evaluate(f);y1=h.evaluate("document.querySelector('#wapp .sc').scrollTop")
    # soft update keeps tab, list and place
    h.evaluate("wcgSoft()");h.wait_for_timeout(7500);print('soft update keeps place:',h.evaluate(f)==a1,a1,y1,h.evaluate("document.querySelector('#wapp .sc').scrollTop"),h.evaluate("document.querySelector('#wapp .seg .on').textContent"))
    print('rows',h.evaluate("document.querySelectorAll('#wapp .in .cd.mx').length"),'overflow',h.evaluate("document.documentElement.scrollWidth-innerWidth"))
    # saved page first, new one in the background
    h.unroute('**/*');h.evaluate("navigator.serviceWorker.register('/firebase-messaging-sw.js').then(()=>navigator.serviceWorker.ready).then(q=>q.active.postMessage('wcg-save'))");h.wait_for_timeout(3000)
    shutil.copy('index.html','/tmp/idx.bak')
    try:
        s=open('index.html',encoding='utf8').read();open('index.html','w',encoding='utf8').write(s.replace('</body>','<i id="NEWV"></i></body>'))
        h.goto('about:blank');cd=c2.new_cdp_session(h);cd.send('Network.clearBrowserCache');h.goto(U);print('open 1 is the saved page:',h.locator('#NEWV').count()==0);h.wait_for_timeout(2500);h.goto('about:blank');h.goto(U);print('open 2 is the new page:',h.locator('#NEWV').count()==1)
        c2.set_offline(True);h.goto('about:blank');h.goto(U);h.wait_for_timeout(2500);print('no internet: app opens',h.locator('#wapp .top').count()==1);c2.set_offline(False)
    finally:shutil.copy('/tmp/idx.bak','index.html')
    print('errors',er);b.close()
