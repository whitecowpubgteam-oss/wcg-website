# SIX communities: PESBD is taken out again since it is part of the site totals from 1 Jan 2027. The total must equal the six numbers on the card.
import sys,json;sys.path.insert(0,'/home/claude/wcg-website/tools/app');from phase3b_test import *
with P() as p:
    b=p.chromium.launch();g=page(b,adm,D0(),390);R=g.evaluate("wcgTC.all().map(t=>{const q=wcgPlayerBuild(t.n).pb;return q&&+q.p?{...t,w:t.w-(+q.w||0),p:t.p-(+q.p||0)}:t}).filter(t=>t.w>=50).map(t=>[t.n,t.w,t.p,wcgPhoto(t.n),(x=>({COBEG:x.a?+x.a[4]:0,eFCOB:x.ef?x.ef[2]:0,EFOB:x.eb?x.eb.w:0,GKEC:x.gk?x.gk.w:0,ECOB:x.ec?x.ec.w:0,eKickHub:x.ek?x.ek.w:0}))(wcgPlayerBuild(t.n))])");R.sort(key=lambda r:(-r[1],r[2]));bad=[r for r in R if sum(r[4].values())!=r[1]];assert not bad,('total and communities differ',bad);json.dump(R,open('/tmp/lg/club.json','w'),ensure_ascii=False);b.close()
print(len(R),[r for r in R if not r[3]])
