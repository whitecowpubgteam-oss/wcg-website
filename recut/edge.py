"""python3 tools/recut/edge.py in.webp out.webp px : takes px pixels off the edge and the background colour out of it (for players without an original)"""
import sys,numpy as np
from scipy.ndimage import distance_transform_edt as EDT,gaussian_filter as G
from PIL import Image
i,o,n=sys.argv[1],sys.argv[2],float(sys.argv[3]);im=Image.open(i).convert('RGBA');a=np.asarray(im).astype(float);d=EDT(np.pad(a[...,3],((0,0),(0,0)))>150);dd=d.copy();h=a.shape[0]
al=np.clip((G(d,1.6)-n)/2.2,0,1);al=np.maximum(al,0);b=np.zeros_like(al)
ix=EDT(~(d>n+5),return_distances=False,return_indices=True);c=a[ix[0],ix[1],:3];k=np.clip((d-n-1)/5,0,1)[...,None];r=a[...,:3]*k+c*(1-k)
al[-3:]=al[-4];Image.fromarray(np.dstack([r,al*255]).clip(0,255).astype('uint8'),'RGBA').save(o,quality=92,method=6)
