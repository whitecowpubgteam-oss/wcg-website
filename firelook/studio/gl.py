# our own black and red glitch background: back layer and front layer (front covers the lower bodies)
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
W,H=1620,2025;r=np.random.default_rng(7);Y,X=np.mgrid[0:H,0:W].astype(float);u=X/W;v=Y/H
def streak(r,cw,ch,p):
    c=np.repeat(r.random((H//ch+1,W//cw+1)),ch,0)[:H];return np.repeat(c,cw,1)[:,:W]**p
def cols(r,w):return np.repeat(r.random(W//w+2),w)[:W][None,:]
def rowsn(r,w):return np.repeat(r.random(H//w+2),w)[:H][:,None]
def blob(f,hard):  # f: >0 inside. glitch edge: long vertical streaks, woven lines, small blocks
    n=.55*cols(r,5)+.45*cols(r,17);y2=.5*rowsn(r,4)+.5*rowsn(r,11);b=streak(r,13,5,1.)
    g=f+(n-.5)*.42*hard+(y2-.5)*.16*hard+(b-.5)*.16*hard
    a=np.clip(g/.03,0,1)*hard+np.clip((f+.12)/.34,0,1)*(1-hard);return np.clip(a,0,1)
def col(v0,lo,hi):return np.array(lo)[None,None]*(1-v0[...,None])+np.array(hi)[None,None]*v0[...,None]
soft=gaussian_filter(r.random((H,W)),90);soft=(soft-soft.min())/(soft.max()-soft.min())
# back
base=np.zeros((H,W,3))+np.array([9,9,11]);gr=r.normal(0,5,(H,W,1));bl=streak(r,26,6,7)*gaussian_filter((r.random((H,W))>.9985).astype(float),60)*900
f=.34-np.sqrt(((u-.16)/1.05)**2+((v-.13)/.9)**2)+(soft-.5)*.12
hard=np.clip((v-.12)/.12,0,1)*np.clip((.62-u)/.2+.4,0,1);a=blob(f,hard)
red=col(np.clip(1.15-np.sqrt(((u-.28)/.45)**2+((v-.16)/.3)**2)*.75,0,1),[70,4,10],[219,20,30])
im=base*(1-a[...,None])+red*a[...,None];im+=gr+np.clip(bl,0,1)[...,None]*7
f2=.25-np.sqrt(((u-1.02)/.9)**2+((v-.30)/1.1)**2);im+=(np.clip(f2/.25,0,1)*.42)[...,None]*np.array([150,10,20])
Image.fromarray(im.clip(0,255).astype('uint8')).save('/tmp/fx/gb.jpg',quality=92)
# front
ft=.0+(v-(.868-.10*np.clip((u-.30)/.5,0,1)+.05*np.clip((.3-u)/.3,0,1)+.035*np.sin(u*5+1)))*1.5
a=blob(ft,np.ones((H,W))*np.clip(1.15-np.abs(u-.5)*.4,0,1));a=a*np.clip((v-.715)/.05,0,1);cov=np.clip((v-.76)/.11,0,1)**1.3
red=col(np.clip(1.25-np.sqrt(((u-.6)/.75)**2+((v-.9)/.26)**2)*.75,0,1),[78,5,12],[217,19,29])
rgb=red*a[...,None]+np.array([8,8,10])*(1-a[...,None]);al=np.maximum(a,cov*.93)
Image.fromarray(np.dstack([rgb+gr*a[...,None],al*255]).clip(0,255).astype('uint8'),'RGBA').save('/tmp/fx/gf.webp',quality=90)
Z=Image.open('/tmp/fx/gb.jpg').convert('RGBA');Z.alpha_composite(Image.open('/tmp/fx/gf.webp').convert('RGBA'));Z.convert('RGB').resize((720,900)).save('/tmp/fx/gz.jpg')
