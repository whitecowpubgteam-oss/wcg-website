"""Real-ESRGAN (xinntao, official weights) through onnxruntime, no torch. Weights only are read from the .pth (restricted unpickler)."""
import zipfile,pickle,numpy as np,onnxruntime as ort,collections,sys,time
from PIL import Image
def load(f):
    z=zipfile.ZipFile(f);r=[n for n in z.namelist() if n.endswith('data.pkl')][0];root=r[:-8]
    class St:
        def __init__(s,t):s.t=t
    def rebuild(st,off,size,stride,*a):
        d=np.frombuffer(z.read(root+'data/'+st[2]),dtype=st[1]);return np.lib.stride_tricks.as_strided(d[off:],size,[i*d.itemsize for i in stride]).copy().astype(np.float32)
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if n=='_rebuild_tensor_v2':return rebuild
            if n=='FloatStorage':return np.float32
            if n=='HalfStorage':return np.float16
            if n=='OrderedDict':return collections.OrderedDict
            raise ValueError((m,n))
        def persistent_load(s,p):return p
    d=U(z.open(r)).load();return d.get('params_ema',d.get('params',d))
def vi(n):
    o=b''
    n&=(1<<64)-1
    while n>127:o+=bytes([n&127|128]);n>>=7
    return o+bytes([n])
def L(f,b):
    b=b.encode() if isinstance(b,str) else b;return vi(f<<3|2)+vi(len(b))+b
I=lambda f,n:vi(f<<3)+vi(n)
class G:
    def __init__(s):s.n=[];s.i=[];s.c=0
    def w(s,a,name):
        a=np.asarray(a);s.i.append(L(5,b''.join(I(1,x) for x in a.shape)+I(2,7 if a.dtype==np.int64 else 1)+L(8,name)+L(9,a.tobytes())));return name
    def op(s,t,ins,**k):
        s.c+=1;o=f't{s.c}';at=b''
        for a,v in k.items():
            if isinstance(v,list):q=b''.join(I(8,x) for x in v)+I(20,7)
            elif isinstance(v,str):q=L(4,v)+I(20,3)
            elif isinstance(v,float):q=vi(2<<3|5)+np.float32(v).tobytes()+I(20,1)
            else:q=I(3,v)+I(20,2)
            at+=L(5,L(1,a)+q)
        s.n.append(L(1,b''.join(L(1,x) for x in ins)+L(2,o)+L(4,t)+at));return o
    def save(s,out,f):
        v=lambda n:L(1,n)+L(2,L(1,I(1,1)+L(2,b''.join(L(1,L(2,d)) for d in(n+'a',n+'b',n+'c',n+'d')))))
        s.n.append(L(1,L(1,out)+L(2,'y')+L(4,'Identity')));g=b''.join(s.n)+L(2,'g')+b''.join(s.i)+L(11,v('x'))+L(12,v('y'));open(f,'wb').write(I(1,8)+L(7,g)+L(8,L(1,'')+I(2,13)))
def build(d,f):
    g=G();cv=lambda n,x:g.op('Conv',[x,g.w(d[n+'.weight'],n+'w'),g.w(d[n+'.bias'],n+'b')],pads=[1]*4,kernel_shape=[3,3]);lr=lambda x:g.op('LeakyRelu',[x],alpha=.2)
    sc2=g.w(np.array([1,1,2,2],np.float32),'s2');sc4=g.w(np.array([1,1,4,4],np.float32),'s4');up=lambda x,s:g.op('Resize',[x,'',s],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor')
    if 'conv_first.weight' in d:
        k=g.w(np.array(.2,np.float32),'k');f0=x=cv('conv_first','x')
        for b in range(23):
            r=x
            for j in(1,2,3):
                xs=[x]
                for c in range(1,6):
                    y=cv(f'body.{b}.rdb{j}.conv{c}',g.op('Concat',xs,axis=1) if c>1 else x)
                    if c<5:xs.append(lr(y))
                x=g.op('Add',[g.op('Mul',[y,k]),x])
            x=g.op('Add',[g.op('Mul',[x,k]),r])
        x=g.op('Add',[f0,cv('conv_body',x)]);x=lr(cv('conv_up1',up(x,sc2)));x=lr(cv('conv_up2',up(x,sc2)));x=cv('conv_last',lr(cv('conv_hr',x)))
    else:
        x='x';N=max(int(k.split('.')[1]) for k in d)
        for i in range(N+1):
            w=d[f'body.{i}.weight'];x=cv(f'body.{i}',x) if w.ndim==4 else g.op('PRelu',[x,g.w(w.reshape(-1,1,1),f'p{i}')])
        x=g.op('Add',[g.op('DepthToSpace',[x],blocksize=4,mode='CRD'),up('x',sc4)])
    g.save(x,f)
def run(S,a,t=192,p=16):
    a=a.astype(np.float32)/255;H,W=a.shape[:2];b=np.pad(a,((p,p),(p,p),(0,0)),'reflect');o=np.zeros((H*4,W*4,3),np.float32)
    for y in range(0,H,t):
        for x in range(0,W,t):
            h,w=min(t,H-y),min(t,W-x);q=S.run(None,{'x':b[y:y+h+2*p,x:x+w+2*p].transpose(2,0,1)[None]})[0][0].transpose(1,2,0);o[y*4:(y+h)*4,x*4:(x+w)*4]=q[p*4:(p+h)*4,p*4:(p+w)*4]
    return (o.clip(0,1)*255).round().astype('uint8')
if __name__=='__main__':
    A=load('models/realesr-general-x4v3.pth');B=load('models/realesr-general-wdn-x4v3.pth');build({k:.5*A[k]+.5*B[k] for k in A},'models/gen.onnx');build(load('models/RealESRGAN_x4plus.pth'),'models/x4.onnx')
    for k,f in((4,'d99de293'),(5,'ddc0f4b5')):
        im=np.asarray(Image.open(f'/mnt/user-data/uploads/{f}-image.jpg').convert('RGB'))
        for m in('gen','x4'):
            t=time.time();S=ort.InferenceSession(f'models/{m}.onnx');Image.fromarray(run(S,im)).save(f'u{k}_{m}.png');print(k,m,round(time.time()-t),flush=True)
