"""Speed test on a slowed-down phone (4x slower processor, slow 4G) and on desktop. Same method as the Step 2 report."""
import subprocess,os,time,atexit
srv=subprocess.Popen(["python3",os.path.join(os.path.dirname(os.path.abspath(__file__)),"gzserver.py")],cwd=os.path.join(os.path.dirname(os.path.abspath(__file__)),".."));atexit.register(srv.kill);time.sleep(1)
import sys,json
from playwright.sync_api import sync_playwright as P
base=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8765/'
I="""window.__l=[];window.__s=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>__l.push([Math.round(e.startTime),(e.element||{}).tagName,(e.url||'').split('/').pop()||((e.element||{}).textContent||'').slice(0,30)]))).observe({type:'largest-contentful-paint',buffered:true});
const nm=n=>{if(!n)return'?';if(n.nodeType!==1)n=n.parentElement;if(!n)return'?';const s=n.closest('section,footer,header');return (s?(s.id||s.className||s.tagName):'')+'>'+(n.id||String(n.className||n.tagName).slice(0,24))};
new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(!e.hadRecentInput)__s.push([Math.round(e.startTime),+e.value.toFixed(4),[...new Set((e.sources||[]).map(x=>nm(x.node)+' '+Math.round(x.previousRect.y)+'>'+Math.round(x.currentRect.y)+' h'+Math.round(x.previousRect.height)+'>'+Math.round(x.currentRect.height)))].slice(0,3)])})).observe({type:'layout-shift',buffered:true})"""
def cls(s):# session windows, as Google counts
    best=cur=0;st=la=None
    for t,v,_ in s:
        if st is None or t-la>1000 or t-st>5000:cur=0;st=t
        cur+=v;la=t;best=max(best,cur)
    return best
with P() as p:
  b=p.chromium.launch()
  for nme,w,h,dpr,cpu,thr in (('phone slow4G',360,780,2,4,1),('phone 412',412,915,2.6,4,1),('desktop',1366,768,1,1,0)):
    c=b.new_context(viewport={'width':w,'height':h},is_mobile=w<800,has_touch=w<800,device_scale_factor=dpr);g=c.new_page();by={};er=[]
    g.on('pageerror',lambda e:er.append(str(e)[:120]))
    g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort())
    s=c.new_cdp_session(g);s.send('Network.enable');U={}
    s.on('Network.responseReceived',lambda e:U.__setitem__(e['requestId'],e['response']['url']))
    s.on('Network.loadingFinished',lambda e:by.__setitem__(U.get(e['requestId'],'?'),by.get(U.get(e['requestId'],'?'),0)+e['encodedDataLength']))
    if thr:
      s.send('Emulation.setCPUThrottlingRate',{'rate':cpu});s.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':1.6e6/8,'uploadThroughput':750e3/8})
    g.add_init_script(I);g.goto(base,wait_until='load',timeout=90000);ld=g.evaluate('performance.timing.loadEventEnd-performance.timing.navigationStart')
    g.wait_for_timeout(5000);sz=sum(by.values())
    n0=len(by);S=g.evaluate('__s');L=g.evaluate('__l')
    # then scroll through like a visitor
    H=g.evaluate('document.documentElement.scrollHeight');y=0
    while y<H:
      y+=h*.8;g.mouse.wheel(0,h*.8) if w>800 else g.evaluate('y=>scrollTo(0,y)',y);g.wait_for_timeout(350)
    S2=g.evaluate('__s');fcp=g.evaluate("(performance.getEntriesByName('first-contentful-paint')[0]||{}).startTime|0")
    print(f'## {nme}: FCP {fcp} LCP {L[-1]} load {ld} | first load {sz/1048576:.2f} MB {n0} files | CLS {cls(S):.3f} | with scrolling {cls(S2):.3f}, {sum(by.values())/1048576:.2f} MB err {er}')
    print('  LCPs',L)
    for x in sorted(S2,key=lambda x:-x[1])[:7]:print('  shift',x)
    if w!=412:print('  top',[(k.split('8765')[-1][:46],v//1024) for k,v in sorted(by.items(),key=lambda x:-x[1])[:26]])
    c.close()
  b.close()
