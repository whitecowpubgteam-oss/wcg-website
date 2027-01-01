import numpy as np,cv2
from PIL import Image
rng=np.random.default_rng(4)
# stadium: curved tiers of crowd, floodlight rail, haze
W,H=1000,1300;g=np.zeros((H,W),np.float32);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bend=((xx-W/2)/(W/2))**2
for top,bot,b in((300,520,.34),(560,800,.42),(840,1060,.5)):
    y0=top+bend*-70;y1=bot+bend*-95;m=(yy>y0)&(yy<y1);row=((yy-y0)/(y1-y0)*(13));tex=.55+.45*np.cos(row*6.283)
    d=(rng.random((H//4+1,W//4+1))**3);d=cv2.resize(d.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)
    g+=m*(b*.25+b*1.2*d*tex);e=np.abs(yy-y1)<5;g+=e*.5;e=np.abs(yy-y0)<2;g+=e*.3
roof=yy<(215+bend*-60);tr=(np.abs(((xx+yy*.9)%64)-32)<1.6)|(np.abs(((xx-yy*.9)%64)-32)<1.6);g+=(roof&(yy>90))*(tr*.22+.05)
L=np.zeros_like(g)
for i in range(15):
    x=int(40+i*66);y=int(238-60*((x-W/2)/(W/2))**2);cv2.rectangle(L,(x-17,y-9),(x+17,y+9),1.6,-1)
g+=L;bl=sum(cv2.GaussianBlur(L,(0,0),s)*k for s,k in((14,2.2),(50,4),(120,5)));g=np.clip(g+bl*.8,0,1.6)/1.25;g*=1-.55*np.clip((yy-950)/350,0,1);g=np.clip(g,0,1)
def tint(name,a,b,c):
    a,b,c=[np.array(v,np.float32) for v in(a,b,c)];t=g[...,None];o=np.where(t<.5,a+(b-a)*t*2,b+(c-b)*(t-.5)*2);Image.fromarray(np.clip(o,0,255).astype('uint8')).save(name,quality=92)
tint('st_red.jpg',(58,4,12),(214,28,42),(255,214,206));tint('st_blk.jpg',(9,11,18),(72,80,98),(240,246,255));tint('st_gold.jpg',(48,26,2),(229,169,59),(255,246,216));tint('st_cyan.jpg',(2,26,40),(0,150,190),(214,250,255))
# smoke
n=sum(cv2.resize(rng.random((int(3*2**k),int(3*2**k))).astype(np.float32),(1080,620),interpolation=cv2.INTER_CUBIC)/2**k for k in range(6));n=(n-n.min())/(n.max()-n.min());f=np.clip((n-.42)*2.6,0,1)*np.clip(np.linspace(-.2,1.3,620),0,1)[:,None]
Image.fromarray(np.dstack([np.full((620,1080,3),255,np.uint8),(f*255).astype('uint8')])).save('smoke.png')
# player 1: solid inside, soft 1px edge, table removed
im=Image.open('c1.png');a=np.asarray(im).copy();al=a[...,3].astype(np.float32);al[1775:,:600]*=0
k=(al>128).astype('uint8');num,lb,st,_=cv2.connectedComponentsWithStats(k);k=(lb==1+st[1:,4].argmax()).astype('uint8');cn,_=cv2.findContours(k,cv2.RETR_EXTERNAL,2);s=np.zeros_like(k);cv2.drawContours(s,cn,-1,1,-1)
inn=cv2.erode(s,np.ones((9,9)));out=cv2.dilate(s,np.ones((15,15)));al=np.where(inn>0,255,al*out);al=np.clip((al-40)*1.25,0,255);a[...,3]=al.astype('uint8')
# hair fringe: take colour from inside the hair, never lighter than it
core=(cv2.erode(s,np.ones((25,25)))).astype(np.float32);rgb=a[...,:3].astype(np.float32);col=cv2.GaussianBlur(rgb*core[...,None],(0,0),16)/(cv2.GaussianBlur(core,(0,0),16)[...,None]+1e-3)
band=(cv2.dilate(s,np.ones((21,21)))>0)&(cv2.erode(s,np.ones((61,61)))==0);band[715:]=False
lum=rgb.mean(2);ha=np.clip((118-lum)/62,0,1);z=band&(core==0);ha2=np.where(z,ha*np.clip(cv2.GaussianBlur(s.astype(np.float32),(0,0),5)*2.2,0,1)*255,a[...,3]);a[...,3]=ha2.astype('uint8')
sat=rgb.max(2)-rgb.min(2);q=z&(sat<45);rgb[q]=np.minimum(rgb[q],60);sk=z&(sat>=45);a[...,3][sk]=np.maximum(a[...,3][sk],(s[sk]*255));g2=band&(core>0)&(sat<34)&(lum>62);gm=cv2.GaussianBlur(g2.astype(np.float32),(0,0),3)[...,None];rgb=rgb*(1-gm*.72);al=a[...,3].astype(np.float32)
a[...,:3]=np.clip(rgb,0,255).astype('uint8')
ys,xs=np.where(al>20);Image.fromarray(a).crop((xs.min(),ys.min(),xs.max(),1860)).save('p1.png');print(Image.open('p1.png').size)
