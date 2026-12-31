import cv2,numpy as np
a=cv2.imread('/mnt/user-data/uploads/e36f02de-image.jpg');h,w=a.shape[:2];s=4;b=cv2.resize(a,(w//s,h//s),interpolation=cv2.INTER_AREA);m=np.zeros(b.shape[:2],np.uint8)
for x0,y0,x1,y1 in((130,255,920,910),(985,255,1590,790),(1590,480,2520,880)): m[y0//s:y1//s,x0//s:x1//s]=255
c=cv2.inpaint(b,m,9,cv2.INPAINT_TELEA);bl=cv2.GaussianBlur(c,(0,0),14);k=cv2.GaussianBlur(m,(0,0),5)[...,None]/255.
c=(c*(1-k*.75)+bl*k*.75).astype(np.uint8);C=cv2.resize(c,(w,h),interpolation=cv2.INTER_CUBIC);K=cv2.GaussianBlur(cv2.resize(m,(w,h)),(0,0),10)[...,None]/255.;K=np.clip(K*1.6,0,1)
n=np.random.default_rng(1).normal(0,3,(h,w,1));o=np.clip(a*(1-K)+(C+n)*K,0,255).astype(np.uint8);cv2.imwrite('/tmp/clean.jpg',o,[1,92]);cv2.imwrite('/tmp/clean_s.jpg',cv2.resize(o,(1288,725)))
