from playwright.sync_api import sync_playwright
import sys
R=[]
def ok(n,c): R.append(c);print('OK ' if c else 'BAD',n)
with sync_playwright() as p:
    b=p.chromium.launch();err=[]
    def pg(w,h,u,bn=0,wt='dark',app=0,rm='no-preference'):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5,service_workers='block',has_touch=w<800,reduced_motion=rm);g=c.new_page();g.on('pageerror',lambda e:err.append(str(e)[:200]))
        g.add_init_script(f"try{{localStorage.setItem('wcgTheme','{wt}');localStorage.setItem('wappNo',Date.now());localStorage.setItem('wcgLang','{'bn' if bn else 'en'}')}}catch(e){{}}")
        miss=[];g.on('response',lambda r:miss.append(r.url) if 'localhost' in r.url and r.status>=400 else None);g.miss=miss
        g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('data:') else r.abort())
        g.goto('http://localhost:8765/'+u,wait_until='load');g.wait_for_timeout(2600);g.add_style_tag(content='.stpop,.ntoast{display:none!important}');return g
    sc=lambda g:[g.evaluate("scrollTo({top:trophies.getBoundingClientRect().top+scrollY-(innerWidth<800?60:60),behavior:'instant'})") or g.wait_for_timeout(700) for _ in range(4)]
    for n,w,h,bn,wt in (('w',390,800,0,'dark'),('wl',390,800,0,'light'),('wb',390,800,1,'dark'),('p',1366,800,0,'dark'),('s',340,700,1,'dark')):
        g=pg(w,h,'',bn,wt);early=g.evaluate("performance.getEntriesByType('resource').filter(r=>/trophies\\//.test(r.name)).length");sc(g);g.wait_for_timeout(2000);g.screenshot(path=f'an/v_{n}.png')
        print(n,'loaded before scroll',early,'height',g.evaluate("trophies.offsetHeight"),'wide',g.evaluate("document.documentElement.scrollWidth>innerWidth+1"),'over',g.evaluate("[...document.querySelectorAll('#trophies .tkn b,#trophies .tkn small')].filter(x=>x.offsetWidth&&x.scrollWidth>x.parentNode.offsetWidth+2).map(x=>x.innerText)"))
        ok(n+' in, no missing files',g.evaluate("!!document.querySelector('#trophies .tk.in')") and not g.miss)
        if n in('w','wb','p'):
            for k in ('befc','des','eight','five'):
                g.click(f'#trophies [data-tk={k}]');g.wait_for_timeout(1300);g.screenshot(path=f'an/v_{n}_{k}.png');ok(f'{n} {k} opens',g.locator('.tkS').count()==1)
                if k=='befc':
                    g.click('.tkS [data-tki]');g.wait_for_timeout(500);ok('photo opens',g.locator('.tkV img').evaluate('i=>i.naturalWidth')>800);g.click('.tkV button');ok('photo closes, page stays',g.locator('.tkV').count()==0 and g.locator('.tkS').count()==1);g.wait_for_timeout(350);g.go_back();g.wait_for_timeout(500)
                else: g.click('.tkS .x');g.wait_for_timeout(400)
                ok('closed',g.locator('.tkS').count()==0 and 'localhost:8765' in g.url)
            g.evaluate("scrollTo(0,0)");g.wait_for_timeout(500);ok('paused off screen',g.evaluate("document.querySelector('#trophies .tk').classList.contains('off')"))
    g=pg(390,800,'',rm='reduce');sc(g);ok('reduced motion shows still cups',g.evaluate("getComputedStyle(document.querySelector('#trophies .tkt')).opacity")=='1' and g.evaluate("trophies.getAnimations({subtree:true}).length")==0)
    for bn in (0,1):
        g=pg(390,800,'?apptest',bn);g.wait_for_timeout(2500)
        if g.locator('#wpu').count(): g.go_back();g.wait_for_timeout(900)
        g.click('[data-a="tab:awards"]');g.wait_for_timeout(3500);g.evaluate("[...document.querySelectorAll('button')].filter(b=>/^(Not now|এখন না)$/.test(b.innerText.trim())&&b.offsetWidth).forEach(b=>b.click())");g.wait_for_timeout(1800);g.screenshot(path=f'an/v_app{bn}.png')
        ok('app cabinet',g.locator('#wapp .tk.in').count()==1)
        g.click('#wapp [data-tk=befc]');g.wait_for_timeout(1000);g.screenshot(path=f'an/v_app{bn}s.png');ok('app sheet',g.locator('.tkS').count()==1)
        g.click('.tkS [data-tki]');g.wait_for_timeout(700);g.screenshot(path=f'an/v_app{bn}i.png');ok('app photo',g.locator('.zv').count()==1);g.go_back();g.wait_for_timeout(600);ok('app back closes photo only',g.locator('.zv').count()==0 and g.locator('.tkS').count()==1);g.go_back();g.wait_for_timeout(600);ok('app back closes sheet',g.locator('.tkS').count()==0 and g.locator('#wapp .tk').count()==1)
        for a in ('aw:rank','aw:mile','aw:star','aw:card','aw:tro'): g.click(f'#wapp .seg [data-a="{a}"]');g.wait_for_timeout(350)
        ok('app tabs',g.locator('#wapp .tk').count()==1);g.click('[data-a="tab:home"]');g.wait_for_timeout(300)
    print('errors',err);ok('no script errors',not err);b.close()
print(sum(R),'of',len(R))
