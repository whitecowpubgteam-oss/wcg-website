"""python3 tools/recut/install.py new.webp old-name new-name : puts a new cut-out in cut/ and in CUT + HDS (index.html and tools/app/app.html)"""
import sys,re,json,shutil
import numpy as np
from PIL import Image
src,old,new=sys.argv[1:4];shutil.copy(src,f'cut/{new}.webp');a=Image.open(src).convert('RGBA');A=np.array(a)[...,3]>110;h=a.height
w=np.array([(np.where(r)[0].max()-np.where(r)[0].min()+1) if r.any() else 0 for r in A]);y0=int(np.where(w>8)[0][0]);wm=np.convolve(w,np.ones(9)/9,'same');sh=next((y for y in range(y0+h//11,h) if wm[y]>1.55*np.median(w[y0+10:y+1])),h//2);R=range(y0+int((sh-y0)*.2),y0+int((sh-y0)*.7))
v=[round(float(np.median([(np.where(A[r])[0].min()+np.where(A[r])[0].max())/2 for r in R]))/h,3),round(float(np.median([w[r] for r in R]))/h,3),round(y0/h,3),round(sh/h,3)]
for p in('index.html','tools/app/app.html'):
    t=open(p,encoding='utf-8').read();m=re.search(r'const HDS=(\{.*?\})',t);H=json.loads(m[1]);print(p,old,H.get(old),'->',new,v);n=len(H.get(old,v));H.pop(old,None);H[new]=v[:n];t=t[:m.start(1)]+json.dumps(H,separators=(',',':'))+t[m.end(1):]
    c=re.search(r'const CUT=(\{.*?\})',t);t=t[:c.start(1)]+c[1].replace(f'"{old}"',f'"{new}"')+t[c.end(1):];assert old==new or f'"{old}"' not in re.search(r'const CUT=(\{.*?\})',t)[1];open(p,'w',encoding='utf-8').write(t)
