"""Measure the head in every cut/ picture (centre x, width, top, shoulder line; parts of the picture height/width).
Prints JSON for index.html (HDS) and draws /tmp/heads.png to check. Run after adding a new cut-out."""
import re,json
import numpy as np
from PIL import Image,ImageDraw
t=open('index.html',encoding='utf-8').read();C=json.loads(re.search(r'CUT=(\{.*?\})',t).group(1));H={};fs=sorted(set(C.values()))
W=Image.new('RGB',(2000,1200),(110,30,40))
for k,n in enumerate(fs):
    a=Image.open(f'cut/{n}.webp').convert('RGBA');A=np.array(a)[...,3]>110
    w=np.array([(np.where(r)[0].max()-np.where(r)[0].min()+1) if r.any() else 0 for r in A]);y0=int(np.where(w>8)[0][0]);wm=np.convolve(w,np.ones(9)/9,'same')
    sh=None
    for y in range(y0+70,a.height):
        if wm[y]>1.55*np.median(w[y0+10:y+1]): sh=y;break
    sh=sh or a.height//2;R=range(y0+int((sh-y0)*.2),y0+int((sh-y0)*.7))
    cx=float(np.median([(np.where(A[r])[0].min()+np.where(A[r])[0].max())/2 for r in R]));hw=float(np.median([w[r] for r in R]))
    H[n]=[round(cx/a.height,3),round(hw/a.height,3),round(y0/a.height,3),round(sh/a.height,3)]
    im=Image.new('RGB',a.size,(110,30,40));im.paste(a,(0,0),a);d=ImageDraw.Draw(im);d.rectangle([cx-hw/2,y0,cx+hw/2,sh],outline='#0f0',width=6);im.thumbnail((196,220));W.paste(im,(k%10*200,k//10*240));ImageDraw.Draw(W).text((k%10*200+2,k//10*240+222),n,fill='white')
W.save('/tmp/heads.png');print(json.dumps(H,separators=(',',':')))
