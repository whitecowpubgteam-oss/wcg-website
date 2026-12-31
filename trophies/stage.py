import numpy as np,cv2,random
from PIL import Image,ImageDraw,ImageFilter,ImageChops
def stage(W,H,items,floor,out):
    # items: (k,cx,width,base)
    bg=np.zeros((H,W,3),'f4');yy,xx=np.mgrid[0:H,0:W].astype('f4')
    bg+=np.array([7,11,18])
    g=np.exp(-(((xx-W/2)/(W*.42))**2+((yy-floor*.62)/(H*.42))**2));bg+=g[...,None]*np.array([74,10,20])
    L=Image.new('L',(W,H));
    def beam(x0,y0,x1,w,a):
        nonlocal bg
        m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon([(x0-3,y0),(x0+3,y0),(x1+w,floor+H*.05),(x1-w,floor+H*.05)],fill=255);m=m.filter(ImageFilter.GaussianBlur(W*.008+4));d=np.clip(1.15-(yy-y0)/(floor-y0+1),0,1);bg+= (np.asarray(m,'f4')/255*d*a)[...,None]*np.array([215,34,52])
    n=9 if W>H*1.4 else 6
    for i in range(n):
        f=(i+.5)/n;x=W*f;y=H*(.05+.05*np.sin(np.pi*f));beam(x,y,W*(.5+(f-.5)*.35),W*.045,.34)
        r=np.exp(-(((xx-x)**2+(yy-y)**2)/(2*(H*.011)**2)));bg+=r[...,None]*np.array([255,170,170]);r=np.exp(-(((xx-x)**2+(yy-y)**2)/(2*(H*.05)**2)));bg+=r[...,None]*np.array([190,25,40])*.7
    random.seed(4)
    crowd=Image.new('L',(W,H));d=ImageDraw.Draw(crowd)
    for _ in range(int(W*1.1)):
        x=random.random()*W;y=floor-random.random()**1.5*H*.16;s=random.random()*H*.0022+.7;d.ellipse((x-s,y-s,x+s,y+s),fill=random.randint(40,170))
    bg+=(np.asarray(crowd.filter(ImageFilter.GaussianBlur(1.2)),'f4')/255)[...,None]*np.array([190,70,80])*.55
    fl=yy>floor;t=np.clip((yy-floor)/(H-floor),0,1)
    ref=bg[np.clip((2*floor-yy).astype(int),0,H-1),xx.astype(int)];ref=cv2.GaussianBlur(ref,(0,0),H*.016)
    bg=np.where(fl[...,None],ref*.42*(1-t[...,None]*.6)+np.array([5,6,10]),bg);bg+=np.exp(-((yy-floor)/2.2)**2)[...,None]*np.array([200,40,55])*.8
    im=Image.fromarray(np.clip(bg,0,255).astype('u1')).convert('RGBA')
    d=ImageDraw.Draw(im);
    for _ in range(int(W*H/9000)):
        x=random.random()*W;y=random.random()*floor*.8;a=random.random()*3.14;s=H*(.004+.005*random.random());c=random.choice([(232,190,96),(214,28,42),(245,226,170)]);p=[(x+s*1.5*np.cos(a+q)*.9,y+s*np.sin(a+q)) for q in (0,1.2,3.14,4.3)];o=Image.new('RGBA',(W,1));d.polygon(p,fill=c+(255,))
    for k,cx,w,b in items:
        t=Image.open(f'r/cut{k}.png');h=int(w*896/640);t=t.resize((int(w),h),3);bb=int(h*.966);x=int(cx-w/2)
        r=t.crop((0,0,int(w),bb)).transpose(1);m=np.asarray(r.split()[3],'f4')*np.clip(.42-np.arange(bb)[:,None]/(H-floor+30)*.42,0,1);r=r.filter(ImageFilter.GaussianBlur(2));r.putalpha(Image.fromarray(m.astype('u1')));im.alpha_composite(r.crop((0,0,int(w),max(1,min(bb,H-int(b))))),(max(x,0),int(b))) if x>=0 else im.alpha_composite(r.crop((-x,0,int(w),max(1,min(bb,H-int(b))))),(0,int(b)))
        s=Image.new('L',(W,H));ImageDraw.Draw(s).ellipse((cx-w*.27,b-w*.03,cx+w*.27,b+w*.03),fill=190);im.paste((0,0,0),(0,0),s.filter(ImageFilter.GaussianBlur(w*.02)))
        gl=Image.new('L',(W,H));ImageDraw.Draw(gl).ellipse((cx-w*.36,b-h*.86,cx+w*.36,b-h*.12),fill=60);im.paste((255,205,130),(0,0),gl.point(lambda q:q*.55).filter(ImageFilter.GaussianBlur(w*.13)))
        im.alpha_composite(t.crop((max(-x,0),0,int(w),h)),(max(x,0),int(b)-bb))
    im.convert('RGB').save(out,quality=92)
stage(2800,1120,[(2,560,560,930),(3,2240,560,930),(0,1130,720,960),(1,1680,720,960)],850,'stpc.jpg')
stage(1200,1020,[(2,150,385,810),(3,1048,365,810),(0,442,545,836),(1,750,545,836)],720,'stph.jpg')
