import json,sys
from playwright.sync_api import sync_playwright
from PIL import Image
F=[]
def op(p,w=390,h=1000,light=False,bn=False,me='Protham Sarker'):
    b=p.chromium.launch();c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block');g=c.new_page()
    g.on('pageerror',lambda e:print('ERR',str(e)[:200]));g.on('console',lambda m:print('CON',m.text[:200]) if 'app screen' in m.text else 0)
    g.add_init_script("localStorage.setItem('wcgIn','1');"+("localStorage.setItem('wcgLang','bn');" if bn else '')+("localStorage.setItem('wcgAppLook','light');" if light else '')+"localStorage.setItem('wcgAppMe',%s)"%(json.dumps(json.dumps(dict(adm=False,name=me,ok=True,prof='approved',photo=''))) if me else "'null'"))
    g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('data:') else r.abort())
    g.goto('http://localhost:8765/?apptest',wait_until='load');g.wait_for_timeout(4300)
    if g.query_selector('#wpu'): g.go_back();g.wait_for_timeout(700)
    g.add_style_tag(content='.ntoast,.stpop,#wal{display:none!important}');tap(g,'tab:awards');g.wait_for_timeout(400);tap(g,'aw:mile');g.wait_for_timeout(1100);return b,g
tap=lambda g,a:g.evaluate("a=>[...document.querySelectorAll('#wapp [data-a]')].find(e=>e.dataset.a===a).click()",a)
def sh(g): g.wait_for_timeout(900);f=f'/home/claude/miles/m{len(F)}.png';g.screenshot(path=f);F.append(f)
with sync_playwright() as p:
    b,g=op(p);sh(g)
    for t in(50,150,200,300): tap(g,f'wc:{t}');sh(g)
    b.close()
    b,g=op(p,light=True,me=None);sh(g);tap(g,'wc:100');sh(g);b.close()
    b,g=op(p,bn=True);sh(g);b.close();b,g=op(p,320,640);sh(g)
    r=g.evaluate("(()=>{const x=document.elementFromPoint(160,430).closest('[data-a]');return x&&x.dataset.a})()");print('tap middle ->',r);b.close()
W=Image.new('RGB',(5*396,2*1006),'#666')
for i,f in enumerate(F): im=Image.open(f).convert('RGB');W.paste(im.resize((390,round(im.height*390/im.width))),(i%5*396,i//5*1006))
W.save('/home/claude/miles/T.png')
