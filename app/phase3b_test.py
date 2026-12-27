"""Phase 3B test: check-in, public rating. Same needs as phase3_test.py."""
from phase3_test import *
base.FS=base.FS.replace("export const setDoc=async(r,d)=>{W.push(['set',r.c,r.i,JSON.stringify(d).slice(0,300)]);(D[r.c]=D[r.c]||{})[r.i]=d};",
"""const LS=globalThis.__LS=globalThis.__LS||[];export const onSnapshot=(r,f)=>{const o=()=>f(snap(r.i,(D[r.c]||{})[r.i]));LS.push(o);setTimeout(o,50);return()=>LS.splice(LS.indexOf(o),1)};
export const setDoc=async(r,d,m)=>{if(globalThis.__fail)throw new Error('permission');W.push(['set',r.c,r.i,JSON.stringify(d).slice(0,300)]);const t=D[r.c]=D[r.c]||{},q={...(m?t[r.i]:{}),...d};for(const k in q)if(q[k]&&q[k].__inc!=null)q[k]=(((t[r.i]||{})[k])||0)+q[k].__inc;t[r.i]=q;LS.forEach(o=>o())};""")
globals()['FS']=base.FS
def go():
  with P() as p:
    b=p.chromium.launch()
    for w,l in((390,'en'),(390,'bn'),(320,'en'),(320,'bn')):
        t=f'{l}{w}';d=D0();print('=====',t)
        g=page(b,adm,d,w);DAY=g.evaluate("new Date(Date.now()+6*36e5).toISOString().slice(0,10)")
        if g.locator('#wpu .x').count():g.click('#wpu .x');g.wait_for_timeout(400)
        g.evaluate("window.wcgNoPop=1")
        if l=='bn':g.evaluate("document.querySelector('#langB [data-l=bn]').click()");g.wait_for_timeout(300)
        S=lambda n:g.screenshot(path=f'{O}b-{t}-{n}.png');T=lambda:g.locator('.ci').inner_text().replace('\n',' | ')
        print('start',T(),g.evaluate(OV));S('off')
        g.evaluate("d=>{__D.ready={[d]:{n:11}};__LS.forEach(o=>o())}",DAY);g.wait_for_timeout(200);print('11 others',T())
        g.click('[data-a=ci]');g.wait_for_timeout(500);print('on',T(),g.evaluate(OV),g.locator('.tst').all_inner_texts(),g.evaluate("__W.slice(-2)"));S('on')
        g.evaluate("d=>{__D.ready={[d]:{n:15}};__LS.forEach(o=>o())}",DAY);g.wait_for_timeout(200);print('live',T())
        g.click('[data-a="tab:news"]');g.click('[data-a="tab:home"]');g.wait_for_timeout(100);print('after tabs',T());g.click('[data-a=ci]');g.wait_for_timeout(500);print('off',T(),g.evaluate("__W.slice(-2)"))
        g.evaluate("window.__fail=1");g.click('[data-a=ci]');g.wait_for_timeout(400);print('save fails',T(),g.locator('.tst').last.inner_text());g.evaluate("window.__fail=0")
        g.evaluate("window.FXM.fx.unshift(['EFOB',new Date(Date.now()+75e5).toISOString().slice(0,19)+'Z','WCG','Undefeated Warriors United','Test Cup'])");g.click('[data-a="tab:news"]');g.click('[data-a="tab:home"]');g.wait_for_timeout(200);S('timed');print('timed',g.evaluate(OV),'hero',g.evaluate("Math.round(document.querySelector('#wapp .hero').offsetHeight)"))
        # rating
        g.click('[data-a="tab:awards"]');g.locator('#wapp .in [data-a^="player:"]').first.click();g.wait_for_timeout(500);print('sheet',g.locator('.pvx .rbd').get_attribute('aria-label'),g.evaluate(OV));S('sheet');g.click('[data-cm]');g.locator('.p2 [data-p]').nth(4).click();g.wait_for_timeout(300);S('cmp');print('cmp',g.locator('.p2 .cw').first.inner_text().replace('\n',' '),g.evaluate(OV));g.go_back();g.wait_for_timeout(300);g.go_back();g.wait_for_timeout(300)
        R=g.evaluate("wcgSquadNames().map(n=>{const i=wcgTC.info(n);return [n,i.p,i.sc,i.rated]})");lo=[r for r in R if not r[3]];print('unrated',lo,'bad',[r for r in R if (r[1]>=5)!=r[3]])
        if lo:g.click('[data-a=find]');g.fill('.fnd',lo[0][0]);g.wait_for_timeout(200);g.locator('.fo [data-a^="player:"]').first.click();g.wait_for_timeout(400);S('new');g.click('[data-cm]');g.locator('.p2 [data-p]').nth(2).click();g.wait_for_timeout(300);S('newcmp');print('new cmp',g.locator('.p2 .cw').first.inner_text().replace('\n',' '))
        print('header',g.evaluate("[...document.querySelectorAll('#wapp .in .top button')].map(b=>b.dataset.a).join(' ')"),'ERR',g.errs);g.close()
    # other people
    for n,u,pt in(('no login',None,0),('waiting',{'uid':'u2','email':'q@b.c','emailVerified':True,'displayName':'Raju'},0)):
        g=page(b,u,D0(),390);
        if g.locator('#wpu .x').count():g.click('#wpu .x');g.wait_for_timeout(400)
        g.evaluate("window.wcgNoPop=1");g.click('[data-a=ci]');g.wait_for_timeout(500);print(n,g.locator('.ci').inner_text().replace('\n',' | '),'login open',g.evaluate("!document.getElementById('acct').hidden"),g.locator('.tst').all_inner_texts(),'writes',g.evaluate("(window.__W||[]).filter(x=>/check|ready/.test(x[1])).length"),g.errs);g.close()
    b.close()
if __name__=='__main__':go()
