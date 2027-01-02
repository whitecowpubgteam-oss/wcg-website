from playwright.sync_api import sync_playwright
from PIL import Image
A=["--host-resolver-rules=MAP * 127.0.0.1:9, EXCLUDE localhost"]
def me(n,st,em='a@b.c'):
    return "()=>{window.wcgMe={user:{uid:'u1',email:%r,emailVerified:true,displayName:'x'},mine:%s};localStorage.wcgIn='1';dispatchEvent(new CustomEvent('wcg-me'))}"%(em,"null" if not st else "{name:%r,status:%r}"%(n,st))
INF="()=>{const b=document.querySelector('#pcBody'),v=b.innerText;return {open:!document.querySelector('.pcd').hidden,lock:!!b.querySelector('.lkw'),t:(b.querySelector('.lkc h4')||{}).textContent,stats:/Win rate/i.test(v),card:!!b.querySelector('#pcShare'),dl:b.querySelectorAll('a[download]').length,links:b.querySelectorAll('.pstar a').length,cards:b.querySelectorAll('.pstar img').length,cd2:!!b.querySelector('[data-cd2]'),cm:!!b.querySelector('[data-cm]')}}"
with sync_playwright() as s:
    b=s.chromium.launch(args=A);S=[]
    for app in (0,1):
        for lang in ('en','bn') if not app else ('en',):
            c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.5);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:150]))
            g.add_init_script("localStorage.wcgLang='%s'"%lang)
            g.goto('http://localhost:8765/'+('?apptest' if app else ''),wait_until='domcontentloaded');g.wait_for_timeout(4500)
            if lang=='bn':g.evaluate("()=>{const x=document.querySelector('#langB [data-l=bn]')||[...document.querySelectorAll('button')].find(x=>x.textContent.trim()=='বাংলা');x&&x.click()}");g.wait_for_timeout(1500)
            op=lambda n:(g.evaluate("n=>{const d=document.querySelector('.pcd .pcx');if(!document.querySelector('.pcd').hidden)d.click()}",n),g.wait_for_timeout(900),g.evaluate("n=>{const b=document.createElement('button');b.className='aw';b.dataset.a='player:'+n;if(%d){document.querySelector('#wapp .in,#wapp .sc').append(b);b.click();b.remove()}else wcgOpenPlayer(n)}"%app,n),g.wait_for_timeout(900))
            def shot(t):f=f'/tmp/fx/g{len(S)}.png';g.screenshot(path=f);S.append(f)
            op('Antu');print(app,lang,'GUEST',g.evaluate(INF));shot('guest')
            if lang=='bn':c.close();continue
            print('  motm share buttons shown',g.evaluate("[...document.querySelectorAll('.moshare')].filter(x=>!x.hidden).length"))
            g.evaluate(me('Antu','approved'));g.wait_for_timeout(700);print('  unlock while open',g.evaluate(INF))
            op('Antu');print('  OWN',g.evaluate(INF));shot('own')
            op('Md. Raju');print('  OTHER',g.evaluate(INF));shot('other');print('  motm own',g.evaluate("[...document.querySelectorAll('.moshare')].filter(x=>!x.hidden).length"))
            g.evaluate(me('Antu','pending'));g.wait_for_timeout(600);op('Antu');print('  PENDING',g.evaluate(INF))
            g.evaluate(me('',''));g.wait_for_timeout(300);op('Antu');print('  NOPROFILE',g.evaluate(INF))
            g.evaluate(me('','','whitecowpubgteam@gmail.com'));g.wait_for_timeout(300);op('Antu');print('  ADMIN',g.evaluate(INF))
            g.evaluate("()=>{window.wcgMe={user:null,mine:null};dispatchEvent(new CustomEvent('wcg-me'))}");g.wait_for_timeout(300);op('Antu')
            g.click('.lkgo');g.wait_for_timeout(1500);print('  login tap: account open',g.evaluate("[!document.getElementById('acct').hidden,document.querySelector('.pcd').hidden,document.getElementById('acT').textContent]"));shot('login');print('  errors',er)
            c.close()
    W=Image.new('RGB',(len(S)*330,714))
    for i,f in enumerate(S):W.paste(Image.open(f).convert('RGB').resize((326,706)),(i*330,0))
    W.save('/tmp/fx/gt.jpg',quality=90);print(len(S))
