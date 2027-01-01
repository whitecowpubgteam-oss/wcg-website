import numpy as np,cv2
from PIL import Image
r=np.random.default_rng(7);B=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
# crest from the 1000px logo: white outside removed
L=np.asarray(Image.open('/home/claude/wcg-website/logo.png').convert('RGB')).copy();h,w=L.shape[:2];m=np.zeros((h+2,w+2),np.uint8);q=L.copy()
for p in((0,0),(w-1,0),(0,h-1),(w-1,h-1)):cv2.floodFill(q,m,p,(0,255,0),(10,)*3,(10,)*3,cv2.FLOODFILL_FIXED_RANGE)
a=((m[1:-1,1:-1]==0)*255).astype('uint8');a[int(h*.79):]=0
n,lb,st,_=cv2.connectedComponentsWithStats(a);k=1+st[1:,4].argmax();a=((lb==k)*255).astype('uint8')
bar=(L[...,0]>90)&(L[...,1]<30)&(L[...,2]<30);xs=np.arange(w);a[:,:int(w*.21)]=0;a[:,int(w*.79):]=0
a=B(cv2.erode(a,np.ones((3,3))),.8);ys,xx=np.where(a>20);c=Image.fromarray(np.dstack([L,a])).crop((xx.min(),ys.min(),xx.max(),ys.max()));c.save('crest.png');print('crest',c.size)
# night stadium 1080x1350
W,H=1080,1350;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=(xx-W/2)/(W/2);I=np.zeros((H,W,3),np.float32)
red=np.array([1,.10,.14]);wh=np.array([1,.93,.9])
I+=np.clip(1-yy/620,0,1)[...,None]*np.array([.10,.012,.02])
for top,bot,cv,b in((330,520,-95,.42),(545,735,-60,.6),(752,900,-30,.85)):
    t=top+u*u*cv;bt=bot+u*u*cv*.75;M=np.clip((yy-t)/6,0,1)*np.clip((bt-yy)/6,0,1);d=(r.random((H//7,W//7))**6).astype(np.float32);d=cv2.resize(d,(W,H),interpolation=cv2.INTER_LINEAR);d=B(d,2.2)*3.2;s=(.1+.9*((yy-t)/(bt-t)).clip(0,1))
    I+=(M*b*(.10*s+d*.75*s))[...,None]*(red*.8+.06);I+=(np.exp(-((yy-bt)/3.5)**2)*b*.75)[...,None]*np.array([1,.3,.3])
# phone lights
pt=np.zeros((H,W),np.float32)
for _ in range(240):
    x=r.integers(0,W);y=int(r.uniform(350,890)+(((x-540)/540)**2)*-70);cv2.circle(pt,(int(x),y),int(r.integers(1,4)),float(r.uniform(.4,1.3)),-1)
I+=(B(pt,1.2)+B(pt,6)*1.6)[...,None]*wh*.8
# roof + floodlights
rf=yy<(300+u*u*-95);I[rf]*=.45;tr=((np.abs(((xx+yy)%78)-39)<1.3)|(np.abs(((xx-yy)%78)-39)<1.3))&rf&(yy>215+u*u*-95);I+=tr[...,None]*np.array([.22,.05,.06])
L2=np.zeros((H,W),np.float32)
for cx,cy,ang in((120,250,-10),(330,292,-5),(750,292,5),(960,250,10)):
    for i in range(6):
        for j in range(2):
            x=cx+(i-2.5)*25;y=cy+j*19+(i-2.5)*ang*.45;cv2.ellipse(L2,(int(x),int(y)),(9,7),0,0,360,2.4,-1)
I+=(L2+B(L2,9)*3+B(L2,38)*5+B(L2,110)*6)[...,None]*wh*.62
bm=np.zeros((H,W),np.float32)
for cx,cy,tx in((120,250,430),(120,250,760),(330,292,620),(750,292,460),(960,250,650),(960,250,320)):
    dx,dy=tx-cx,1150-cy;l=np.hypot(dx,dy);al=((xx-cx)*dx+(yy-cy)*dy)/l;ac=np.abs((xx-cx)*dy-(yy-cy)*dx)/l;bm+=np.exp(-(ac/(12+al.clip(0)*.085))**2)*(al>0)*np.exp(-al.clip(0)/620)
I+=B(bm,5)[...,None]*np.array([1,.55,.55])*.17
# pitch
P=np.clip((yy-905)/20,0,1);g=(r.random((H,W))*.5+.5).astype(np.float32);g=B(g,1)*.9;st=.75+.25*np.sign(np.sin((xx-540)/(.25+(yy-880)/420).clip(.3)/95));I=I*(1-P[...,None])+P[...,None]*(g*st*np.exp(-(yy-905).clip(0)/250))[...,None]*np.array([.30,.09,.08])
# flare smoke
def nz(b,o=7):
    n=sum(cv2.resize(r.random((int(b*2**k*1.25)+2,int(b*2**k)+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)/1.75**k for k in range(o));return (n-n.min())/(n.max()-n.min())
n1=nz(3);n2=nz(4);side=np.clip(np.abs(u)*1.45-.28,0,1)*np.exp(-((yy-850)/300)**2);sm=np.clip((n1-.36)*2.3,0,1)*side;I=I*(1-sm[...,None]*.55)+sm[...,None]*(np.array([1,.13,.17])*(.35+.75*n2[...,None]))
I=1-np.exp(-I*1.45);v=1-.42*np.clip(np.hypot(u,(yy-620)/760)-.35,0,1);I*=v[...,None];I+=(r.random((H,W,1))-.5)*.022;Image.fromarray((I.clip(0,1)*255).astype('uint8')).save('stad.jpg',quality=94)
# confetti (front)
C=np.zeros((H,W,4),np.uint8)
for _ in range(95):
    x,y=r.uniform(0,W),r.uniform(0,1020);
    if abs(x-540)<250 and 150<y<1000 and r.random()<.93:continue
    z=r.uniform(.5,1.7);bx=cv2.boxPoints(((x,y),(9*z,17*z*r.uniform(.3,1)),r.uniform(0,180))).astype(int);col=[(229,182,92),(227,38,59),(245,240,235)][r.integers(0,3)];k=.55+.45*r.random();cv2.fillPoly(C,[bx],tuple(int(t*k) for t in col)+(int(255*r.uniform(.6,1)),))
c=C.astype(np.float32);c[...,:3]*=c[...,3:]/255;c=B(c,.9);al=c[...,3:].clip(1);c[...,:3]=(c[...,:3]*255/al).clip(0,255);Image.fromarray(c.clip(0,255).astype('uint8')).save('conf.png')
