import sys,json,subprocess,os
from playwright.sync_api import sync_playwright
V=os.environ.get('V')
H=open('filmv.html' if V else 'film.html',encoding='utf-8').read().replace('__HD__',open('heads.json').read()).replace('w/__LOGO__','logo.png').replace('__ICON__','icon-512.png');G=json.load(open('grid.json'));H=H.replace('__U__',str(G['U'])).replace('__BB__',str(G['BB'])).replace('__OFF__',str(G['OFF'])).replace('__END__',str(G['END']));open('fv.html' if V else 'f.html','w',encoding='utf-8').write(H)
FPS=30
def page(p):
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport=dict(width=1080,height=1920) if V else dict(width=1920,height=1080));g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.on('requestfailed',lambda r:print('FAIL',r.url[-60:]));g.goto('file:///home/claude/launch/'+('fv.html' if V else 'f.html'));g.evaluate('window.ready');return b,g
with sync_playwright() as p:
    if sys.argv[1]=='still':
        from PIL import Image
        T=[float(x) for x in sys.argv[2].split(',')];b,g=page(p);import time;n=int(sys.argv[3]) if len(sys.argv)>3 else 4;w=640 if n==4 else 1000;w=330 if V else w;hh=w*16//9 if V else w*9//16;W=Image.new('RGB',(n*(w+6),-(-len(T)//n)*(hh+6)),'#555')
        for i,t in enumerate(T):
            q=time.time();g.evaluate('t=>seek(t)',t);g.screenshot(path='/tmp/fs.png');im=Image.open('/tmp/fs.png').convert('RGB');W.paste(im.resize((w,hh)),(i%n*(w+6),i//n*(hh+6)))
        print('last',time.time()-q);W.save('/tmp/FS.png');b.close()
    else:
        k,a,z=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);b,g=page(p);f=f'v{k}.tmp.mp4'
        ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate {FPS} -c:v mjpeg -i - -vf format=yuv420p -c:v libx264 -crf 18 -preset veryfast -g 30 {f}'.split(),stdin=subprocess.PIPE)
        for i in range(a,z): g.evaluate('t=>seek(t)',i/FPS);ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();assert ff.wait()==0;os.rename(f,f'v{k}.mp4');b.close();print('ok',k)
