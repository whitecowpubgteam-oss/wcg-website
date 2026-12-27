import sys,json,base64,io;sys.path.insert(0,'/tmp/ph')
exec(open('/tmp/ph/t.py').read().split('with P() as p:')[0])
from PIL import Image
with P() as p:
    b=p.chromium.launch();g=page(b,adm,d);g.on('console',lambda m:m.type=='error' and 'card' in m.text and print('ERR',m.text))
    if g.locator('#wpu .x').count():g.click('#wpu .x');g.wait_for_timeout(400)
    J=g.evaluate("wcgTC.all().map(t=>[t.n,+t.s.toFixed(1)])");Pn={t['n']:round(t['s'],1) for t in json.load(open('/home/claude/wcg-website/tools/bestxi/now.json'))}
    print('scores',len(J),len(Pn),'differences',[(n,s,Pn.get(n)) for n,s in J if abs(s-Pn.get(n,-9))>.05])
    im=lambda n,s,q=0:Image.open(io.BytesIO(base64.b64decode(g.evaluate("async([n,s,q])=>(await wcgTC.make(n,'',s,q)).toDataURL('image/png')",[n,s,q]).split(',')[1])))
    S=['game','white','ticket','bd','board','side'];N=['Protham Sarker','Shojib Hossain','Md. Raju','Romel Is Romeo','Nazmul Nayem','Limon']
    N[5]=next(n for n,_ in J if 'imon' in n);W=Image.new('RGB',(6*300,2*450),'#23262c')
    for i,s in enumerate(S):
        for r,n in enumerate((N[i],'Romel Is Romeo' if i%2 else 'S M Taj Ahmed')):
            a=im(n,s);a=a.resize((285,int(285*a.height/a.width)));W.paste(a,(i*300+7,r*450+10),a)
    W.save('/tmp/ph2/all.png')
    K=list(json.load(open('/tmp/ph2/keys.json')));W=Image.new('RGB',(11*180,2*280),'#23262c')
    for i,n in enumerate(K):
        a=im(n,'game');a=a.resize((172,256));W.paste(a,((i%11)*180+4,(i//11)*280+8),a)
    W.save('/tmp/ph2/cut22.png')
    BN=[n for n,_ in J if any(ord(c)>2400 for c in n)];lng=sorted((n for n,_ in J),key=len)[-1];print(BN,lng,J[-1])
    L=[im(BN[0],'game'),im(lng,'side'),im(lng,'game'),im(J[-1][0],'bd'),im('Romel Is Romeo','game',1)];W=Image.new('RGB',(5*330,500),'#23262c')
    for i,a in enumerate(L):a=a.convert('RGBA');a=a.resize((320,int(320*a.height/a.width)));W.paste(a,(i*330+4,8),a)
    W.save('/tmp/ph2/edge.png')
    g.click('[data-a="tab:awards"]');g.click('[data-a="aw:card"]');g.wait_for_timeout(1500);g.mouse.move(120,250);g.mouse.move(140,300);g.wait_for_timeout(400);g.screenshot(path='/tmp/ph2/p1.png');print(g.evaluate("document.querySelector('.tct').style.transform"))
    g.click('[data-st=bd]');g.wait_for_timeout(700)
    with g.expect_download() as dl:g.click('[data-dl]')
    dl.value.save_as('/tmp/ph2/dl.jpg');print(dl.value.suggested_filename,Image.open('/tmp/ph2/dl.jpg').size)
    g.click('.tch summary');g.wait_for_timeout(200);g.evaluate("document.querySelector('#wapp .sc').scrollTop=430");g.wait_for_timeout(300);g.screenshot(path='/tmp/ph2/p2.png')
    g.click('[data-a="tab:more"]');g.click('[data-a=acct]');g.wait_for_timeout(1300);g.evaluate("acct.scrollTop=430");g.wait_for_timeout(300);g.screenshot(path='/tmp/ph2/p3.png');print('over',g.evaluate("acct.scrollWidth-acct.clientWidth"),g.errs)
    g=page(b,adm,d,320);g.evaluate("()=>{const x=document.querySelector('#wpu .x');x&&x.click();document.querySelector('#langB [data-l=bn]').click()}");g.click('[data-a="tab:awards"]');g.click('[data-a="aw:card"]');g.wait_for_timeout(1500);g.evaluate("document.querySelector('#wapp .sc').scrollTop=250");g.wait_for_timeout(300);g.screenshot(path='/tmp/ph2/p4.png');print(g.errs,g.evaluate("[...document.querySelectorAll('#wapp .in *')].filter(x=>x.getBoundingClientRect().right>innerWidth+1&&!x.closest('.seg,.tcp')&&!x.closest('svg')).length"))
    b.close()
I=[Image.open(f'/tmp/ph2/p{i}.png').convert('RGB') for i in(1,2,3,4)];I=[i.resize((390,int(i.height*390/i.width))) for i in I];W=Image.new('RGB',(1600,1050),'#888');[W.paste(i,(400*k,0)) for k,i in enumerate(I)];W.save('/tmp/ph2/pages.png')
