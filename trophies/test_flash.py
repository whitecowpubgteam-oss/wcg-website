# Trophy pop-up flash test: no layer may disappear when the slide-up ends. 'old' needs an earlier index.html in /home/claude/flash/before.html
import sys,io,base64
from PIL import Image,ImageStat
from playwright.sync_api import sync_playwright
OLD=open('/home/claude/flash/before.html',encoding='utf-8').read()
with sync_playwright() as p:
    b=p.chromium.launch()
    for ver in('old','new'):
      for app in(0,1):
        for th in('dark','light'):
            c=b.new_context(viewport={'width':390,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block');g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:90]))
            g.add_init_script("localStorage.setItem('wappNo',Date.now());localStorage.setItem('wcgTheme','%s')"%th)
            def rt(r):
                u=r.request.url
                if 'localhost' not in u and not u.startswith('data:'): return r.abort()
                if ver=='old' and r.request.resource_type=='document': return r.fulfill(body=OLD,content_type='text/html')
                r.continue_()
            g.route('**/*',rt);g.goto('http://localhost:8765/'+('?apptest' if app else ''),wait_until='load');g.wait_for_timeout(4500 if app else 2500)
            g.evaluate("t=>{document.documentElement.dataset.wt=t}",th)
            if app: g.go_back() if g.query_selector('#wpu') else 0;g.wait_for_timeout(600);g.evaluate("location.hash='#trophies'") ;g.wait_for_timeout(1500)
            g.add_style_tag(content='.ntoast,.stpop,#wal{display:none!important}')
            sel='#wapp .tk [data-tk=%s]' if app else '#trophies [data-tk=%s]'
            if not g.query_selector(sel%'befc'):
                g.evaluate("[...document.querySelectorAll('#wapp *')].filter(x=>!x.children.length&&x.textContent.trim()=='Awards').pop()?.click()");g.wait_for_timeout(1500)
            if not g.query_selector(sel%'befc'): print(ver,app,th,'no cabinet');c.close();continue
            g.locator(sel%'befc').first.scroll_into_view_if_needed();g.wait_for_timeout(1500)
            s=c.new_cdp_session(g);L=[];s.on('LayerTree.layerTreeDidChange',lambda e:L.append({x['layerId']:x.get('backendNodeId') for x in e.get('layers',[])}) if e.get('layers') else 0);s.send('DOM.enable');s.send('LayerTree.enable');g.wait_for_timeout(300)
            out=[]
            for k in('eight','befc','des','five'):
                g.evaluate("window.__a=[];1");L.clear();g.evaluate("q=>document.querySelector(q).click()",sel%k);g.wait_for_timeout(330);mid=set(L[-1]) if L else set();g.wait_for_timeout(1100);end=set(L[-1]) if L else set()
                nid=s.send('Runtime.evaluate',{'expression':"document.querySelector('.tkS')"})['result']['objectId'];bn=s.send('DOM.describeNode',{'objectId':nid})['node']['backendNodeId']
                nb=s.send('DOM.describeNode',{'objectId':s.send('Runtime.evaluate',{'expression':"document.querySelector('.tkS .bx')"})['result']['objectId']})['node']['backendNodeId']
                own=[any(v==n for v in L[-1].values()) for n in(bn,nb)]
                op=g.evaluate("!!document.querySelector('.tkS')");
                if k=='befc' and ver=='new': g.screenshot(path=f'/home/claude/flash/n{app}{th}.png')
                g.evaluate("document.querySelector('.tkS .x').click()");g.wait_for_timeout(500);cl=g.evaluate("!document.querySelector('.tkS')")
                out.append((k,'gone after slide:%d'%len(mid-end),'own layer kept popup/box',own,'open' if op else 'NOT OPEN','closed' if cl else 'NOT CLOSED'))
            print(ver,'app' if app else 'web',th,er);[print('   ',*o) for o in out];c.close()
    b.close()
