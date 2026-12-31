import sys;sys.path.insert(0,'/home/claude/wcg-website/tools/appstyle')
from ap import *
F=[]
with sync_playwright() as p:
    for w,h in((411,840),(320,640)):
        b,g=op(p,w,h,me='Romel Is Romeo');tap(g,'tab:home');g.wait_for_timeout(700)
        for S in(None,['mdraju','romel','mdnipusheikh'],['prothamsarker','fazlerabby2','antu']):
            if S and w==320: continue
            if S:
                # same maths, other players, to see that next weeks look fine too
                src=open('/home/claude/wcg-website/index.html',encoding='utf-8').read();i=src.index('const HDS=');j=src.index('\nfunction home()',i)
                g.evaluate("([c,S])=>{const f=new Function(c+';return headFit')();S.forEach((k,i)=>{const o=document.querySelector('#wapp .sth .p'+i);o.src='cut/'+k+'.webp';const d=document.createElement('div');d.innerHTML='<i'+f(k,i)+'></i>';o.style.cssText=d.firstChild.style.cssText})}",[src[i:j],S]);g.wait_for_timeout(700)
            f=f'/tmp/b{len(F)}.png';g.screenshot(path=f);F.append(f)
        b.close()
W=Image.new('RGB',(4*620,1260),'#666')
for i,f in enumerate(F): im=Image.open(f).convert('RGB');W.paste(im.resize((610,round(im.height*610/im.width))),(i*620,0))
W.save('/tmp/B.png')
