# bed for the feedback video: our own 98 BPM track, full energy from the first beat, final hit on the last word
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR,a=wavfile.read('trk.wav');a=a.astype(float)/32768;T=60/98;O0=.014
x=a[int((O0+16*T)*SR):].copy();x[:30]*=np.linspace(0,1,30)[:,None]
END=51.5
src=open('mus.py').read();k=src.index('rng=');g={'np':np,'butter':butter,'sosfilt':sosfilt,'SR':SR,'END':END+1};exec(src[k:src.index("put(.45,fire()")],g)
put,whoosh,zap,boom,fire,shine,fx=[g[z] for z in('put','whoosh','zap','boom','fire','shine','fx')]
V=lambda t:t/1.07
put(0,boom(),.5);s=1
for c in(5.97,14.1,17.68,26.55,39.05,44.42):put(V(c)-.24,whoosh(),.5,-s*.8,s*.8);put(V(c),boom(),.22);s=-s
def tap():
    n=int(.09*SR);q=np.arange(n)/SR;return np.sin(2*np.pi*(1500*q-4200*q*q))*np.exp(-q*55)
def pop():
    n=int(.13*SR);q=np.arange(n)/SR;return np.sin(2*np.pi*(420*q+1900*q*q))*np.exp(-q*28)
def ok():
    o=np.zeros(int(.8*SR))
    for i,f in enumerate((784,1047,1568)):
        q=np.arange(len(o)-int(i*.09*SR))/SR;o[int(i*.09*SR):]+=(np.sin(2*np.pi*f*q)+.3*np.sin(4*np.pi*f*q))*np.exp(-q*7)*.5
    return o
for c in(22.25,25.85,28.75,30.4,32.3,37.15):put(V(c),tap(),.75)
for c in(9.9,12.4,14.15,15.45,16.6,45.5,46.8,48.25,48.8):put(V(c),pop(),.4)
for i in range(22):put(V(33.45+i*.14),tap()[:900]*.5,.16)
put(V(37.7),ok(),.5);put(V(52.35),shine(),.25)
L=int(END*SR);y=np.zeros((L,2));m=min(L,len(x));y[:m]=x[:m];y[-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR))[:,None]
z=np.tanh(fx[:L]);print(np.abs(y).max(),np.abs(z).max(),m/SR)
wavfile.write('../fbvid/bed.wav',SR,(np.clip(y,-1,1)*32767).astype('int16'));wavfile.write('../fbvid/sfx.wav',SR,(z/max(1,np.abs(z).max())*.9*32767).astype('int16'))
