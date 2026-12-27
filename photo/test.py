"""Photo page test with a pretend database (nothing is sent)."""
import json,base64
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();er=[]
    for w in(390,320):
        c=b.new_context(viewport={'width':w,'height':844},is_mobile=True,has_touch=True);g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));S=[];mode={'v':'first409'}
        def rt(r):
            if 'firestore' in r.request.url and r.request.method=='POST':
                S.append((r.request.url.split('?')[1][:18],json.loads(r.request.post_data)))
                if mode['v']=='net':return r.abort()
                return r.fulfill(status=409 if len(S)==1 or mode['v']=='full' else 200,headers={'access-control-allow-origin':'*'},body='{}')
            r.continue_() if 'localhost' in r.request.url else (r.fulfill(status=204,headers={'access-control-allow-origin':'*','access-control-allow-headers':'*'}) if r.request.method=='OPTIONS' else r.abort())
        g.route('**/*',rt);g.goto('http://localhost:8765/photo/');g.wait_for_timeout(500);ov=lambda:g.evaluate('document.documentElement.scrollWidth-innerWidth')
        a=[ov()];g.click('summary');a.append(ov());g.fill('#cCOBEG','Romel Bhai');g.fill('#cGKEC','ID 12');g.screenshot(path=f'/tmp/ph2/ph{w}.png',full_page=True)
        g.set_input_files('#fl','/tmp/ph2/big.jpg');g.wait_for_timeout(1500);g.select_option('#nm','Khan Arif');g.check('#ag')
        mode['v']='net';g.click('#go');g.wait_for_timeout(2500);print('no internet:',g.inner_text('#er'),g.inner_text('#go'));S.clear();mode['v']='first409'
        g.click('#lg');a.append(ov());g.click('#lg');g.click('#go');g.wait_for_timeout(2500);f=S[-1][1]['fields'];im=base64.b64decode(f['photo']['stringValue'][23:])
        from PIL import Image;import io
        print(w,[s[0] for s in S],f['name'],f['ids'],len(f['photo']['stringValue']),Image.open(io.BytesIO(im)).size,'|',g.inner_text('#tm'),a+[ov()])
        g.click('#ag2');print('reset',g.is_disabled('#go'),repr(g.input_value('#cCOBEG')));c.close()
    print('errors',er);b.close()
