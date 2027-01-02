from playwright.sync_api import sync_playwright as S
import json
TX="অ্যাপটা দারুণ! প্লেয়ারদের গোলের তালিকাও যোগ করলে ভালো হয়।"
with S() as s:
    b=s.chromium.launch(args=["--host-resolver-rules=MAP * 127.0.0.1:9, EXCLUDE localhost"]);g=b.new_page(viewport={'width':390,'height':720},device_scale_factor=2.4,has_touch=True,is_mobile=True);er=[];g.on('pageerror',lambda e:er.append(str(e)[:150]))
    g.goto('http://localhost:8765/?apptest',wait_until='domcontentloaded')
    g.evaluate("localStorage.setItem('wcgAppMe',JSON.stringify({name:'Romel Is Romeo',ok:true}));localStorage.setItem('wcgIn','1')");g.reload(wait_until='domcontentloaded');g.wait_for_timeout(3500)
    g.add_style_tag(content='::-webkit-scrollbar{display:none}textarea{caret-color:transparent}*:focus,*:focus-visible{outline:none!important;box-shadow:none!important}');R={};shot=lambda n:g.screenshot(path=f's/{n}.jpg',type='jpeg',quality=93)
    bx=lambda js:g.evaluate("()=>{const e="+js+";const r=e.getBoundingClientRect();return[r.x,r.y,r.width,r.height]}")
    T="[...document.querySelectorAll('button')].filter(b=>b.textContent.trim()==='More'&&b.getBoundingClientRect().width>0)[0]"
    g.wait_for_timeout(800);shot('home');R['more']=bx(T);g.evaluate(T+".click()");g.wait_for_timeout(2000);shot('m0')
    F="[...document.querySelectorAll('.mg4 button')].find(b=>/Feedback/.test(b.textContent))";n=g.evaluate("()=>{let e="+F+";while(e&&!(e.scrollHeight>e.clientHeight+20&&/auto|scroll/.test(getComputedStyle(e).overflowY)))e=e.parentElement;window.SC=e||document.scrollingElement;return [SC.tagName,SC.id,SC.scrollHeight-SC.clientHeight]}");print(n);mx=n[2]
    N=24
    for i in range(1,N+1):
        p=i/N;q=p*p*(3-2*p);g.evaluate("y=>SC.scrollTo({top:y,behavior:'instant'})",mx*q);g.wait_for_timeout(60);shot(f'm{i}')
    R['fb']=bx(F)
    # nothing is really sent: a stand-in database that only says "ok"
    g.evaluate("()=>{window.wcgFb=async()=>({fs:{addDoc:async()=>1,collection:()=>1,serverTimestamp:()=>1},DB:1});window.wcgMe={user:{uid:'demo'}}}")
    g.evaluate(F+".click()");g.wait_for_timeout(1500);shot('f0')
    for k in ('like','problem','idea'):
        B=f"[...document.querySelectorAll('[data-k={k}]')].pop()";R[k]=bx(B);g.evaluate(B+".click()");g.wait_for_timeout(350);shot('f_'+k)
    R['ta']=bx("[...document.querySelectorAll('textarea.fnd')].pop()");R['send']=bx("[...document.querySelectorAll('[data-send]')].pop()")
    import unicodedata
    # grapheme-safe steps
    st=[];c=''
    for ch in TX:
        if c and (unicodedata.category(ch).startswith('M') or ch in '\u200d\u200c' or c[-1]=='\u09cd'): c+=ch
        else:
            if c:st.append(c)
            c=ch
    st.append(c);t='';R['n']=len(st)
    for i,x in enumerate(st):
        t+=x;g.evaluate("t=>{const a=[...document.querySelectorAll('textarea.fnd')].pop();a.value=t}",t);g.wait_for_timeout(25);shot(f't{i}')
    g.evaluate("window.wcgMe={user:{uid:'demo'}};[...document.querySelectorAll('[data-send]')].pop().click()");g.wait_for_timeout(900);shot('ok')
    json.dump(R,open('r.json','w'));print(R,er);b.close()
