import sys,json;sys.path.insert(0,'/home/claude/wcg-website/tools/app');from phase3b_test import *
with P() as p:
    b=p.chromium.launch();g=page(b,adm,D0(),390);R=g.evaluate("wcgTC.all().map(t=>{const q=wcgPlayerBuild(t.n).pb;return q&&+q.p?{...t,w:t.w-(+q.w||0),p:t.p-(+q.p||0)}:t}).filter(t=>t.w>=50).map(t=>[t.n,t.w,t.p,wcgPhoto(t.n)])");R.sort(key=lambda r:(-r[1],r[2]));json.dump(R,open('/tmp/lg/wall.json','w'),ensure_ascii=False);b.close()
print(len(R),[r for r in R if not r[3]])
