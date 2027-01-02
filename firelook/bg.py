# our own fire / smoke / stadium background, made with code (no stock or AI picture)
import numpy as np,sys
from scipy.ndimage import zoom,gaussian_filter,map_coordinates
from PIL import Image,ImageDraw,ImageFilter
def noise(h,w,cell,r):
    g=r.random((int(h/cell)+4,int(w/cell)+4));z=zoom(g,cell,order=3)[:h,:w];return z
def fbm(h,w,c,r,o=7,p=.55):
    s=np.zeros((h,w));a=1;t=0
    for i in range(o):
        k=max(2,int(c/2**i));s+=a*noise(h,w,k,r);t+=a;a*=p
        if k==2:break
    return s/t
def warp(f,dx,dy):
    h,w=f.shape;Y,X=np.mgrid[0:h,0:w].astype(float);return map_coordinates(f,[Y+dy,X+dx],order=1,mode='reflect')
def ramp(v,st):
    v=np.clip(v,0,1);x=[s[0] for s in st];return np.stack([np.interp(v,x,[s[1][i] for s in st]) for i in range(3)],-1)
def make(W,H,seed=5,cx=.5,cy=.42,rx=.40,ry=.36,hot='fire',cold='blue',stad=.80):
    r=np.random.default_rng(seed);Y,X=np.mgrid[0:H,0:W].astype(float);u=X/W;v=Y/H
    c=W*.30
    a=fbm(H,W,c,r);b=fbm(H,W,c,r);f=fbm(H,W,c*.75,r);n=warp(f,(a-.5)*W*.85,(b-.5)*W*.85)
    rid=1-np.abs(2*warp(fbm(H,W,c*.55,r),(b-.5)*W*.7,(a-.5)*W*.9)-1);rid=np.clip((rid-.70)/.30,0,1)**1.4
    n=(n-n.min())/(n.max()-n.min());n=np.clip((n-.28)/.5,0,1)
    d=np.sqrt(((u-cx)/rx)**2+((v-cy)/ry)**2);ang=(a-.5)*1.5
    glow=np.clip(1.15-d+ang,0,1)
    H1={'fire':[(0,(0,0,0)),(.18,(60,10,4)),(.38,(190,52,8)),(.58,(255,128,22)),(.78,(255,196,70)),(1,(255,240,190))],'red':[(0,(0,0,0)),(.2,(50,3,8)),(.42,(150,12,24)),(.64,(226,34,44)),(.84,(255,110,90)),(1,(255,214,190))]}[hot]
    C1={'blue':[(0,(3,7,16)),(.35,(8,30,62)),(.62,(24,84,140)),(.84,(92,166,214)),(1,(190,226,244))],'dark':[(0,(5,6,10)),(.4,(24,22,30)),(.7,(66,58,70)),(1,(150,140,150))]}[cold]
    fire=glow*(.20+.36*n+.46*rid);edge=np.clip((d-.62)/.5,0,1)
    smoke=(.14+.95*n**1.15)*edge*(.6+.5*np.clip(np.abs(u-.5)*2.2,0,1))+.34*rid*edge*n
    im=ramp(np.minimum(gaussian_filter(smoke,W/420)*.60,.74),C1);F=ramp(fire*1.06,H1);im=255-(255-im)*(255-F)/255
    L=Image.fromarray(im.clip(0,255).astype('uint8'))
    if stad: # a lit stadium ring at the bottom
        S=Image.new('RGBA',(W,H),(0,0,0,0));g=ImageDraw.Draw(S);y0=int(H*stad);A=W*.62;B=H*.085
        for k in range(34):
            q=k/33;yy=y0+q*H*.11;s=1+.10*np.sin(q*3.1);col=(7+int(7*q),10+int(8*q),20+int(10*q),255)
            g.ellipse([W/2-A*s,yy-B,W/2+A*s,yy+B],fill=col)
        for row,(q,den,al) in enumerate([(.0,420,230),(.26,300,120),(.42,300,160),(.62,240,90),(.8,240,120)]):
            yy=y0+q*H*.11;s=1+.10*np.sin(q*3.1)
            for t in np.linspace(np.pi*.02,np.pi*.98,den):
                if r.random()<.35:continue
                x=W/2+A*s*np.cos(t);y=yy+B*np.sin(t);z=W/1080*r.uniform(.8,2.2)
                c2=(255,205,130) if r.random()<.6 else (190,225,255);g.rectangle([x,y,x+z*2.4,y+z],fill=c2+(int(al*r.uniform(.4,1)),))
            g.arc([W/2-A*s,yy-B,W/2+A*s,yy+B],2,178,fill=(255,190,110,int(al*.55)),width=max(1,int(W/720)))
        gl=S.filter(ImageFilter.GaussianBlur(W/130));L=L.convert('RGBA');L.alpha_composite(S);
        e=np.asarray(L.convert('RGB')).astype(float);G=np.asarray(gl).astype(float);e=255-(255-e)*(255-G[...,:3]*G[...,3:]/255*.55)/255
        m=np.clip((v-stad-.02)/.1,0,1)*(.25+.75*n);m2=(m*.55)[...,None];sm=ramp(.1+.75*n*rid+.35*n,C1)*(u>.5)[...,None]+ramp(.15+.55*n*rid+.3*n,H1)*(u<=.5)[...,None]
        mixw=gaussian_filter((u>.5).astype(float),W*.14)[...,None];sm=ramp(.05+.7*n,C1)*mixw+ramp(.5*n+.25*rid,H1)*(1-mixw)
        e=255-(255-e)*(255-sm*m2)/255;L=Image.fromarray(e.clip(0,255).astype('uint8'))
    sp=Image.new('RGB',(W,H));g=ImageDraw.Draw(sp)
    for i in range(110):
        x=r.normal(cx,.34)*W;y=r.uniform(.03,.99)*H;z=W/1080*abs(r.normal(0,2.6))+.8;t=r.uniform(-.9,.3);l=z*r.uniform(1,4)
        g.line([x,y,x+l*np.sin(t),y-l*np.cos(t)],fill=[(255,150,50),(255,196,96),(255,110,30)][i%3],width=max(1,int(z)))
    sp2=np.asarray(sp.filter(ImageFilter.GaussianBlur(W/260))).astype(float)*1.6+np.asarray(sp.filter(ImageFilter.GaussianBlur(W/1400))).astype(float)
    e=np.asarray(L.convert('RGB')).astype(float);e=255-(255-e)*(255-sp2.clip(0,255))/255
    vg=1-.5*np.clip(np.sqrt(((u-.5)*1.5)**2+((v-.5)*1.25)**2)-.45,0,1);return Image.fromarray((e*vg[...,None]).clip(0,255).astype('uint8'))
