import sys,json,base64,io;sys.path.insert(0,'/tmp/ph')
exec(open('/tmp/ph/t.py').read().split('with P() as p:')[0])
from PIL import Image
with P() as p:
    b=p.chromium.launch();d['players']['adm'].update({'name':'Md. Raju'});d['players']['adm'].pop('photo',None);g=page(b,adm,d)
    if g.locator('#wpu .x').count():g.click('#wpu .x');g.wait_for_timeout(400)
    for n,s in(('S M Taj Ahmed','game'),('Shojib Hossain','white'),('Romel Is Romeo','bd'),('Protham Sarker','side')):
        a=Image.open(io.BytesIO(base64.b64decode(g.evaluate("async([n,s,q])=>(await wcgTC.make(n,'',s,q)).toDataURL('image/png')",[n,s,0]).split(',')[1])));a.save(f'/tmp/cs/{s}.png');print(n,s,a.size,a.mode)
    g.evaluate("document.querySelectorAll('.stpop').forEach(x=>x.remove())");g.click('[data-a="tab:awards"]');g.click('[data-a="aw:card"]');g.wait_for_timeout(1500);g.evaluate("document.querySelectorAll('.nd,.dot').forEach(x=>x.remove())");g.screenshot(path='/tmp/cs/p.png');b.close()
W=Image.new('RGB',(1700,650),'#5a5a5a')
for i,s in enumerate(('game','white','bd','side')):
    a=Image.open(f'/tmp/cs/{s}.png').convert('RGBA');a.thumbnail((400,630));W.paste(a,(i*425+8,10),a)
W.save('/tmp/cs/all.png')
