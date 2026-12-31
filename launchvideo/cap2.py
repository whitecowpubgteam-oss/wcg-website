import sys;sys.path.insert(0,'/home/claude/wcg-website/tools/appstyle')
from ap import *
with sync_playwright() as p:
    b,g=op(p,411,862,me='Protham Sarker')
    for a in('tab:awards','aw:card'): tap(g,a);g.wait_for_timeout(700)
    for n,t in(('card2','White'),('card3','Bangladesh'),('card4','Side stats')):
        g.evaluate("t=>[...document.querySelectorAll('#wapp button')].find(b=>b.textContent.trim()===t).click()",t);g.wait_for_timeout(1600);g.screenshot(path=f's/{n}_0.jpg',type='jpeg',quality=88)
    b.close()
