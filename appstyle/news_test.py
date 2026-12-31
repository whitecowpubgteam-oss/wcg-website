"""Pictures of App > News: /tmp/N.png"""
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from ap import *
F=[]
def sh(g): g.wait_for_timeout(1300);f=f'/tmp/nw{len(F)}.png';g.screenshot(path=f);F.append(f)
end=lambda g:g.evaluate("document.querySelector('#wapp .sc').scrollTop=99999")
TX="[...document.querySelectorAll('#wapp .nzz [data-a]')].map(e=>e.dataset.a+' '+e.innerText.replace(/\\n+/g,' | ')).join('\\n')"
with sync_playwright() as p:
    for k in(dict(w=411,me='Shojib Hossain'),dict(w=390,light=True),dict(w=320,h=900,bn=True)):
        k.setdefault('h',1150);b,g=op(p,**k);tap(g,'tab:news');sh(g)
        print('wide',g.evaluate("(()=>{const s=document.querySelector('#wapp .sc');return s.scrollWidth-s.clientWidth})()"))
        if k['w']==411:
            print(g.evaluate(TX))
            g.evaluate("(()=>{const s=document.querySelector('#wapp .nzx');s.style.scrollBehavior='auto';s.scrollLeft=s.children[1].offsetLeft-16})()");sh(g);print('dot',g.evaluate("[...document.querySelectorAll('#wapp .nzo i')].findIndex(x=>x.className)"));end(g);sh(g)
        for t in('Milestones','Posters','Club'):
            tap(g,'nw:'+t);sh(g)
            if t!='Posters' and k['w']==411: print(t,g.evaluate(TX))
        if k['w']==411:
            tap(g,'nw:Posters');tap(g,'np:we');g.wait_for_timeout(500);print('weekly',g.evaluate("document.querySelectorAll('#wapp .nzg .aw').length"))
            tap(g,'nw:All');g.wait_for_timeout(300);tap(g,'news:0');g.wait_for_timeout(900);sh(g)
        b.close()
W=Image.new('RGB',(5*417,3*1156),'#666')
for i,f in enumerate(F): im=Image.open(f).convert('RGB');W.paste(im.resize((411,round(im.height*411/im.width))).crop((0,0,411,1150)),(i%5*417,i//5*1156))
W.save('/tmp/N.png')
