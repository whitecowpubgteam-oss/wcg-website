"""Phase 3A test: viewer, countdown, search, player sheet + compare, share, vote bars. Needs the local server on 8765 and /tmp/ph/base.py."""
import sys,json;sys.path.insert(0,'/tmp/ph')
import base
from base import *
O='/tmp/p3/'
def D0():
    d=data();d['players']['adm'].update({'name':'Romel Is Romeo','device':'iPad Mini','form':'4-3-1-2','style':'Long Ball Counter'});d['players']['adm'].pop('photo');d['players']['u1'].pop('photo')
    d['votes']={'pesbd-dedicatedwarriors-2512':{'close':{'seconds':1798500000},'c':{'Rifat Hossain':3,'Al Easin':1,'Antu':0}}};return d
adm={'uid':'adm','email':'x@b.c','emailVerified':True,'displayName':'x'}
OV="[...document.querySelectorAll('#wapp .in *,#wapp .p2 *,.pcd *,.zv *')].filter(x=>x.getClientRects().length&&x.getBoundingClientRect().right>innerWidth+1&&!x.closest('.seg,.tcp,.zvs')&&!x.closest('svg')).map(x=>x.className+':'+x.textContent.slice(0,30)).slice(0,4)"
TOUCH="""([a,b,c,d])=>{const s=document.querySelector('.zvs'),f=(t,i,x,y)=>s.dispatchEvent(new PointerEvent(t,{pointerId:i,clientX:x,clientY:y,bubbles:true,pointerType:'touch'}));f('pointerdown',11,a,400);f('pointerdown',12,b,400);for(let i=1;i<=10;i++){f('pointermove',11,a+(c-a)*i/10,400);f('pointermove',12,b+(d-b)*i/10,400)}f('pointerup',11,c,400);f('pointerup',12,d,400)}"""
K="document.querySelector('.zv img').style.transform"
def run():
  with P() as p:
    b=p.chromium.launch()
    for w,l in((390,'en'),(390,'bn'),(320,'en'),(320,'bn')):
        t=f'{l}{w}';g=page(b,adm,D0(),w);print('=====',t)
        g.evaluate("window.__sh=[];")
        if g.locator('#wpu .x').count():g.click('#wpu .x');g.wait_for_timeout(400)
        g.evaluate("window.wcgNoPop=1")
        if l=='bn':g.evaluate("document.querySelector('#langB [data-l=bn]').click()");g.wait_for_timeout(300)
        S=lambda n:g.screenshot(path=f'{O}{t}-{n}.png');bk=lambda:(g.go_back(),g.wait_for_timeout(350))
        def c(a):g.locator(f'[data-a="{a}"]:visible').last.click(timeout=5000);g.wait_for_timeout(350)
        g.wait_for_timeout(200);S('home');print('home over',g.evaluate(OV),'countdowns',g.locator('[data-cd]').all_inner_texts())
        for m,n in((135,'2h'),(9,'soon'),(48,'48m'),(1900,'1d')):
            g.evaluate("m=>{window.FXM.fx=window.FXM.fx.filter(x=>x[2]!=='WCG T');window.FXM.fx.unshift(['EFOB',new Date(Date.now()+m*6e4+5e3).toISOString().slice(0,19)+'Z','WCG T','Undefeated Warriors United','Test Cup'])}",m)
            c('tab:news');c('tab:home');print(n,g.locator('[data-cd]').all_inner_texts(),g.evaluate(OV),end=' | ')
            if n in('2h','soon'):S('cd-'+n)
        g.evaluate("window.FXM.fx=window.FXM.fx.filter(x=>x[2]!=='WCG T')");print()
        for x in 'home matches awards news more'.split():c('tab:'+x);print(x,g.evaluate("[...document.querySelectorAll('#wapp .top button')].map(b=>b.dataset.a).join(' ')"),g.evaluate(OV),end=' ')
        print()
        # viewer
        c('tab:matches');c('mt:sc');g.locator('[data-a^="poster:mc/"]').first.click();g.wait_for_timeout(900);S('view');k0=g.evaluate(K);g.evaluate(TOUCH,[150,240,40,350]);k1=g.evaluate(K);S('view2')
        g.evaluate("()=>{const s=document.querySelector('.zvs'),f=(t,x,y)=>s.dispatchEvent(new PointerEvent(t,{pointerId:5,clientX:x,clientY:y,bubbles:true}));f('pointerdown',200,400);f('pointermove',260,460);f('pointerup',260,460)}");k2=g.evaluate(K)
        q=lambda:(g.mouse.click(120,300),g.mouse.click(120,300),g.wait_for_timeout(300));q();k3=g.evaluate(K);q();k4=g.evaluate(K);print('zoom',k0,'|pinch',k1,'|pan',k2,'|dbl',k3,'|dbl',k4)
        with g.expect_download() as dl:g.click('.zv [data-sv]')
        print('save',dl.value.suggested_filename,g.locator('.zvb p').inner_text())
        with g.expect_download() as dl:g.click('.zv [data-sh]')
        print('share without support ->',dl.value.suggested_filename,g.locator('.zvb p').inner_text())
        g.evaluate("()=>{navigator.canShare=()=>true;navigator.share=async x=>{__sh.push([x.files[0].name,x.files[0].type,x.files[0].size,x.text])}}");g.click('.zv [data-sh]');g.wait_for_timeout(300);print('share',g.evaluate('__sh'),g.evaluate(OV));bk();print('viewer closed',g.locator('.zv').count()==0,g.evaluate("sessionStorage.wcgAppTab"))
        g.locator('[data-a^="poster:mc/"]').first.click();g.wait_for_timeout(300);g.click('.zv [data-x]');g.wait_for_timeout(500);print('x closes',g.locator('.zv').count()==0,'tab',g.evaluate('sessionStorage.wcgAppTab'))
        # search
        c('tab:awards');c('find');S('find0');T={}
        for z in('raj','dark','cobeg','legacy','efob','zzzz','হাম','rifat hossain'):
            g.fill('.fnd',z);ms=g.evaluate("()=>{const t=performance.now();document.querySelector('.p2 .fnd').dispatchEvent(new Event('input'));return Math.round(performance.now()-t)}");g.wait_for_timeout(80);print(z,g.locator('.fo .dy').all_inner_texts(),g.locator('.fo .cd,.fo .lgs .aw').count(),str(ms)+'ms',g.evaluate(OV))
            if z in('dark','raj','cobeg'):S('find-'+z)
        g.fill('.fnd','dark');g.wait_for_timeout(100);g.locator('.fo [data-a^="opp:"]').first.click();g.wait_for_timeout(400);S('opp');print('opp',g.locator('.p2h h2').last.inner_text(),g.evaluate(OV));bk()
        g.locator('.fo .tp').last.click();g.wait_for_timeout(400);print('row opens',g.locator('.p2h h2').last.inner_text(),'marked',g.locator('.p2 .hi').count());bk()
        g.fill('.fnd','cobeg');g.wait_for_timeout(100);c('league:COBEG');S('league');print('league',g.evaluate(OV));c('lgm:COBEG');print('all results',g.locator('#wapp .in .rs').count(),g.locator('#wapp .p2').count());c('find');g.fill('.fnd','gkec');c('league:GKEC');c('lgr:GKEC');print('rank',g.locator('#wapp .in .seg.c2 .on').inner_text())
        # player + compare
        c('co:WCG');g.locator('#wapp .in [data-a^="player:"]').first.click();g.wait_for_timeout(500);S('player');print('player',g.locator('.pvx').inner_text().replace('\n',' '),g.evaluate(OV))
        g.click('[data-cm]');g.wait_for_timeout(400);S('pick');g.fill('.p2 .fnd','raju');g.locator('.p2 [data-p]:visible').first.click();g.wait_for_timeout(400);S('cmp');g.evaluate("document.querySelector('.p2 .p2b').scrollTop=520");g.wait_for_timeout(200);S('cmp2');print('compare',g.locator('.p2 .cd').nth(1).inner_text().replace('\n',' '),g.evaluate(OV))
        g.click('[data-again]');g.wait_for_timeout(200);print('again',g.locator('.p2 [data-p]').count());bk();print('back to sheet',g.evaluate("getComputedStyle(document.querySelector('.pcd')).display"),g.locator('.pvx').count());g.click('[data-cd2]');g.wait_for_timeout(900);print('card share btn',g.evaluate("!document.querySelector('#shPrev .sh').hidden"));g.click('#shPrev .x');bk();print('sheet closed',g.evaluate("document.querySelector('.pcd').hidden"))
        c('find');g.fill('.fnd','romel');g.locator('.fo [data-a^="player:"]').first.click();g.wait_for_timeout(500);S('romel');print('romel',g.locator('.pvx').inner_text().replace('\n',' '));bk();bk()
        # card share
        c('aw:card');g.wait_for_timeout(1200);S('card');g.evaluate('__sh.length=0');g.click('[data-sh]');g.wait_for_timeout(1500);print('card',g.evaluate('__sh'))
        g.evaluate("()=>{navigator.share=async()=>{throw new DOMException('x','NotAllowedError')}}")
        with g.expect_download() as dl:g.click('[data-sh]')
        print('fallback',dl.value.suggested_filename);g.wait_for_timeout(200);print(g.locator('.tcm').first.inner_text())
        # vote
        c('tab:matches');c('mt:sc');c('vote:0');S('vote0');print('before vote bars',g.locator('.fvg').count());g.locator('.fvi').nth(1).click();g.wait_for_timeout(900);S('vote1');print('after',g.locator('.fvg').count(),g.locator('.fvt').inner_text(),g.locator('.fvm').inner_text(),g.evaluate("[...document.querySelectorAll('.fvi')].slice(0,3).map(x=>x.innerText.replace(/\\n/g,' '))"))
        g.evaluate("()=>{const v=__D.votes['pesbd-dedicatedwarriors-2512'];v.c={...v.c,Antu:9}}");g.wait_for_timeout(15500 if t=='en390' else 10);print('live' ,g.locator('.fvi').first.inner_text().replace('\n',' '))
        print('ERRORS',g.errs);g.close()
    b.close()
if __name__=='__main__':run()
