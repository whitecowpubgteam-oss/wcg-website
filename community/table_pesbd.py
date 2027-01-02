src=open('/tmp/var.py').read()
pre=src[:src.index("W=[r for r in")];i=src.index("def er(");j=src.index("with S() as s:");C_=src[i:j]
exec(pre)
AR='.up{color:#2fd06b}.dn{color:#ff7a84}';ar=lambda m:'';CL=''
with S() as s:
    b=s.chromium.launch(args=["--host-resolver-rules=MAP * 127.0.0.1:9, EXCLUDE localhost"]);g=b.new_page();g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(2500)
    R=g.evaluate("wcgSquadNames().map(n=>{const p=wcgPlayerBuild(n).pb;return p&&+p.p?[n,+p.rk,+p.pts,+p.w,+p.p,+p.motm||0,+p.gf]:null}).filter(Boolean)");upd=g.evaluate("[PB.upd,PB.club]");b.close()
R.sort(key=lambda r:r[1]);print(len(R),upd,R[:10]);print('no cut-out:',[r[0] for r in R[:7] if r[0] not in C])
E=[(r[0],r[1],0,r[2],r[3],r[4]) for r in R if r[0] in C][:7];r=E[0];NO='Player ranking on PESBD, all matches. Data: 1 January 2027.'
exec(C_.replace('EFOB','PESBD').replace("· {ar(r[2])}</small></div>{''","</small></div>{''").replace('font-size:190px','font-size:176px').replace('.r>span{{width:86px','.r>span{{width:0').replace("{650+(i-1)*100}","{656+(i-1)*102}"))
with S() as s:
    b=s.chromium.launch(args=["--host-resolver-rules=MAP * 127.0.0.1:9, EXCLUDE localhost"]);g=b.new_page(viewport={'width':1080,'height':1350});g.goto(U+'robots.txt');g.set_content(EC);g.wait_for_timeout(1500);g.screenshot(path='/tmp/wcg_on_pesbd.png');b.close()
