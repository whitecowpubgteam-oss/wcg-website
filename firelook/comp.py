import base64,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
b=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open('/tmp/fx/'+f,'rb').read()).decode()
src=open('tools/group/group.py',encoding='utf-8').read()
def one(a,c):
    global s;assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,c)
for v,bg,l,r,ac,bd in(('f','pf.jpg','#ff9a3c','#3f9cf0','#FFC24A','#7a4a14'),('r','pr.jpg','#ff3b4a','#ff8a5c','#FF5A66','#6b1a22')):
    s=src
    one("radial-gradient(800px 620px at 50% 38%,#7c5410,#2c1c08 50%,transparent 78%),#070B12","linear-gradient(transparent 56%,#05080fe6 70%),url("+b(bg)+") 50% 0/100% 100%")
    one("filter:drop-shadow(0 4px 12px #0009);","filter:drop-shadow(-3px -1px 5px "+l+"cc) drop-shadow(3px -1px 6px "+r+"bb);")
    one("filter:drop-shadow(0 0 40px #E5A93B55)","filter:drop-shadow(0 5px 0 #2a0d02) drop-shadow(0 0 26px #000a)")
    s=s.replace("background:linear-gradient(transparent,#070B12 92%)","background:linear-gradient(transparent,#05080fd9 88%)")
    one(".t span{{color:#E5A93B}}",".t span{{color:"+ac+"}}.fd{{display:none!important}}.st{{-webkit-mask:linear-gradient(#000 84%,transparent 99%)}}")
    one(".r{{background:#111724;border:2px solid #6b4c16}}",".r{{background:#0a101ce6;border:2px solid "+bd+"}}")
    one("f'/tmp/lg/c{K}.png',2","'/tmp/fx/poster_"+v+".png',1.5")
    open(f'/tmp/fx/gp_{v}.py','w',encoding='utf-8').write(s)
    print(subprocess.run([sys.executable,f'/tmp/fx/gp_{v}.py','wins','250'],capture_output=True,text=True))
from playwright.sync_api import sync_playwright as P
def css(n,h):
    rim="filter:drop-shadow(-2px -1px 3px %s) drop-shadow(2px -1px 4px %s)!important"
    F=rim%('#ff9a3ccc','#3f9cf0aa');R=rim%('#ff3b4acc','#ff8a5c99')
    return f'''#wapp .nzh{{background:linear-gradient(#0000 46%,#06080dee 78%,#06080d),url({b(n)}) 50% 20%/cover!important}}#wapp .nzh .nzc{{{R if n=='wr.jpg' else F}}}#wapp .nzh:before,#wapp .nzh:after{{display:none!important}}#wapp .nzh .nzn{{color:#fff!important;-webkit-text-fill-color:#fffffff0;-webkit-text-stroke:0!important;opacity:1!important;text-shadow:0 3px 18px #000c}}
#wapp .sth{{background:linear-gradient(#08090dcc,#08090d00 90px,#08090d00 48%,#08090d 82%),url({b(h)}) 50% 0/auto 480px no-repeat,#08090d!important}}#wapp .sth .p{{{(R if h=='wr.jpg' else F).replace('!important','')}!important}}#wapp .sth .wkt b,#wapp .sth .wkt b *{{color:#fff!important;-webkit-text-fill-color:#fff;-webkit-text-stroke:0!important;text-shadow:0 3px 16px #000c}}'''
with P() as p:
    br=p.chromium.launch(args=["--host-resolver-rules=MAP * 127.0.0.1:9, EXCLUDE localhost"])
    for v,c in(('f',css('wf.jpg','wf.jpg')),('r',css('wr.jpg','wr.jpg'))):
        g=br.new_page(viewport={'width':396,'height':860},device_scale_factor=2.5)
        g.add_init_script("localStorage.wcgAppMe=JSON.stringify({name:'Romel Is Romeo',ok:true});localStorage.wcgIn='1'")
        g.goto('http://localhost:8765/?apptest',wait_until='domcontentloaded');g.wait_for_timeout(3600);g.add_style_tag(content=c);g.wait_for_timeout(900);g.screenshot(path=f'/tmp/fx/home_{v}.png')
        g.click('#wapp .tab [data-a="tab:news"]');g.wait_for_timeout(1500);g.screenshot(path=f'/tmp/fx/news_{v}.png')
