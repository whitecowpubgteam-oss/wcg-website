from playwright.sync_api import sync_playwright
Q="#acct:not([hidden]),.plb,.tkV,.tkS,.pcd:not([hidden]),dialog[open],.fvo,.stpop,.rP:not([hidden])"
VIS="q=>[...document.querySelectorAll(q)].filter(x=>x.offsetWidth&&x.offsetHeight||getComputedStyle(x).position=='fixed'&&getComputedStyle(x).display!='none').map(x=>x.className||x.tagName)"
T=[('my profile','#acctBtn'),('trophy poster','#trophies .tkr button >> nth=0'),('trophy page','#trophies [data-tk=befc]'),('home slider poster','a[data-poster].on, a[data-poster] >> nth=0'),('news picture','#slides .nwi >> nth=0'),('scorecard','#mcards figure img >> nth=0'),('player details','#rList [data-n] >> nth=0'),('squad player','#squad .pl >> nth=0'),('milestone card','#aSl .slide img >> nth=0'),('player card','#pcSl img >> nth=0'),('captain','#captains img >> nth=0'),('leader','#leaders img >> nth=0'),('fan vote','#mcards figure button >> nth=0'),('stars poster','#stars img >> nth=0')]
with sync_playwright() as p:
    b=p.chromium.launch();bad=[]
    for n,s in T:
        c=b.new_context(viewport={'width':390,'height':800},service_workers='block',has_touch=True);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:120]))
        g.add_init_script("localStorage.setItem('wappNo',Date.now())")
        g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('data:') else r.abort())
        g.goto('http://localhost:8765/robots.txt');g.goto('http://localhost:8765/',wait_until='load');g.wait_for_timeout(2500);g.add_style_tag(content='.ntoast,.stpop{display:none!important}')
        try:
            before=g.evaluate(VIS,Q);g.evaluate("s=>0",s);L=g.locator(s).first;L.scroll_into_view_if_needed(timeout=4000);g.wait_for_timeout(500);y=g.evaluate('scrollY');L.evaluate("e=>e.click()");g.wait_for_timeout(900)
            op=[x for x in g.evaluate(VIS,Q) if x not in before]
            if not op: print('  --',n,'opens nothing');c.close();continue
            g.evaluate("history.back()");g.wait_for_timeout(1000);left='robots' in g.url;still=[] if left else g.evaluate(VIS,Q);ok=not left and not [x for x in still if x in op]
            y2=0 if left else g.evaluate('scrollY')
            print('OK ' if ok else 'BAD',n,op,'LEFT THE SITE' if left else '','moved' if abs(y2-y)>5 and not left else '',er)
            if ok:
                L.evaluate("e=>e.click()");g.wait_for_timeout(800);g.evaluate("q=>{const o=[...document.querySelectorAll(q)].filter(x=>getComputedStyle(x).display!='none'&&!x.hidden).pop();const b=[...o.querySelectorAll('button')].find(b=>/close|back|✕|×|বন্ধ/i.test(b.innerText+(b.getAttribute('aria-label')||'')));b.click()}",Q);g.wait_for_timeout(800);l1=g.evaluate('history.state&&JSON.stringify(history.state)');c1='robots' in g.url or bool([x for x in g.evaluate(VIS,Q) if x in op]);print('     close button',"BAD" if c1 else "ok",l1);g.evaluate("history.back()");g.wait_for_timeout(700);print('     next back leaves in one step:','robots' in g.url);ok=ok and not c1 and 'robots' in g.url
            if not ok: bad.append(n)
        except Exception as e: print('  ??',n,str(e)[:100].replace('\n',' '))
        c.close()
    print('PROBLEMS:',bad);b.close()
