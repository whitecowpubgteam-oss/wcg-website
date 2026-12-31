"""Launch film sound: own hype beat (beds.py), longer, with a break, cowbell in the 2nd half, and effects on each cut. No samples, no copyright."""
import sys,json,numpy as np;sys.path.insert(0,'/home/claude/wcg-app-private/app-intro-video')
import re
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=44100;BT=60/140;BAR=4*BT;END=57.5
src=open('/home/claude/wcg-app-private/app-intro-video/beds.py').read()
# break of 2 bars (24-26): no drums or bass; cowbell line from bar 14
src=src.replace("        if kind=='hype':\n","        brk=24<=(b+.01)/(4*bt)<26\n        if kind=='hype' and brk:\n            if pos==0:[add(wet,b,saws(n(m),bt*3.9,1900,.25,.5),.17,p) for m,p in zip(ch,(-.6,0,.6))];add(wet,b,taiko(50),.5)\n            m=[76,79,81,84][pos];add(wet,b,pluck(n(m),bt*1.4,3200),.2,.2)\n        if kind=='hype' and not brk:\n            if (b+.01)/(4*bt)>=14:\n                cm=[69,None,69,72,None,69,76,74] if bar%2==0 else [69,69,None,72,74,None,72,67]\n                for h in(0,1):\n                    c=cm[(k*2+h)%8]\n                    if c:\n                        x=T(.32);f=n(c);s=(np.sign(np.sin(2*np.pi*f*x))+np.sign(np.sin(2*np.pi*f*1.48*x)))*np.exp(-x/.09);add(wet,b+h*bt/2,F(s,[500,5200],'band'),.15,-.25)\n",1)
g={'__name__':'x'};exec(src,g)
D=3*BAR;m=g['make']('hype',END,D)
rng=np.random.default_rng(3)
fx=np.zeros((int(SR*END),2))
F=lambda s,f,t:sosfilt(butter(3,f,t,fs=SR,output='sos'),s)
def put(t,s,gn,p0=0,p1=0):
    i=int(t*SR);
    if i<0:s=s[-i:];i=0
    j=min(len(fx),i+len(s));s=s[:j-i];p=np.linspace(p0,p1,len(s));fx[i:j,0]+=gn*s*np.cos((p+1)*np.pi/4)*1.4;fx[i:j,1]+=gn*s*np.sin((p+1)*np.pi/4)*1.4
def whoosh(d=.55):
    N=int(d*SR);x=np.arange(N)/N;n=rng.standard_normal(N);e=np.exp(-((x-.62)/.2)**2);lo=F(n,[300,1500],'band');hi=F(n,[1500,7000],'band');return (lo*(1-x)+hi*x)*e*1.6
def zap(d=.3):
    x=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(2400*x-3600*x*x))*np.exp(-x/.07)*.5+F(rng.standard_normal(len(x)),5000,'high')*np.exp(-x/.04)*.5
def boom(d=1.8):
    x=np.arange(int(d*SR))/SR;return np.tanh(1.8*np.sin(2*np.pi*(38*x+4*(1-np.exp(-x*11))))*np.exp(-x/.5))+F(rng.standard_normal(len(x)),2200,'low')*np.exp(-x/.12)
def fire(d=1.7):
    x=np.arange(int(d*SR))/SR;n=F(rng.standard_normal(len(x)),[200,2600],'band');c=(rng.random(len(x))>.9993)*rng.random(len(x))*9;c=F(c,1200,'high');return (n*.35+c)*np.sin(np.pi*np.minimum(1,x/d))**.7
def shine(d=1.4):
    x=np.arange(int(d*SR))/SR;return sum(np.sin(2*np.pi*f*x)*np.exp(-np.clip(x-o,0,None)/.35)*(x>=o) for f,o in((2093,0),(2637,.06),(3136,.12),(4186,.18)))*.25
put(.45,fire(),.55);put(.0,boom(),.5);put(2.2,shine(),.3)
cuts=[3,5,6,7,8,10,12,13,14,16,18,20,22,24,26,29]
s=1
for c in cuts:
    t=c*BAR;put(t-.34,whoosh(),.42,-s*.8,s*.8);put(t,zap(),.10);s=-s
for c in(4,9,11,15,17,19,21,22.5,23,23.5): put(c*BAR-.2,whoosh(.35),.22,s*.6,-s*.6);s=-s
for c in(3,26,29): put(c*BAR,boom(),.6)
put(26.25*BAR,shine(),.35);put(29.4*BAR,shine(),.3)
a=m[:len(fx)]+fx*.75;a=np.tanh(a*1.1)
f=int(2.4*SR);E0=int(55.9*SR);a[E0-f:E0]*=np.linspace(1,0,f)[:,None]**1.3;a=a[:E0];a=a/np.abs(a).max()*.9
wavfile.write('music.wav',SR,(a*32767).astype('int16'))
print(len(a)/SR,[round(float(np.sqrt((a[int(i*BAR*SR):int((i+1)*BAR*SR)]**2).mean())),2) for i in range(32)])
