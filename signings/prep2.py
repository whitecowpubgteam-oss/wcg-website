import numpy as np,cv2
from PIL import Image
B=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
cfg={2:dict(h=1030,bot=2048),3:dict(h=720,bot=1480),4:dict(h=240,bot=408),5:dict(h=300,bot=960)}
import sys
ONLY=[int(x) for x in sys.argv[1:]] or [2,3]   # 4 and 5: prep3.py
for k,c in cfg.items():
    if k not in ONLY:continue
    a=np.asarray(Image.open(f'c{k}.png')).copy();f=a.shape[1]/1536 if k!=4 else .4;al=a[...,3].astype(np.float32);b=(al>105).astype('uint8');e=max(3,int(7*f)|1)
    b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((e*3,e*3)));b[c['bot']-2:]=b[c['bot']-3];b[-1]=b[-2]
    pad=cv2.copyMakeBorder(b,0,2,0,0,cv2.BORDER_REPLICATE)
    if k==2:pad[-2:,420:850]=1;pad[1690:1760,430:920]=1
    cn,_=cv2.findContours(pad,cv2.RETR_EXTERNAL,2);s=np.zeros_like(pad);cv2.drawContours(s,[max(cn,key=cv2.contourArea)],-1,1,-1);s=s[:-2]
    if k==2:
        t=(al>40).astype('uint8');t[:1690]=0;t=cv2.morphologyEx(t,cv2.MORPH_CLOSE,np.ones((31,31)));s=np.maximum(s,t*(cv2.dilate(s,np.ones((3,3)))>=0))
    if k==5:
        ho=((al<90)&(s>0)).astype('uint8');ho=cv2.morphologyEx(ho,cv2.MORPH_OPEN,np.ones((3,3)));n,lb,st,_=cv2.connectedComponentsWithStats(ho)
        for i in range(1,n):
            if st[i,4]>500 and st[i,1]>380:s[cv2.dilate((lb==i).astype('uint8'),np.ones((3,3)))>0]=0
    inn=cv2.erode(s,np.ones((e,e)));A=np.where(inn>0,255,al*cv2.dilate(s,np.ones((e,e))));A=np.clip((A-70)*1.45,0,255)
    core=cv2.erode(s,np.ones((e*2+1,e*2+1))).astype(np.float32);rgb=a[...,:3].astype(np.float32);col=B(rgb*core[...,None],5*f+1.5)/(B(core,5*f+1.5)[...,None]+1e-3);z=(core==0)&(A>0)&(B(core,5*f+1.5)>.004)
    w=.75;rgb[z]=rgb[z]*(1-w)+np.minimum(rgb[z],col[z]+10)*w;a[...,:3]=rgb.clip(0,255).astype('uint8');a[...,3]=A.astype('uint8')
    if k==3:
        o=np.asarray(Image.open('/mnt/user-data/uploads/b063c7fc-image.jpg').convert('RGB')).astype(np.float32);l=o.mean(2);bd=(cv2.dilate(s,np.ones((25,25)))>0)&(cv2.erode(s,np.ones((75,75)))==0);bd[640:]=False;bd[520:,:470]=False
        sat=B(o.max(2)-o.min(2),2);bd&=~(cv2.dilate((sat>26).astype('uint8'),np.ones((9,9)))>0);ha=np.clip((172-l)/85,0,1)*255;A=np.where(bd,ha,A);rg=a[...,:3].astype(np.float32);rg[bd]=o[bd]
        hr=np.zeros(l.shape,np.float32);hr[:640]=1;hr[:690,:470]=1;hr*=(cv2.dilate((cv2.morphologyEx(((sat>26)&(l>60)).astype('uint8'),cv2.MORPH_OPEN,np.ones((15,15)))),np.ones((13,13)))==0);hr=B(hr,5)[...,None];l3=rg.mean(2,keepdims=True);rg=rg*(1-hr)+rg*np.where(l3>42,42*(np.maximum(l3,1)/42)**.38/np.maximum(l3,1),1)*hr;a[...,:3]=rg.clip(0,255).astype('uint8');a[...,3]=A.astype('uint8')
    ys,xs=np.where(A[:c['bot']]>30);im=Image.fromarray(a).crop((xs.min(),ys.min(),xs.max(),c['bot']))
    if k==4:
        im=im.resize((im.width*3,im.height*3),3);q=np.asarray(im).astype(np.float32).copy();r=q[...,:3];r=cv2.bilateralFilter(r.astype(np.float32),7,14,5);q[...,:3]=(r*1.45-B(r,2.4)*.45).clip(0,255);im=Image.fromarray(q.astype('uint8'))
    im.save(f'p{k}.png');print(k,im.size)
