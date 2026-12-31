import sys,json
from playwright.sync_api import sync_playwright
from PIL import Image
P=open('/tmp/proto.html',encoding='utf-8').read()
def start(p,login=True,**k):
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block',**k);g=c.new_page()
    g.on('pageerror',lambda e:print('ERR',str(e)[:200]));g.on('console',lambda m:print('CON',m.text[:200]) if 'app screen' in m.text else 0)
    g.add_init_script("localStorage.setItem('wcgIn','1');"+("localStorage.setItem('wcgAppMe',%s)"%json.dumps(json.dumps(dict(adm=False,name='Protham Sarker',ok=True,prof='approved',photo=''))) if login else ''))
    def rt(r):
        u=r.request.url
        if r.request.resource_type=='document' and 'localhost' in u: return r.fulfill(body=P,content_type='text/html')
        r.continue_() if 'localhost' in u or u.startswith('data:') else r.abort()
    g.route('**/*',rt);g.goto('http://localhost:8765/?apptest',wait_until='load');g.wait_for_timeout(4500)
    if g.query_selector('#wpu'): g.go_back();g.wait_for_timeout(700)
    g.add_style_tag(content='.ntoast,.stpop,#wal{display:none!important}');g.wait_for_timeout(500);return b,c,g
tap=lambda g,a:g.evaluate("a=>{const x=[...document.querySelectorAll('#wapp [data-a]')].find(e=>e.dataset.a===a);x.click()}",a)
if __name__=='__main__':
    with sync_playwright() as p:
        b,c,g=start(p);F=[]
        def sh(n):
            g.wait_for_timeout(1300);g.screenshot(path=f'p_{n}.png');F.append(f'p_{n}.png')
        sh('home1');g.evaluate("document.querySelector('#wapp .sc').scrollTop=560");sh('home2');g.evaluate("document.querySelector('#wapp .sc').scrollTop=99999");sh('home3')
        for t,L in(('matches',['mt:res','mt:sc']),('awards',['aw:rank','aw:mile','aw:star','aw:card']),('news',[]),('more',[])):
            tap(g,'tab:'+t);sh(t)
            for a in L: tap(g,a);sh(a.replace(':','_'))
        g.evaluate("wcgOpenPlayer&&0");tap(g,'tab:awards');tap(g,'aw:rank');g.wait_for_timeout(500);tap(g,'player:Protham Sarker');sh('player')
        b.close()
        for k in range(0,len(F),5):
            f=F[k:k+5];w=Image.new('RGB',(400*5,844),'#444');[w.paste(Image.open(x).convert('RGB').resize((390,844)),(400*i,0)) for i,x in enumerate(f)];w.save(f'sh{k//5}.png')
        print(F)
