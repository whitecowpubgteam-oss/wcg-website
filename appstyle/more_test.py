"""Pictures of App > More for several players (local server on 8765). ap.py = helper from miles_test.py"""
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from ap import *
F=[]
def sh(g,n=''):
    g.wait_for_timeout(1100);f=f'/home/claude/miles/n{len(F)}.png';g.screenshot(path=f);F.append(f)
with sync_playwright() as p:
    for k in(dict(me='Romel Is Romeo'),dict(me='Protham Sarker'),dict(me='Shahadat Sikdar'),dict(me='Sanin Saadat'),dict(me='RiFaT UL IsLaM RiDoY'),dict(me=None),dict(me='Protham Sarker',light=True),dict(me='Nazmul Nayem',bn=True),dict(me='Mahadi Hassan Leon',w=320,h=640),dict(me='Nizamul Islam Ramim')):
        k.setdefault('h',800);b,g=op(p,**k);tap(g,'tab:more');sh(g)
        if k['me']=='Protham Sarker' and not k.get('light'):
            T=g.evaluate("[...document.querySelectorAll('#wapp .mr [data-a],#wapp .mst [data-a]')].map(e=>e.dataset.a)");print(T)
            g.evaluate("()=>{window.wcgSend=async(b,f)=>{window.__s=[f,b.size];return ''}}");tap(g,'mshare');g.wait_for_timeout(2500);print('share',g.evaluate('window.__s'))
            tap(g,'wcm:150');g.wait_for_timeout(700);print('to',g.evaluate("document.querySelector('#wapp .wcb h2').textContent"));tap(g,'tab:more');g.wait_for_timeout(400)
            tap(g,'thm');g.wait_for_timeout(500);print('light',g.evaluate("document.documentElement.classList.contains('alt')"));tap(g,'thm');tap(g,'lang');g.wait_for_timeout(700);print('bn',g.evaluate("localStorage.wcgLang"))
        print(k['me'],'content',g.evaluate("document.querySelector('#wapp .sc').scrollHeight+'/'+document.querySelector('#wapp .sc').clientHeight"));b.close()
W=Image.new('RGB',(5*396,2*806),'#666')
for i,f in enumerate(F): im=Image.open(f).convert('RGB');W.paste(im.resize((390,round(im.height*390/im.width))),(i%5*396,i//5*806))
W.save('/home/claude/miles/N.png')
