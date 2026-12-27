"""Tests /control/ with a fake Firebase. Run from the repo root with: python3 -m http.server 8765 (in the background)."""
import sys
from playwright.sync_api import sync_playwright
D={'players':[{'id':'a','name':'Antu','status':'approved','efId':'AAAA-1'},{'id':'b','name':'New Boy','status':'pending','efId':'BBBB-22'},{'id':'c','name':'antu','status':'approved','efId':'zz'}],
 'contacts':[{'id':'z','name':'<b>Zed</b>','email':'z@x.y'}],'clips':[],'checkins':[{'id':'x_a','d':'x','u':'a','at':{'seconds':1798360000}},{'id':'x_b','d':'x','u':'b','at':{'seconds':1798360100}}],'fixtures':[],'changes':[],'votes':[{'id':'redoan-md2-realdominion','c':{'Nh Rony':1}}],
 'feedback':[{'id':'f1','name':'Antu','kind':'idea','text':'<img src=x onerror=alert(1)> add sounds','at':{'seconds':1798185600}}]}
def fake(u,ver='true'):
    import json
    return '''export const initializeApp=()=>({}),getAuth=()=>({}),getFirestore=()=>({}),collection=(d,n)=>n,signOut=async()=>window.__cb(null),signInWithPopup=async()=>{};
export class GoogleAuthProvider{setCustomParameters(){}}
const D=%s;export const where=(a,o,v)=>v,query=(n,w)=>n;export const getDocs=async n=>({forEach:f=>D[n].forEach(x=>f({id:x.id,data:()=>x}))});
export const onAuthStateChanged=(a,f)=>{window.__cb=f;f(%s)};'''%(json.dumps(D),'null' if not u else '{email:"%s",emailVerified:%s}'%(u,ver))
out=sys.argv[1] if len(sys.argv)>1 else ''
F="@font-face{font-family:'Barlow Condensed';font-weight:800;src:url(/tools/potw/barlowcondensed-800-normal.ttf.woff2)}@font-face{font-family:Inter;font-weight:100 900;src:url(/tools/potw/inter-wght-normal.ttf.woff2)}"
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def P(u,w=390,h=844,s=1.5):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=s);g=c.new_page();g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.fulfill(body=fake(u),content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'}) if 'firebasejs' in r.request.url else r.abort())
        g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' and 'ERR_FAILED' not in m.text else None);g.on('dialog',lambda d:(er.append('XSS'),d.dismiss()));g.goto('http://localhost:8765/control/');g.add_style_tag(content=F);g.wait_for_timeout(2600);return g
    S=lambda g,n:out and g.screenshot(path=out+n+'.png',full_page=n.endswith('f'))
    for u in ('','someone@x.y'):
        g=P(u);print(repr(u),g.is_visible('#app'),g.inner_text('#lmsg'));S(g,'l'+str(len(u)))
    g=P('whitecowpubgteam@gmail.com');print(g.inner_text('#view')[:1500]);S(g,'homef');g.click('[data-week="0"]');print(g.inner_text('#tip'))
    for v in ('matches','players','todo','app','feedback'):
        g.click(f'nav [data-go={v}]');g.wait_for_timeout(900);print('##',v,g.evaluate('document.documentElement.scrollWidth-innerWidth'),g.inner_text('#view')[:500].replace('\n',' | '));S(g,v)
    g.click('[data-read]');print('read',g.locator('.tag.gold').count());g.click('nav [data-go=todo]');g.fill('#newn','Call Antu');g.click('#addn button');print('note',g.locator('[data-note]').count())
    for c in ('All','PESBD','TTSBD','EFOB'):
        g.click('nav [data-go=overview]');g.click(f'[data-com={c}]')
    g.click('#logout');g.wait_for_timeout(200);print('out',g.is_visible('#app'),len(g.inner_html('#view')))
    c=P('whitecowpubgteam@gmail.com',1360,900,1);S(c,'pcf');print(c.evaluate('document.documentElement.scrollWidth-innerWidth'),'errors',er)
