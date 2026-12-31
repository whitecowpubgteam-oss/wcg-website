from playwright.sync_api import sync_playwright
import json
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();F=[]
    for n in('Touhidul Islam Roudra','Raiyan Zaman','Montasir Masud Sajal','Nit Romeo','Md Rahat Khan','Khan Arif'):
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block');g=c.new_page()
        g.on('pageerror',lambda e:print('ERR',str(e)[:150]))
        g.add_init_script("localStorage.setItem('wcgIn','1');localStorage.setItem('wcgAppMe',%s)"%json.dumps(json.dumps(dict(adm=False,name=n,ok=True,prof='approved',photo=''))))
        g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('data:') else r.abort())
        g.goto('http://localhost:8765/?apptest',wait_until='load');g.wait_for_timeout(4300)
        if g.query_selector('#wpu'): g.go_back();g.wait_for_timeout(700)
        for a in('tab:awards','aw:card'): g.evaluate("a=>[...document.querySelectorAll('#wapp [data-a]')].find(e=>e.dataset.a===a).click()",a);g.wait_for_timeout(900)
        g.wait_for_timeout(800);f=f'c_{len(F)}.png';g.screenshot(path=f);F.append(f);c.close()
    g=b.new_page(viewport={'width':1280,'height':900});g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort());g.goto('http://localhost:8765/',wait_until='load');g.wait_for_timeout(2500)
    if g.query_selector('#wpu'): g.keyboard.press('Escape')
    g.evaluate("document.querySelector('#sqMore').click();document.querySelector('#sqList').scrollIntoView()");g.wait_for_timeout(2500);g.screenshot(path='web.png')
    W=Image.new('RGB',(6*306+1010,650));[W.paste(Image.open(f).convert('RGB').resize((300,649)),(i*306,0)) for i,f in enumerate(F)];W.paste(Image.open('web.png').convert('RGB').resize((924,650)),(6*306,0));W.save('C.png')
