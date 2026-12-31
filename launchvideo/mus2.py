"""Sound of launch film v2. trk.wav = ElevenLabs music (98 BPM, original). Own effects from mus.py on top."""
import re,json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR,a=wavfile.read('trk.wav');a=a.astype(float)/32768;T=60/98;O0=.014
def cutb(b0,b1,f=.006):
    s=a[int((O0+b0*T)*SR):int((O0+b1*T)*SR)].copy() if b1 else a[int((O0+b0*T)*SR):].copy();return s
# track: soft start 8 beats, body 80, last 16 again, final hit + tail
P=[cutb(8,16),cutb(16,96),cutb(80,96),cutb(96,None)[:int(4.2*SR)]]
n=int(.005*SR)
for q in P[1:]: q[:20]*=np.linspace(0,1,20)[:,None]
x=np.concatenate(P);BT=lambda b:(b+8)*T
F=lambda s,f,t:sosfilt(butter(3,f,t,fs=SR,output='sos'),s,axis=0)
# quiet break: beats 60-64 of the body, no bass
i,j=int(BT(60)*SR),int(BT(64)*SR);h=F(x[i-SR//4:j],320,'high')[SR//4:];w=np.minimum(1,np.arange(j-i)/(.03*SR))[:,None];x[i:j]=x[i:j]*(1-w)+h*w*1.25
x[:int(BT(0)*SR)]*=1.5
END=BT(96)+2.7
src=open('mus.py').read();k=src.index('rng=');src2=src[k:src.index("put(.45,fire()")]
g={'np':np,'butter':butter,'sosfilt':sosfilt,'SR':SR,'END':END+1};exec(src2,g);put,whoosh,zap,boom,fire,shine,fx=[g[z] for z in('put','whoosh','zap','boom','fire','shine','fx')]
put(.45,fire(),.6);put(0,boom(),.45);put(2.2,shine(),.28)
s=1
for b in(0,6,16,20,26,32,36,44,48,54,60,64,72,82,88): put(BT(b)-.34,whoosh(),.34,-s*.8,s*.8);put(BT(b),zap(),.07);s=-s
for b in(9,13,23,29,38,40,42,46,51,57,74,76): put(BT(b)-.2,whoosh(.35),.17,s*.6,-s*.6);s=-s
for b in(0,64,82): put(BT(b),boom(),.4)
N=int(3*T*SR);r=np.random.default_rng(5).standard_normal(N);r=F(r,1800,'high')*(np.arange(N)/N)**2.4;put(BT(61),r,.28);q=np.arange(int(2.6*T*SR))/SR;N2=int(4.8*SR);r=np.random.default_rng(6).standard_normal(int(2.2*SR));r=F(r,2200,'high')*(np.arange(len(r))/len(r))**2.6;put(BT(0)-2.2,r,.25)
put(BT(64)+.4,shine(),.28);put(BT(83),shine(),.22);put(BT(88)+.2,fire(1.2),.3)
L=int(END*SR);y=np.zeros((L,2));y[:min(L,len(x))]=x[:L];y+=fx[:L]*.7
f=int(1.6*SR);y[-f:]*=np.linspace(1,0,f)[:,None]**1.4
y=np.tanh(y*1.05);y=y/np.abs(y).max()*.86;wavfile.write('music2.wav',SR,(y*32767).astype('int16'))
json.dump(dict(U=T,BB=1,OFF=8*T,END=round(L/SR,3)),open('grid.json','w'));print(L/SR,int(L/SR*30))
