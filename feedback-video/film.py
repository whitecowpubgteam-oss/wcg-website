import json,sys,subprocess,os,re
from playwright.sync_api import sync_playwright
W=[w for w in json.load(open('words2.json')) if w.get('type')=='word' and w['text'][0]!='[']
fix={'প্রবলেম!':'Problem!','আইডিয়া!':'Idea!','ফিডব্যাক':'Feedback','ফিডব্যাক!':'Feedback!','মোর-এ':'More-এ','গুগল':'Google','প্লে-তে':'Play-তে','সেন্ড':'Send'}
T=[[w['text'],w['start'],w['end']] for w in W];o=[];i=0
while i<len(T):
    a=T[i]
    if a[0]=='ডব্লিউ':o.append(['WCG',a[1],T[i+2][2]]);i+=3;continue
    if a[0]=='আই' and T[i+1][0]=='লাইক':o.append(['I like it!',a[1],T[i+2][2]]);i+=3;continue
    o.append([fix.get(a[0],a[0]),a[1],a[2]]);i+=1
cap=[];cur=[]
for w in o:
    cur.append(w);n=sum(len(x[0])+1 for x in cur)
    if w[0][-1] in '।!?' or (w[0][-1]==',' and n>14) or n>27:cap.append(cur);cur=[]
m=[]
for c in cap:
    L=lambda z:sum(len(x[0])+1 for x in z)
    if m and L(c)<13 and c[0][1]-m[-1][-1][2]<.5 and L(m[-1])+L(c)<32:m[-1]+=c
    else:m.append(c)
m=[[c[0][1]-.05,c[-1][2],c] for c in m]
for i,c in enumerate(m):c[1]=min(c[1]+.5,m[i+1][0]) if i+1<len(m) else c[1]+1.4
if __name__=='__main__' and sys.argv[1]=='still':print('\n'.join(f"{c[0]:.1f}-{c[1]:.1f} {' '.join(x[0] for x in c[2])}" for c in m))
H=open('film.html',encoding='utf-8').read().replace('__W__','0').replace('__R__',open('r.json').read()).replace('__CAP__',json.dumps(m,ensure_ascii=False));open('f.html','w',encoding='utf-8').write(H)
END=61.6;FPS=30
def page(p):
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport=dict(width=1080,height=1920));g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('file:///home/claude/fbvid/f.html');g.evaluate('window.ready');return b,g
with sync_playwright() as p:
    if sys.argv[1]=='still':
        from PIL import Image
        L=[float(x) for x in sys.argv[2].split(',')];b,g=page(p);n=6;w=320;hh=569;O=Image.new('RGB',(n*(w+6),-(-len(L)//n)*(hh+6)),'#555')
        for i,t in enumerate(L):
            g.evaluate('t=>seek(t)',t);g.screenshot(path='/tmp/fs.png');O.paste(Image.open('/tmp/fs.png').convert('RGB').resize((w,hh)),(i%n*(w+6),i//n*(hh+6)))
        O.save('k.jpg',quality=90);b.close()
    else:
        k,a,z=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);b,g=page(p);f=f'v{k}.tmp.mp4'
        ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate {FPS} -c:v mjpeg -i - -vf format=yuv420p -c:v libx264 -crf 19 -preset veryfast -g 30 {f}'.split(),stdin=subprocess.PIPE)
        for i in range(a,z): g.evaluate('t=>seek(t)',i/FPS*1.07);ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();assert ff.wait()==0;os.rename(f,f'v{k}.mp4');b.close();print('ok',k)
