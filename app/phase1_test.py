
import sys;sys.path.insert(0,'/tmp/ph')
from base import *
import base
d=data();d['players']['adm'].update({'name':'Romel Is Romeo','efId':'BLJA-1','device':'I Pad Mini','availTimes':'After 12:00','avail':True,'form':'4-3-1-2','style':'Long Ball Counter','bio':'Founder','fb':'https://facebook.com/x'})
d['players']['adm'].pop('photo');d['players']['u1']['device']='I Pad Mini 6';d['players']['u1'].pop('photo')
adm={'uid':'adm','email':'whitecowpubgteam@gmail.com','emailVerified':True,'displayName':'x'};pl={'uid':'u1','email':'a@b.c','emailVerified':True,'displayName':'x'}
with P() as p:
    b=p.chromium.launch()
    def c(g,a):g.locator(f'[data-a="{a}"]:visible').last.click(timeout=6000);g.wait_for_timeout(450)
    def openp(u,w=390):
        g=page(b,u,d,w);
        if g.locator('#wpu .x').count():g.click('#wpu .x');g.wait_for_timeout(400)
        g.evaluate("window.wcgNoPop=1;window.__t=[];new MutationObserver(m=>m.forEach(x=>x.addedNodes.forEach(n=>n.className==='tst'&&__t.push(n.textContent)))).observe(document.getElementById('wapp'),{childList:true})")
        return g
    ov="[...document.querySelectorAll('#wapp .in *')].filter(x=>x.getBoundingClientRect().right>innerWidth+1&&!x.closest('.seg')&&!x.closest('svg')).length"
    for u,n in((adm,'adm'),(pl,'pl')):
        g=openp(u);g.screenshot(path=f'/tmp/ph/{n}-home.png')
        if n=='adm':
            c(g,'tab:matches');g.screenshot(path='/tmp/ph/up.png');c(g,'mt:res');g.screenshot(path='/tmp/ph/res.png');c(g,'rc:EFOB');g.screenshot(path='/tmp/ph/res2.png')
            c(g,'tab:awards');print('header buttons',g.locator('#wapp .top button').count())
            c(g,'co:COBEG');g.screenshot(path='/tmp/ph/rank.png');c(g,'aw:mile');g.screenshot(path='/tmp/ph/amile.png');c(g,'tab:news');c(g,'nw:Milestones');g.screenshot(path='/tmp/ph/nmile.png');print('news miles',g.locator('#wapp .in .nw,#wapp .in .xl').count(),g.locator('#wapp .in .bar').count())
            c(g,'tab:more');g.screenshot(path='/tmp/ph/more.png')
            for t in 'home matches awards news more'.split()*3:c(g,'tab:'+t)
            print('toasts after 15 tab changes',g.evaluate('__t'))
        c(g,'tab:more');c(g,'acct');g.wait_for_timeout(500);g.screenshot(path=f'/tmp/ph/{n}-p1.png')
        print(n,g.locator('#acBody').inner_text()[:420].replace('\n',' | '))
        h=g.evaluate("document.getElementById('acct').scrollHeight");g.set_viewport_size({'width':390,'height':min(4200,h)});g.wait_for_timeout(400);g.screenshot(path=f'/tmp/ph/{n}-full.png');g.set_viewport_size({'width':390,'height':860})
        g.click('.myedit summary');g.wait_for_timeout(700);h=g.evaluate("document.getElementById('acct').scrollHeight");print('overflow',g.evaluate("acct.scrollWidth-acct.clientWidth"));g.locator('#pF').screenshot(path=f'/tmp/ph/{n}-form.png')
        if n=='pl':
            g.fill('#pIgn','WCG Naz');g.click('#pF [type=submit]');g.wait_for_timeout(700);print('save',g.locator('#acMsg').inner_text(),g.evaluate("__D.players.u1.device"))
        else:
            g.click('#toAdm');g.wait_for_timeout(700);g.screenshot(path='/tmp/ph/admin.png');g.click('[data-ed=u1]');g.wait_for_timeout(500);g.screenshot(path='/tmp/ph/admed.png');g.click('.admed [type=submit]');g.wait_for_timeout(700);print('admin save',g.locator('#acMsg').inner_text())
        print(n,'errors',g.errs);g.close()
    g=openp(adm,320)
    for a in ['tab:matches','mt:res','tab:awards','co:COBEG','tab:news','nw:Milestones','tab:more','thm']:
        c(g,a);print(a,g.evaluate(ov),end=' ')
    c(g,'tab:matches');c(g,'mt:res');g.screenshot(path='/tmp/ph/l320res.png');c(g,'tab:more');c(g,'acct');g.wait_for_timeout(400);g.screenshot(path='/tmp/ph/l320p.png');print('acct320',g.evaluate("acct.scrollWidth-acct.clientWidth"),g.errs)
    g=openp(adm);g.evaluate("document.querySelector('#langB [data-l=bn]').click()");c(g,'tab:matches');c(g,'mt:res');g.screenshot(path='/tmp/ph/bn1.png');c(g,'tab:more');c(g,'acct');g.wait_for_timeout(500);g.evaluate("acct.scrollTop=430");g.wait_for_timeout(300);g.screenshot(path='/tmp/ph/bn2.png');print(g.errs)
    # pull to refresh
    g=openp(adm);g.evaluate("""()=>{const s=document.querySelector('#wapp .sc'),T=(k,y)=>{const t=new Touch({identifier:1,target:s,clientX:100,clientY:y});s.dispatchEvent(new TouchEvent(k,{touches:k==='touchend'?[]:[t],changedTouches:[t],cancelable:true,bubbles:true}))};window.__pull=()=>{T('touchstart',100);T('touchmove',130);T('touchmove',300);T('touchend',300)};__pull()}""");g.wait_for_timeout(6500);print('pull',g.evaluate('__t'))
    g.evaluate('__t.length=0;__pull()');c(g,'tab:news');g.wait_for_timeout(6500);print('pull then change tab',g.evaluate('__t'))
    b.close()
