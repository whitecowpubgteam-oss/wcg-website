import cv2,numpy as np,json,sys
cfg=json.loads(sys.argv[1])
im=cv2.imread(cfg['src']);h,w=im.shape[:2]
m=np.full((h,w),cv2.GC_BGD,np.uint8);tpl=np.zeros((h,w),np.uint8)
(hx,hy),(ax,ay)=cfg['head']
cv2.ellipse(tpl,(hx,hy),(ax,ay),0,0,360,1,-1)
cv2.fillPoly(tpl,[np.array(cfg['body'],np.int32)],1)
big=cv2.dilate(tpl,np.ones((35,35),np.uint8))
m[big>0]=cv2.GC_PR_BGD;m[tpl>0]=cv2.GC_PR_FGD
cv2.ellipse(m,(hx,hy+15),(int(ax*.6),int(ay*.6)),0,0,360,int(cv2.GC_FGD),-1)
cv2.fillPoly(m,[np.array(cfg['core'],np.int32)],int(cv2.GC_FGD))
if cfg.get('cut'):m[cfg['cut']:,:]=cv2.GC_BGD
bg=np.zeros((1,65));fg=np.zeros((1,65))
cv2.grabCut(im,m,None,bg,fg,7,cv2.GC_INIT_WITH_MASK)
a=np.where((m==1)|(m==3),255,0).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(a);k=1+np.argmax(st[1:,4]);a=np.where(lab==k,255,0).astype(np.uint8)
a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
cnt,_=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);a=np.zeros_like(a);cv2.drawContours(a,cnt,-1,255,-1)
a=cv2.GaussianBlur(a,(5,5),0)
rgba=cv2.cvtColor(im,cv2.COLOR_BGR2BGRA);rgba[...,3]=a
ys,xs=np.where(a>10);rgba=rgba[ys.min():ys.max()+1,xs.min():xs.max()+1]
cv2.imwrite(cfg['out']+'_cut.png',rgba)
prev=np.full((h,w,3),(40,180,40),np.uint8);al=a[...,None]/255.;prev=(im*al+prev*(1-al)).astype(np.uint8)
cv2.imwrite(cfg['out']+'_prev.jpg',cv2.resize(prev,(w//2,h//2)));print(cfg['out'],rgba.shape)
