"""Players 4 and 5 again (Romel, 1 Jan: better quality and cut-out): Real-ESRGAN picture (sr.py), isnet on the big picture + head crop, hair matte by brightness, edge colour clean-up."""
import numpy as np,cv2,onnxruntime as ort
from PIL import Image
B=lambda a,s:cv2.GaussianBlur(a,(0,0),s);K=lambda n:cv2.getStructuringElement(2,(n,n))
so=ort.SessionOptions();so.enable_cpu_mem_arena=False;S=ort.InferenceSession('models/isnet.onnx',so)
def seg(a):
    h,w=a.shape[:2];y=S.run(None,{S.get_inputs()[0].name:(cv2.resize(a,(1024,1024),interpolation=3).astype(np.float32)/255-.5).transpose(2,0,1)[None]})[0][0,0];y=(y-y.min())/(y.max()-y.min());return cv2.resize(y,(w,h),interpolation=2).clip(0,1)
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def big(k,f):
    o=Image.open(f'/mnt/user-data/uploads/{f}-image.jpg').convert('RGB');u=np.asarray(Image.open(f'u{k}_x4.png')).astype(np.float32);o=np.asarray(o.resize((u.shape[1],u.shape[0]),3)).astype(np.float32);u+=B(o,14)-B(u,14);return (u*.86+o*.14).clip(0,255),o
def solid(m,t=.5,grow=0):
    b=(m>t).astype('uint8');cn,_=cv2.findContours(b,0,2);s=np.zeros_like(b);cv2.drawContours(s,[max(cn,key=cv2.contourArea)],-1,1,-1);return s
def spill(rgb,A,r=9,s=16):
    core=(cv2.erode((A>.97).astype('uint8'),K(2*r+1))).astype(np.float32);c=rgb.copy();w=B(core,s)
    c=B(rgb*core[...,None],s)/(w[...,None]+1e-4);z=np.clip(1-B(core,3),0,1)*(w>.01);return rgb,c,z
out={}
def face(u,s,lo):
    q=((u[...,0]-u[...,2]>16)&(u.mean(2)>lo)&(s>0)).astype('uint8');q[1300:]=0;q=cv2.morphologyEx(q,cv2.MORPH_OPEN,K(41));n,lb,st,_=cv2.connectedComponentsWithStats(q);q=(lb==1+st[1:,4].argmax()).astype('uint8');return cv2.dilate(q,K(37)).astype(np.float32)
# ---- 4 Asif: plain light background
u,o=big(4,'d99de293');H,W=u.shape[:2]
u[780:1010,1060:1300]=(u*.55+o*.45)[780:1010,1060:1300] # mouth: closer to his own photo
m=seg(u.astype('uint8'));s=solid(m);sm=(B(s.astype(np.float32),9)>.5).astype(np.float32)   # smooth outline
body=B(cv2.erode(sm,K(9)),2.2)
l=u.mean(2);ha=1-ss(l,95,205);near=cv2.dilate(s,K(41))*(cv2.erode(s,K(61))==0);hair=np.zeros((H,W),np.float32);hair[:600,1150:1860]=1;hair[:330,:]=1;hair[600:800,1560:1860]=1;hair=B(hair,14)
fs=face(u,s,70);near=near*(fs==0);hair=hair*(1-B(fs,5));mh=np.where(near>0,ha,s.astype(np.float32));A=body*(1-hair)+np.maximum(mh*B(cv2.dilate(sm,K(15)),4),cv2.erode(s,K(61)))*hair
rgb,c,z=spill(u,A)
dark=np.minimum(rgb,c*1.02+4);rgb=rgb*(1-z[...,None])+(dark*.8+rgb*.2)*z[...,None]
hz=np.zeros((H,W),np.float32);hz[:800,1150:1900]=1;hz=B(hz*(1-ss(rgb.mean(2),70,110))*(1-ss(rgb[...,0]-rgb[...,2],8,22)),5)[...,None];rgb=rgb*(1-.26*hz)
out[4]=(rgb,A,(0,H))
# ---- 5 Fahim: street background
u,o=big(5,'ddc0f4b5');q=u[590:815,850:935].clip(0,255).astype('uint8');lq=q.mean(2).astype('uint8');t=((lq.astype(int)-cv2.medianBlur(lq,41))>16).astype('uint8');u[590:815,850:935]=cv2.inpaint(q,cv2.dilate(t,K(7)),7,cv2.INPAINT_TELEA);H,W=u.shape[:2];m=seg(u.astype('uint8'));y0,y1,x0,x1=120,1420,640,1900;mc=seg(u[y0:y1,x0:x1].astype('uint8'));wt=np.zeros((H,W),np.float32);wt[y0:y1-200,x0+60:x1-60]=1;wt=B(wt,40);f=np.zeros_like(m);f[y0:y1,x0:x1]=mc;m=m*(1-wt)+f*wt
Image.fromarray((m*255).astype('uint8')).save('m5.png')
s=(m>.5).astype('uint8');n,lb,st,_=cv2.connectedComponentsWithStats(s);s=(lb==1+st[1:,4].argmax()).astype('uint8')
inv=1-s;n,lb,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,4]<2500:s[lb==i]=1
sm=(B(s.astype(np.float32),5)>.5).astype(np.float32);body=B(cv2.erode(sm,K(7)),2)
l=u.mean(2);ha=1-ss(l,52,112);hair=np.zeros((H,W),np.float32);hair[:640,840:1600]=1;hair[640:720,840:960]=1;hair=B(hair,12);fs=face(u,s,66);fs[420:720,1430:1660]=1;hair=hair*(1-B(fs,5));skin=(u[...,0]-u[...,2]>12)&(l>60)&(cv2.erode(s,K(9))>0)
near=cv2.dilate(s,K(45))*(cv2.erode(s,K(75))==0);mh=np.where((near>0)&~skin,ha,s.astype(np.float32));A=body*(1-hair)+np.maximum(mh,cv2.erode(s,K(75)))*hair
rgb,c,z=spill(u,A);dark=np.minimum(rgb,c*1.02+5);rgb=rgb*(1-z[...,None])+(dark*.8+rgb*.2)*z[...,None]
# hair was blue from the phone filter: back to natural black
bl=ss(rgb[...,2]-rgb[...,0],6,30)*(1-ss(rgb.mean(2),80,130));bl[1000:]=0;tb=np.zeros((H,W),np.float32);cv2.fillPoly(tb,[np.array([[1380,410],[1470,425],[1535,520],[1585,660],[1590,800],[1380,800]])],1);tb=B(tb,9)*B(ss(l,58,84),5);bl*=1-tb;bl=B(bl,4)[...,None];g=rgb.mean(2,keepdims=True);rgb=rgb*(1-bl*.82)+np.concatenate([g*.96,g*.97,g*1.06],2)*bl*.82
fc=face(u,s,66);hz=np.zeros((H,W),np.float32);hz[:640,820:1620]=1;hz=(B(hz*(fc==0),6)*(1-tb))[...,None];l2=rgb.mean(2,keepdims=True);rgb=rgb*(1-hz)+rgb*np.minimum(1,(74+(l2-74).clip(0)*.2)/(l2+1e-3))*hz # no light specks in the hair
out[5]=(rgb,A,(0,3700))
for k,(rgb,A,(a,b)) in out.items():
    rgb=rgb.clip(0,255);g=rgb/255
    Lm=B(g.mean(2),60)[...,None]
    g=g+(g-B(g,40))*.16                       # local depth
    g=g*(1.06 if k==5 else .97);g=(g+(g*g*(3-2*g)-g)*.22)
    g+=np.random.default_rng(4).normal(0,.011,g.shape[:2])[...,None]   # fine grain, no plastic skin
    q=np.dstack([g.clip(0,1)*255,A.clip(0,1)*255]).astype('uint8')[a:b];ys,xs=np.where(q[...,3]>20);im=Image.fromarray(q[ys.min():,xs.min():xs.max()+1]);im.thumbnail((1900,2600),3);im.save(f'p{k}.png');print(k,im.size)
a=np.asarray(Image.open('p4.png')).copy();h=a.shape[0];a[...,3]=(a[...,3]*np.clip((h*.97-np.arange(h))/(h*.3),0,1)[:,None]).astype('uint8');Image.fromarray(a).save('p4f.png')
c=Image.new('RGB',(2000,1100),'#9a1224')
for i,k in enumerate((4,5)):
    im=Image.open(f'p{k}.png');w=1000;im=im.resize((w,int(im.height*w/im.width)),3);c.paste(im,(i*1000,0),im)
c.save('/tmp/c.png')
