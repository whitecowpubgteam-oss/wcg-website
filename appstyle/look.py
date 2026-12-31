import shots,sys,json
from shots import *
from PIL import Image
def run(p,tag,light=False,w=390,h=844,login=True,bn=False):
    b=p.chromium.launch();c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block');g=c.new_page();er=[]
    g.on('pageerror',lambda e:er.append(str(e)[:150]))
    g.add_init_script("localStorage.setItem('wcgIn','1');"+("localStorage.setItem('wcgLang','bn');" if bn else '')+("localStorage.setItem('wcgAppLook','light');" if light else '')+"localStorage.setItem('wcgAppMe',%s)"%(json.dumps(json.dumps(dict(adm=False,name='Protham Sarker',ok=True,prof='approved',photo=''))) if login else "'null'"))
    g.route('**/*',lambda r:r.fulfill(body=P,content_type='text/html') if r.request.resource_type=='document' and 'localhost' in r.request.url else (r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('data:') else r.abort()))
    g.goto('http://localhost:8765/?apptest',wait_until='load');g.wait_for_timeout(4300)
    if g.query_selector('#wpu'): g.go_back();g.wait_for_timeout(700)
    g.add_style_tag(content='.ntoast,.stpop,#wal{display:none!important}');g.wait_for_timeout(400);F=[]
    def sh(n):
        g.wait_for_timeout(1100);f=f'l_{tag}_{n}.png';g.screenshot(path=f);F.append(f)
    sc=lambda y:g.evaluate("y=>document.querySelector('#wapp .sc').scrollTop=y",y)
    sh('home');sc(600);sh('home2');sc(99999);sh('home3')
    for t,L in(('matches',['mt:res','mt:sc']),('awards',['aw:rank','aw:mile','aw:star','aw:card']),('news',[]),('more',[])):
        tap(g,'tab:'+t);sh(t)
        for a in L: tap(g,a);sh(a.replace(':','_'))
    tap(g,'tab:more');g.wait_for_timeout(400)
    for a in('squad','votes'):
        tap(g,a);sh(a);g.go_back();g.wait_for_timeout(700)
    tap(g,'tab:awards');tap(g,'aw:rank');g.wait_for_timeout(500);tap(g,'player:Protham Sarker');sh('player');g.evaluate("(document.querySelector('.pcb')||document.querySelector('.pcd')).scrollTop=450");sh('player2')
    b.close();print(tag,er,len(F))
    N=9;H=round(300*h/w);W=Image.new('RGB',(N*306,-(-len(F)//N)*(H+6)),'#555')
    for i,f in enumerate(F): W.paste(Image.open(f).convert('RGB').resize((300,H)),(i%N*306,i//N*(H+6)))
    W.save(f'L_{tag}.png')
if __name__=='__main__':
    with sync_playwright() as p:
        for a in sys.argv[1:]: run(p,a,**{'dark':{},'light':dict(light=True),'small':dict(w=320,h=640),'smalll':dict(w=320,h=640,light=True),'bn':dict(bn=True),'out':dict(login=False)}[a])
