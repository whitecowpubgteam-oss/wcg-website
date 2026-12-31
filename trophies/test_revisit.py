from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch();bad=0
    for look in ('dark','light'):
        c=b.new_context(viewport={'width':390,'height':800},device_scale_factor=2,service_workers='block',has_touch=True);g=c.new_page()
        g.add_init_script(f"localStorage.setItem('wcgAppLook','{look}');localStorage.setItem('wappNo',Date.now())")
        g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('data:') else r.abort())
        g.goto('http://localhost:8765/?apptest',wait_until='load');g.wait_for_timeout(5000)
        if g.locator('#wpu').count(): g.go_back();g.wait_for_timeout(900)
        for n in range(3):
            g.click('[data-a="tab:awards"]');g.wait_for_timeout(2600);g.screenshot(path=f'/home/claude/cabinet/an/wb_{look}{n}.png')
            r=g.evaluate("[...document.querySelectorAll('#wapp .tk .tkt img,#wapp .tkh1 img')].map(i=>{const s=getComputedStyle(i);return [i.className,s.backgroundColor,s.backgroundImage.slice(0,20),s.filter,s.mixBlendMode].join('|')})")
            print(look,n,g.evaluate("document.documentElement.className"),set(r))
            bad+=any('rgba(0, 0, 0, 0)|none' not in x or 'ld' in x.split('|')[0].split() for x in r);g.click('[data-a="tab:news"]');g.wait_for_timeout(500)
        g.click('[data-a="tab:awards"]');g.wait_for_timeout(1500);g.click('#wapp [data-tk=des]');g.wait_for_timeout(900);g.screenshot(path=f'/home/claude/cabinet/an/wb_{look}s.png');print(g.evaluate("getComputedStyle(document.querySelector('.tkS .hd img')).backgroundImage"));c.close()
    print('white boxes:',bad);b.close()
