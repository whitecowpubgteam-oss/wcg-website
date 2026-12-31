import numpy as np,cv2;from PIL import Image
W=640;H=int(W*np.float32(1.4));t=lambda x:(np.clip((y:=x*.85)*(2.51*y+.03)/(y*(2.43*y+.59)+.14),0,1)**(1/2.2)*255).astype('u1')
c=Image.new('RGB',(W*4,H),'#0a0e17')
for k in range(4):
    r=np.fromfile(f's2_{k}.raw','f4');n=W*H;x=r[:3*n].reshape(H,W,3);a=r[3*n:].reshape(H,W);x=x/np.maximum(a,.05)[...,None]
    med=np.stack([cv2.medianBlur(x[...,q].copy(),3) for q in range(3)],-1);hot=(x.max(-1)>2.2*med.max(-1)+.03)&(a>.98);x[hot]=med[hot]
    i=cv2.fastNlMeansDenoisingColored(t(x)[...,::-1].copy(),None,4,8,5,17)[...,::-1]
    im=Image.fromarray(np.dstack([i,(np.clip(a,0,1)*255).astype('u1')]));im.save(f'cut{k}.png');c.paste(im,(k*W,0),im)
c.save('cuts.png')
