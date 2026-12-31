import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from ap import *
F=[]
with sync_playwright() as p:
    for k in(dict(me='Romel Is Romeo'),dict(light=True),dict(bn=True),dict(me=None),dict(w=320,h=640),dict(w=430,h=932)):
        b,g=op(p,**k);tap(g,'tab:home');g.wait_for_timeout(1000);f=f'/tmp/h{len(F)}.png';g.screenshot(path=f);F.append(f)
        if len(F)==1:
            for x,y in((195,100),(195,300)): print((x,y),g.evaluate("([x,y])=>{const q=document.elementFromPoint(x,y).closest('[data-a]');return q&&q.dataset.a}",[x,y]))
            tap(g,g.evaluate("document.querySelector('.wkt').dataset.a"));g.wait_for_timeout(900);print('opens',g.evaluate("(document.querySelector('#wapp ~ *:not([hidden]) img,.wpg img')||{}).src"));g.screenshot(path='/tmp/hp.png')
        b.close()
W=Image.new('RGB',(7*396,844),'#666')
for i,f in enumerate(F+['/tmp/hp.png']): im=Image.open(f).convert('RGB');W.paste(im.resize((390,round(im.height*390/im.width))),(i*396,0))
W.save('/tmp/H.png')
