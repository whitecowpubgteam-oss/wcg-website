import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from ap import *
F=[]
def sh(g):
    g.wait_for_timeout(1100);f=f'/tmp/r{len(F)}.png';g.screenshot(path=f);F.append(f)
def co(g,c): g.evaluate("c=>[...document.querySelectorAll('#wapp [data-a]')].find(e=>e.dataset.a==='co:'+c).click()",c)
with sync_playwright() as p:
    b,g=op(p,390,900,me='Romel Is Romeo');tap(g,'aw:rank');sh(g)
    for c in('eFCOB','COBEG','ECOB','eKickHub','EFOB'): co(g,c);sh(g)
    tap(g,'rk:cl');sh(g);tap(g,'lgr:EFOB');g.wait_for_timeout(500);print('club tap ->',g.evaluate("document.querySelector('#wapp .c2 .on').textContent"));b.close()
    b,g=op(p,390,900,light=True);tap(g,'aw:rank');sh(g);co(g,'GKEC');g.evaluate("document.querySelector('#wapp .sc').scrollTop=400");sh(g);tap(g,'rk:cl');sh(g);b.close()
    b,g=op(p,390,900,bn=True);tap(g,'aw:rank');sh(g);tap(g,'rk:cl');sh(g);b.close()
    b,g=op(p,320,640);tap(g,'aw:rank');sh(g);g.evaluate("document.querySelector('#wapp .sc').scrollTop=420");sh(g);b.close()
    b,g=op(p,390,844);tap(g,'aw:mile');g.wait_for_timeout(600);print('names',g.evaluate("[...document.querySelectorAll('#wapp .wcb span')].map(e=>e.textContent)"));b.close()
W=Image.new('RGB',(7*396,2*906),'#666')
for i,f in enumerate(F): im=Image.open(f).convert('RGB');W.paste(im.resize((390,round(im.height*390/im.width))),(i%7*396,i//7*906))
W.resize((2376,1553)).save('/tmp/R.png')
