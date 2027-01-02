"""DONE, do not run again (the rename below also hits other tables that use the same names: change only CUT and HDS, see tools/recut/install.py).
Colour cast off the skin of 5 cut-outs (Romel, 2 Jan 2027: "Players face doesn't look good"). Originals stay in cut/; new files end in -n. Colour only, never the shape of a face, never lighter skin.
If tools/app/cuts.py is run again, keep these -n names in CUT and HDS."""
import sys,json,re;sys.path.insert(0,'tools/firelook')
from skin import fix
from PIL import Image
t=open('index.html',encoding='utf-8').read();H=json.loads(re.search(r'const HDS=(\{.*?\})',t).group(1))
for k,o in {'nizamulislamramim':dict(soft=.3,target=(14,19)),'tanvirahmed':dict(soft=.55,target=(15.5,18),k=.92),'muhammadsabid2':dict(soft=.15,target=(15.5,17.5),k=.9),'mdwahidurzzaman':dict(soft=.1,target=(18,21),k=.92),'smtajahmed2':dict(soft=0,target=(12,15),k=.8)}.items():
    w,h=Image.open(f'cut/{k}.webp').size;q=H[k];cx=q[0]*h/w;hw=q[1]*h/w
    Z={'nizamulislamramim':(0,0,1,1),'tanvirahmed':(.2,0,.76,.48),'muhammadsabid2':(.25,0,.75,.55)}
    fix(f'cut/{k}.webp',f'cut/{k}-n.webp',Z[k] if k in Z else (cx-hw*.72,0,cx+hw*.72,min(1,q[2]+q[1]*1.7)),**o)
    t=re.sub(r'"'+k+r'"','"'+k+'-n"',t)
open('index.html','w',encoding='utf-8').write(t)
