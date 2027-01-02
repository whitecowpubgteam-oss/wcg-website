# takes the colour cast off a player's skin (colour and sharpening only, never the shape of the face)
import numpy as np
from scipy.ndimage import gaussian_filter as G
from PIL import Image
M=np.array([[.4124,.3576,.1805],[.2126,.7152,.0722],[.0193,.1192,.9505]]);Wp=np.array([.95047,1,1.08883])
def lab(r):
    r=np.where(r>.04045,((r+.055)/1.055)**2.4,r/12.92);x=r@M.T/Wp;f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116);return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
def rgb(l):
    y=(l[...,0]+16)/116;f=np.stack([y+l[...,1]/500,y,y-l[...,2]/200],-1);x=np.where(f>.2069,f**3,(f-16/116)/7.787)*Wp;r=(x@np.linalg.inv(M).T).clip(0,1);return np.where(r>.0031308,1.055*r**(1/2.4)-.055,12.92*r)
def fix(src,out,face,ch=(1,1),sh=(0,0),soft=0,gam=1,target=None,k=.75,hl=74,neck=1):
    im=Image.open(src).convert('RGBA');a=np.asarray(im).astype(float)/255;L=lab(a[...,:3]);h,w=L.shape[:2];Y,X=np.mgrid[0:h,0:w]
    hue=np.degrees(np.arctan2(L[...,2],L[...,1]));C=np.hypot(L[...,1],L[...,2])
    x0,y0,x1,y1=[q*s for q,s in zip(face,(w,h,w,h))]
    m=((hue>-15)&(hue<95)&(C>6)&(L[...,0]>14)&((Y<neck*h)|((C<60)&(hue>34)))).astype(float);zone=np.clip(1-np.maximum(np.maximum(x0-X,X-x1),np.maximum(y0-Y,Y-y1))/(.03*w),0,1)
    m=G(m,2.2)*G(zone,4);c=(m>.8)&(a[...,3]>.9)&(L[...,0]>35);med=[np.median(L[...,i][c]) for i in range(3)];print(src,'skin L,a,b',[round(float(v),1) for v in med])
    N=L.copy()
    if soft:
        for i in range(3):N[...,i]=L[...,i]*(1-soft)+G(L[...,i],1.1)*soft
        b=G(L[...,0],9);N[...,0]=b+(N[...,0]-b)*(1-soft*.35)
    for i,t in((1,target[0]),(2,target[1])):N[...,i]=t+(N[...,i]-med[i])*ch[i-1]+(1-k)*(med[i]-t)
    # burnt white patches: bring back some skin; orange edge light: limit the colour strength
    hi=np.clip((N[...,0]-hl)/8,0,1);N[...,0]=np.where(N[...,0]>hl,hl+(N[...,0]-hl)*.5,N[...,0]);ch2=np.hypot(N[...,1],N[...,2])+1e-6;tc=np.hypot(*target);f=np.minimum(1,(tc*1.28+(ch2-tc*1.28)*.25)/ch2);f=np.where(ch2>tc*1.28,f,1);N[...,1]*=f;N[...,2]*=f
    for i,t in((1,target[0]),(2,target[1])):N[...,i]=N[...,i]*(1-hi*.6)+t*.85*hi*.6
    N[...,0]=100*(N[...,0]/100).clip(0,1)**gam
    R=L*(1-m[...,None])+N*m[...,None];o=np.dstack([rgb(R),a[...,3]]);Image.fromarray((o*255+.5).clip(0,255).astype('uint8'),'RGBA').save(out,quality=92,method=6)
