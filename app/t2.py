from playwright.sync_api import sync_playwright
from t1m import ME
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def ctx(w=412,h=870,**k):
        c=b.new_context(viewport={'width':w,'height':h},**k);c.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort());g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));return g
    g=ctx();g.goto('http://localhost:8765/robots.txt');g.goto('http://localhost:8765/?src=app')
    g.wait_for_selector('#wpu .x',timeout=9000);g.wait_for_timeout(700);g.screenshot(path='a0.png')
    g.click('#wpu [data-go="#afRem"]');g.wait_for_timeout(900);g.screenshot(path='a1.png');T=lambda:g.evaluate("[document.documentElement.className,sessionStorage.wcgAppTab,document.querySelectorAll('#wapp .p2').length,history.state]")
    print('reminder',T());g.go_back();g.wait_for_timeout(400);print('back',T(),'afRem home:',g.evaluate("!!document.querySelector('#matches #afRem')"))
    g.evaluate(ME);g.wait_for_timeout(300)
    c=lambda a:(g.locator(f'[data-a="{a}"]:visible').last.click(timeout=6000),g.wait_for_timeout(500))
    c('bell');g.screenshot(path='a2.png');c('votes');g.screenshot(path='a3.png');c('vote:0');g.screenshot(path='a4.png');g.click('.fvo .fvx');g.wait_for_timeout(700);print('after vote x',T());g.go_back();g.wait_for_timeout(400);g.go_back();g.wait_for_timeout(400);print('home',T())
    c('player:Nazmul Nayem');g.screenshot(path='a5.png');g.go_back();g.wait_for_timeout(400);print('player closed',g.evaluate("document.querySelector('.pcd').hidden"),T())
    c('tab:news');c('news:1');g.screenshot(path='a6.png');g.click('#wapp .bk');g.wait_for_timeout(500);print('news',T());c('tab:awards');g.go_back();g.wait_for_timeout(400);print('tab back->home',T())
    c('tab:more');g.screenshot(path='a7.png');c('squad');g.fill('.fnd','raju');g.wait_for_timeout(200);g.screenshot(path='a8.png');g.fill('.fnd','');g.screenshot(path='a9.png');c('player:Md. Raju');g.keyboard.press('Escape');g.wait_for_timeout(800);print('esc',T());g.go_back();g.wait_for_timeout(400)
    g.locator('#wapp .wbt').click();g.wait_for_timeout(600);g.screenshot(path='b0.png');g.evaluate("location.hash='#rankings'");g.wait_for_timeout(900);print('web+hash',T(),g.evaluate('scrollY'));g.reload();g.wait_for_timeout(2500);print('reload web',T());g.click('#wback');g.wait_for_timeout(600);print('back',T())
    c('members');g.go_back();g.wait_for_timeout(300);c('lang');c('tab:home');g.screenshot(path='b1.png')
    g=ctx(320,600);g.goto('http://localhost:8765/?src=app#news');g.wait_for_timeout(3500);print('hash news',g.evaluate("sessionStorage.wcgAppTab"));g.screenshot(path='b2.png');g.click('[data-a="tab:home"]');g.wait_for_timeout(400);g.screenshot(path='b3.png');g.click('[data-a="tab:more"]');g.wait_for_timeout(300);g.screenshot(path='b4.png');print('overflow',g.evaluate("[...document.querySelectorAll('#wapp .in *')].filter(x=>x.getBoundingClientRect().right>321&&!x.closest('.seg')&&!x.closest('svg')).length"))
    g=ctx(390,844);g.goto('http://localhost:8765/');g.wait_for_timeout(2500);print('website',g.evaluate("[document.documentElement.className,!!document.querySelector('#wapp')&&1,getComputedStyle(document.querySelector('#wback')||document.head).display,getComputedStyle(document.querySelector('#top')).visibility]"));g.screenshot(path='b5.png')
    print(er);b.close()
