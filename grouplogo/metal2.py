# Premium metal group photo: 3D gold/steel W, carbon background (27 Dec 2026)
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
S=2400;K=S/1200
yy,xx=np.mgrid[0:S,0:S].astype(np.float32)
def place(h,y):
    e=Image.open('emblem.png').convert('RGBA');w=round(h*e.width/e.height);H=round(h*K);W=round(w*K)
    e=e.resize((W,H),Image.LANCZOS);c=Image.new('RGBA',(S,S),(0,0,0,0));c.paste(e,((S-W)//2,round(y*K)));return np.array(c)
def soft(m):return cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6)
def bevel(mask,wid,round_=True):
    m=(mask>.5).astype(np.uint8);d=cv2.distanceTransform(m,cv2.DIST_L2,5);t=np.clip(d/(wid*K),0,1)
    h=np.sqrt(1-(1-t)**2) if round_ else t
    h=cv2.GaussianBlur(h*wid*K,(0,0),3.2)
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8
    n=np.sqrt(gx*gx+gy*gy+1);return -gx/n,-gy/n,1/n
GOLD=([-1,-.7,-.42,-.15,0,.18,.4,.62,.8,1],[(38,20,4),(98,58,14),(150,98,30),(196,142,56),(222,172,82),(240,198,108),(255,236,170),(255,252,232),(232,184,92),(255,240,190)])
LUX=([-1,-.7,-.42,-.15,0,.18,.4,.62,.8,1],[(12,8,5),(46,33,21),(88,66,42),(132,103,68),(158,127,87),(182,151,108),(218,192,150),(250,238,214),(170,138,96),(236,216,180)])
DARK=([-1,-.7,-.42,-.15,0,.18,.4,.62,.8,1],[(6,6,8),(20,21,24),(38,40,45),(62,65,72),(82,86,94),(108,112,121),(168,173,182),(244,247,250),(104,108,117),(206,210,217)])
STEEL=([-1,-.7,-.42,-.15,0,.18,.4,.62,.8,1],[(18,20,24),(70,74,82),(126,131,140),(182,187,195),(214,218,224),(232,235,239),(250,251,253),(255,255,255),(196,201,209),(255,255,255)])
RED=([-1,-.6,-.2,0,.3,.6,.85,1],[(30,0,2),(92,4,8),(158,8,14),(190,12,18),(224,28,34),(255,96,96),(255,190,186),(255,120,120)])
BLACK=([-1,-.4,0,.35,.65,.85,1],[(0,0,0),(5,5,6),(14,14,16),(34,35,39),(120,122,130),(190,192,200),(70,72,78)])
def shade(n,mat,sheen=.16):
    t=-(n[1]*.80+n[0]*.60)
    f=np.sin((xx*.62+yy)/S*7.2+.6)*.55+np.sin((xx-yy*.35)/S*15)*.2      # studio light moving over flat faces
    t=np.clip(t*1.12+f*sheen*n[2],-1,1)
    return np.stack([np.interp(t,mat[0],[c[i] for c in mat[1]]).astype(np.float32) for i in range(3)],-1)
def over(a,b,m):m=np.clip(m,0,1)[...,None];return a*(1-m)+b*m
def carbon(tint,spot):
    p=26;u=(xx//p).astype(int);v=(yy//p).astype(int);k=((u+v)//2)%2==0
    a=np.where(k,np.sin((yy%(p*2))/(p*2)*np.pi),np.sin((xx%(p*2))/(p*2)*np.pi))
    r=np.sqrt((xx-S/2)**2+(yy-S*.40)**2)/S
    l=np.clip(1-r/.44,0,1)**1.4
    base=(9+15*a)[...,None]*np.array(tint,np.float32)
    return base*(.45+1.5*l[...,None])+l[...,None]**2*np.array(spot,np.float32)
def text(s,size,y,ls):
    import base64
    return s,size,y,ls
def tmask(s,size,R,ls):  # curved along the bottom, letters upright
    f=ImageFont.truetype('/tmp/bc800.ttf',round(size*K));im=Image.new('L',(S,S));r=R*K
    adv=[f.getlength(c)+ls*K for c in s];tot=sum(adv)-ls*K;p=-tot/2
    for c,v in zip(s,adv):
        th=(p+(v-ls*K)/2)/(r-size*K*.3);p+=v;q=round(size*K*1.6)*2
        g=Image.new('L',(q,q));ImageDraw.Draw(g).text((q/2,q/2),c,font=f,fill=255,anchor='ms');g=g.rotate(np.degrees(th),Image.BICUBIC)
        x=S/2+r*np.sin(th);y=S/2+r*np.cos(th);im.paste(255,(round(x-q/2),round(y-q/2)),g)
    return np.array(im,np.float32)/255
def make(T):
    img=carbon(T['tint'],T['spot'])
    r=np.sqrt((xx-S/2)**2+(yy-S/2)**2)/K
    # thick polished ring, runs past the crop edge
    ri,ro=T['ring'];m=soft((r>ri));t=(r-ri)/(ro-ri)
    ang=np.arctan2(yy-S/2,xx-S/2)
    nr=-np.cos(np.clip(t,0,1)*np.pi)*.95;nx=nr*np.cos(ang);ny=nr*np.sin(ang)
    ringc=shade((nx,ny,np.sqrt(np.clip(1-nr**2,0,1))),T['rm'],.5)
    sh=np.clip(1-(ri-r)/26,0,1)*(r<=ri);img*=(1-.75*sh**1.5)[...,None]
    img=over(img,ringc,m);img=over(img,np.array([6,5,4],np.float32),soft(r>ro))
    lip=soft(np.abs(r-(ri-7))<3.2);img=over(img,ringc*.9,lip)
    e=place(T['h'],T['y']).astype(np.float32);al=e[...,3]/255;rgb=e[...,:3]
    red=((rgb[...,0]>140)&(rgb[...,1]<90)&(al>.5));lum=rgb.mean(-1)
    light=((lum>120)&~red&(al>.5)).astype(np.uint8)
    n,lab,sta,_=cv2.connectedComponentsWithStats(light,connectivity=4)
    edge=cv2.dilate((al<.5).astype(np.uint8),np.ones((9,9)));out=np.zeros_like(light)
    for i in range(1,n):
        if sta[i,4]>200 and (edge&(lab==i)).any() :out|=(lab==i).astype(np.uint8)
    w=light&(1-out);w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((5,5)))
    a0,a1=[round((T['y']+T['h']*f)*K) for f in (.226,.252)];w[a0:a1]=0
    # shadow + glow behind
    g=cv2.GaussianBlur(cv2.resize(al,(600,600)),(0,0),26);g=cv2.resize(g,(S,S));img=img+g[...,None]*np.array(T['glow'],np.float32)*(r<ri)[...,None]
    s=cv2.GaussianBlur(cv2.resize(np.roll(al,round(16*K),0),(600,600)),(0,0),7);img*=(1-.8*cv2.resize(s,(S,S)))[...,None]
    img=over(img,shade(bevel(al,7),BLACK,.42),soft(al>.5))
    img=over(img,shade(bevel(red,9),T['red'],.2),soft(red))
    img=over(img,shade(bevel(out,8),T['om'],.3),soft(out))
    ws=np.roll(w,(5*2,3*2),(0,1));img*=(1-.45*soft(ws)*(1-soft(w)))[...,None]
    inner=((lum<226)&(w>0)).astype(np.uint8);inner=cv2.morphologyEx(inner,cv2.MORPH_OPEN,np.ones((9,9)));inner[:a1+20]=0
    c=shade(bevel(w,12),T['wm'],.42);c=c*(1.24-.30*np.clip((yy/K-T['y'])/T['h'],0,1))[...,None];img=over(img,c,soft(w));img=over(img,shade(bevel(inner,5),T['wm'],.2)*.72,soft(inner)*.95)
    q=tmask('EST. 2022',T['ts'],T['ty'],9);sh=np.roll(q,(8,4),(0,1));img*=(1-.8*cv2.GaussianBlur(sh,(0,0),5))[...,None]
    img=over(img,shade(bevel(q,6),T['tm'],.25),q)
    return Image.fromarray(np.clip(img,0,255).astype(np.uint8)).resize((1200,1200),Image.LANCZOS)
if __name__=='__main__':
    from fontTools.ttLib import TTFont
    f=TTFont('../potw/barlowcondensed-800-normal.ttf.woff2');f.flavor=None;f.save('/tmp/bc800.ttf')
    B=dict(h=640,y=242.2,ring=(424,520),ts=84,ty=386)
    TH={'R1':dict(B,tint=(2.6,.22,.26),spot=(120,6,10),rm=LUX,red=RED,om=LUX,wm=STEEL,tm=LUX,glow=(70,6,8)),
    'R2':dict(B,tint=(1,1,1),spot=(30,28,25),rm=LUX,red=RED,om=LUX,wm=STEEL,tm=LUX,glow=(110,12,12)),
    'R3':dict(B,tint=(2.6,.22,.26),spot=(120,6,10),rm=DARK,red=RED,om=STEEL,wm=STEEL,tm=STEEL,glow=(70,6,8))}
    O='/home/claude/out/WCG Main group photo '
    for k,T in TH.items():make(T).save(O+k+'.png')
    def crop(a,s):
        N=a.width;x,y,q=.1*N,.1*N,.8*N
        c=a.crop((round(x),round(y),round(x+q),round(y+q))).resize((s,s),Image.LANCZOS)
        m=Image.new('L',(s*4,s*4));ImageDraw.Draw(m).ellipse((0,0,s*4-1,s*4-1),fill=255);return c,m.resize((s,s))
    fb=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
    W=Image.new('RGB',(1500,820),'#000');d=ImageDraw.Draw(W)
    for i,k in enumerate(TH):
        a=Image.open(O+k+'.png');c,m=crop(a,460);W.paste(c,(i*500+20,75),m);d.text((i*500+220,12),k,font=fb(44),fill='#fff')
        c,m=crop(a,173);W.paste(c,(i*500+20,610),m);d.text((i*500+210,655),'WCG eFootball',font=fb(28),fill='#fff');d.text((i*500+210,700),'in Messenger',font=fb(22),fill='#999')
    d.text((20,560),'How it looks in the chat list:',font=fb(24),fill='#aaa')
    W.save(O+'new gold options.png')
