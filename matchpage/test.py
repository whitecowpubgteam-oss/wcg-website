"""Screens of the app Matches page: python3 tools/matchpage/test.py [d|l|b|s]"""
import sys;sys.path.insert(0,'/home/claude/wcg-website/tools/appstyle')
from playwright.sync_api import sync_playwright
from PIL import Image
import ap
V=dict(d={},l=dict(light=True),b=dict(bn=True),s=dict(w=320))
with sync_playwright() as p:
    for v in(sys.argv[1] if len(sys.argv)>1 else 'dlbs'):
        P=[];b,g=ap.op(p,h=2300,me='S M Taj Ahmed',**V[v])
        def s(n):
            g.wait_for_timeout(1000);g.screenshot(path=f'/tmp/mt_{v}{n}.png');P.append(Image.open(f'/tmp/mt_{v}{n}.png').convert('RGB'));o=g.evaluate("[...document.querySelectorAll('#wapp .wr *')].filter(x=>x.offsetParent&&!x.matches('img,.seg *')&&x.scrollWidth>x.clientWidth+1&&getComputedStyle(x).overflow!='visible'&&getComputedStyle(x).textOverflow!='ellipsis').map(x=>x.className+':'+x.textContent.slice(0,30)).slice(0,5)");w=g.evaluate('document.documentElement.scrollWidth');print(v,n,w,o)
        ap.tap(g,'tab:matches');g.wait_for_timeout(500);s('1up')
        ap.tap(g,'mt:res');s('2res');ap.tap(g,'mt:sc');s('3sc')
        ap.tap(g,g.evaluate("document.querySelector('#wapp .mph.big').dataset.a"));s('4one')
        im=Image.new('RGB',(sum(i.width+16 for i in P),max(i.height for i in P)),'#888');x=0
        for i in P:im.paste(i,(x,0));x+=i.width+16
        im.resize((im.width//2,im.height//2)).save(f'/tmp/mt_{v}.png')
        if v=='d':
            with g.expect_download(timeout=15000) as d:g.evaluate("document.querySelector('[data-mr]').click()")
            d.value.save_as('/tmp/share.png')
            g.go_back();g.wait_for_timeout(700);print('back ok',g.evaluate("!document.querySelector('#wapp .p2')&&document.querySelector('#wapp .seg .on').textContent"))
            ap.tap(g,'mt:up');g.wait_for_timeout(400);k=g.evaluate("[...document.querySelectorAll('.mpw .aw:not(:disabled)')][1].dataset.a");ap.tap(g,k);g.wait_for_timeout(500);print(k,g.evaluate("document.querySelectorAll('.mpr').length+' rows, '+document.querySelector('.mps>b').textContent"))
        b.close()
