import cv2,numpy as np
a=cv2.imread('/home/claude/wcg-website/wsplash.webp',cv2.IMREAD_UNCHANGED);H,W=a.shape[:2];S=8
P=np.array([[0,0,0],[255,255,255],[205,205,205],[16,16,250]],np.float32)
al=a[...,3]>200;c=a[...,:3].copy()
c=cv2.inpaint(c,(~al).astype(np.uint8),3,cv2.INPAINT_TELEA)
u=cv2.GaussianBlur(cv2.resize(c.astype(np.float32),(W*S,H*S),interpolation=cv2.INTER_CUBIC),(0,0),S*.7)
A=cv2.GaussianBlur(cv2.resize(a[...,3].astype(np.float32)/255,(W*S,H*S),interpolation=cv2.INTER_CUBIC),(0,0),S*.8)>.5
d=np.stack([((u-q)**2).sum(2) for q in P],2);L=d.argmin(2)
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(S*2.6)|1,)*2);g=(L==2).astype(np.uint8);go=cv2.morphologyEx(g,cv2.MORPH_OPEN,k)
d[...,2]=1e9;L=np.where(go>0,2,d.argmin(2))
# red fringe slivers on white/black edges
r=(L==3).astype(np.uint8);ro=cv2.morphologyEx(r,cv2.MORPH_OPEN,k);d[...,3]=1e9;L=np.where((r>0)&(ro==0),d.argmin(2),L)
M=np.stack([cv2.GaussianBlur((L==i).astype(np.float32),(0,0),S*.8) for i in range(4)],2)
o=np.zeros((H*S,W*S,4),np.uint8);o[...,:3]=P[M.argmax(2)].astype(np.uint8);o[...,:3][~A]=205;o[...,3]=A*255
cv2.imwrite('emblem.png',cv2.resize(o,(W*4,H*4),interpolation=cv2.INTER_AREA))
