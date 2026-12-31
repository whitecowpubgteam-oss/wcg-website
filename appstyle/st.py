import look,json
from look import *
from PIL import Image
def op(p,mod='',light=False,w=390,h=844):
    b=p.chromium.launch();c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block');g=c.new_page()
    g.on('pageerror',lambda e:print('ERR',str(e)[:150]))
    g.add_init_script("localStorage.setItem('wcgIn','1');"+("localStorage.setItem('wcgAppLook','light');" if light else '')+"localStorage.setItem('wcgAppMe',%s)"%json.dumps(json.dumps(dict(adm=False,name='Protham Sarker',ok=True,prof='approved',photo=''))))
    body=P.replace('const fx=()=>{try{return wcgFixtures()}','const fx=()=>{try{'+(mod or 'return wcgFixtures()')+'}') if mod else P
    g.route('**/*',lambda r:r.fulfill(body=body,content_type='text/html') if r.request.resource_type=='document' and 'localhost' in r.request.url else (r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('data:') else r.abort()))
    g.goto('http://localhost:8765/?apptest',wait_until='load');g.wait_for_timeout(4300)
    if g.query_selector('#wpu'): g.go_back();g.wait_for_timeout(700)
    g.add_style_tag(content='.ntoast,.stpop,#wal{display:none!important}');g.wait_for_timeout(800);return b,g
if __name__=='__main__':
  with sync_playwright() as p:
    F=[]
    b,g=op(p);print(g.evaluate("JSON.stringify(wcgFixtures()[0])"))
    N=g.evaluate("SQ.filter(n=>wcgCut[n])") if g.evaluate("typeof SQ!='undefined'") else []
    tap(g,'tab:more');g.wait_for_timeout(300);tap(g,'squad');g.wait_for_timeout(900);g.evaluate("document.querySelectorAll('#wapp .sc').forEach(e=>e.scrollTop=2600)")
    g.wait_for_timeout(900);g.screenshot(path='s_sq.png');F.append('s_sq.png')
    for n in('Raiyan Zaman','Touhidul Islam Roudra','Montasir Masud Sajal','Md Rahat Khan','Noor Alam Sajid','ওয়াসিফ সাবাব','Al Easin','Showroar Islam Shajib'):
        tap(g,'player:'+n);g.wait_for_timeout(1300);f=f's_{len(F)}.png';g.screenshot(path=f);F.append(f);g.go_back();g.wait_for_timeout(700)
    b.close()
    for m,l in(("return []",0),("const L=wcgFixtures();L[0]={...L[0],live:true,today:true,timed:true};return L",0),("const L=wcgFixtures();L[0]={...L[0],today:true,timed:true};return L",0),("const L=wcgFixtures();L[0]={...L[0],today:true,timed:true};return L",1)):
        b,g=op(p,m,l);f=f's_{len(F)}.png';g.screenshot(path=f);F.append(f);b.close()
    b,g=op(p,'',0,320,640);tap(g,'tab:awards');g.wait_for_timeout(1200);g.screenshot(path='s_tk.png');F.append('s_tk.png');b.close()
    W=Image.new('RGB',(7*366,2*782),'#555')
    for i,f in enumerate(F): im=Image.open(f).convert('RGB');W.paste(im.resize((360,round(im.height*360/im.width))),(i%7*366,i//7*782))
    W.save('S.png')
