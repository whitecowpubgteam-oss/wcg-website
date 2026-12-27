import sys;sys.path.insert(0,'/tmp/ph')
exec(open('/tmp/ph/t.py').read().split('with P() as p:')[0])
with P() as p:
    b=p.chromium.launch()
    for w,l in((390,'en'),(320,'en'),(390,'bn')):
        g=page(b,adm,d,w)
        if g.locator('#wpu .x').count():g.click('#wpu .x');g.wait_for_timeout(400)
        if l=='bn':g.evaluate("document.querySelector('#langB [data-l=bn]').click()");g.wait_for_timeout(300)
        n=f'{l}{w}';g.screenshot(path=f'/tmp/ph/h{n}.png');a=g.locator('[data-cd]').first.inner_text();g.wait_for_timeout(2100);print(n,a,'->',g.locator('[data-cd]').first.inner_text(),'over',g.evaluate("[...document.querySelectorAll('#wapp .in *')].filter(x=>x.getBoundingClientRect().right>innerWidth+1&&!x.closest('.seg')&&!x.closest('svg')).length"))
        g.click('[data-a=find]');g.wait_for_timeout(300)
        for t in ('raj','legacy','zzzz','হাম'):g.fill('.fnd',t);g.wait_for_timeout(150);print(t,g.locator('.fo .dy').all_inner_texts(),g.locator('.fo .cd').count())
        g.fill('.fnd','dhaka');g.wait_for_timeout(500);g.screenshot(path=f'/tmp/ph/f{n}.png')
        g.fill('.fnd','raju');g.wait_for_timeout(200);g.locator('.fo [data-a^="player:"]').first.click();g.wait_for_timeout(500);print('player open',g.evaluate("!document.querySelector('.pcd').hidden"));g.go_back();g.wait_for_timeout(400);g.go_back();g.wait_for_timeout(400);print('home',g.evaluate("document.querySelectorAll('#wapp .p2').length"),g.errs)
        for t in('awards','matches','news'):g.click(f'[data-a="tab:{t}"]');g.wait_for_timeout(200);print(t,g.locator('#wapp .top button').count(),end=' ')
        print()
    # a timed first match
    g=page(b,adm,d);g.evaluate("()=>{const x=document.querySelector('#wpu .x');x&&x.click();window.FXM.fx.unshift(['EFOB',new Date(Date.now()+5400e3).toISOString().slice(0,16)+':00Z','WCG','Darkscore Empire','Test'])}");g.wait_for_timeout(200);g.click('[data-a="tab:news"]');g.click('[data-a="tab:home"]');g.wait_for_timeout(300);g.screenshot(path='/tmp/ph/timed.png')
    b.close()
