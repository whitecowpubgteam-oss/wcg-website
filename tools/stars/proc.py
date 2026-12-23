import cv2,numpy as np,sys
from PIL import Image,ImageEnhance
def pro(src,dst,warm=0,TM=118,TS=58,neu=0.35,sat=1.16,con=1.12,rimc=(70,90,255),rk=0.95,lift=0.7):
    a=cv2.imread(src,cv2.IMREAD_UNCHANGED);rgb=a[...,:3].copy();al=a[...,3]
    m=al>128
    lab=cv2.cvtColor(rgb,cv2.COLOR_BGR2LAB).astype(np.float32)
    L=lab[...,0];mu,sd=L[m].mean(),L[m].std()
    L2=(L-mu)/max(sd,1)*TS+TM; lab[...,0]=np.clip(lift*L2+(1-lift)*L,0,255)
    for c in (1,2):
        mc=lab[...,c][m].mean();lab[...,c]=lab[...,c]-(mc-128)*neu
    lab[...,2]+=warm
    lab=np.clip(lab,0,255).astype(np.uint8)
    cl=cv2.createCLAHE(clipLimit=1.8,tileGridSize=(8,8)).apply(lab[...,0]);lab[...,0]=cv2.addWeighted(lab[...,0],.5,cl,.5,0)
    rgb=cv2.cvtColor(lab,cv2.COLOR_LAB2BGR)
    rgb=cv2.fastNlMeansDenoisingColored(rgb,None,3,3,5,13)
    bl=cv2.GaussianBlur(rgb,(0,0),1.2);rgb=cv2.addWeighted(rgb,1.45,bl,-.45,0)
    pi=Image.fromarray(cv2.cvtColor(rgb,cv2.COLOR_BGR2RGB));pi=ImageEnhance.Contrast(pi).enhance(con);pi=ImageEnhance.Color(pi).enhance(sat)
    rgb=cv2.cvtColor(np.array(pi),cv2.COLOR_RGB2BGR).astype(np.float32)
    # clean alpha + defringe
    al2=cv2.erode(al,np.ones((3,3),np.uint8),iterations=2);al2=cv2.GaussianBlur(al2,(0,0),1.2)
    f=al2.astype(np.float32)/255
    edge=(f>0.02)&(f<0.95)
    rgb[edge]=rgb[edge]*0.6+np.array([30,20,90],np.float32)*0.4
    # rim light: distance from outside within 14px, stronger on left/right sides
    inside=(al2>128).astype(np.uint8)
    dist=cv2.distanceTransform(inside,cv2.DIST_L2,5)
    rim=np.clip(1-dist/11,0,1)**1.5*inside
    h,w=rim.shape;xs=np.linspace(-1,1,w)[None,:];side=np.clip(np.abs(xs)*1.4,0.35,1)
    ys=np.linspace(0,1,h)[:,None];vert=np.clip(1.15-ys,0.2,1)
    rim=rim*side*vert
    rimc=np.array(rimc,np.float32)
    rgb=rgb+rim[...,None]*rimc*rk
    # gentle bottom shade
    rgb=rgb*(1-0.25*np.clip((ys-0.6)/0.4,0,1))[...,None]
    out=np.dstack([np.clip(rgb,0,255).astype(np.uint8),al2])
    cv2.imwrite(dst,out)
import sys
if sys.argv[1:]==['st']:
    for n,wm,tm in [('raju',-3,100),('rafi',-6,96),('fahim',-3,100),('shojib',-3,100)]:
        pro(n+'_cut.png',n+'_st.png',wm,TM=tm,TS=56,neu=0.75,sat=0.98,con=1.06,rimc=(255,235,215),rk=0.45,lift=0.55)
else:
    for n,wm in [('raju',2),('rafi',-2),('fahim',3),('shojib',3)]:
        pro(n+'_cut.png',n+'_pro.png',wm,TM=110,TS=64)
print('ok')
