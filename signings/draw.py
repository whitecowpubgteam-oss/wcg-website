import sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
F='''@font-face{font-family:B;font-weight:700;src:url(barlow-700.woff2)}@font-face{font-family:B;font-weight:800;src:url(barlow-800.woff2)}@font-face{font-family:I;src:url(inter.woff2);font-weight:100 900}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Anton;color:#fff;background:#07080c}body>*{position:absolute}.fit{white-space:nowrap;transform-origin:0 0;line-height:1;text-transform:uppercase}'''
FIT='''<script>document.fonts.ready.then(()=>document.querySelectorAll('[data-w]').forEach(e=>{const s=+e.dataset.w/e.scrollWidth,h=+e.dataset.h;e.style.transform=`scale(${s},${h/e.offsetHeight})`}))</script>'''
def Fd(p):
    a,b=p['n'];return F+'''.two{left:0;right:0;top:982px;text-align:center;line-height:1;text-transform:uppercase;filter:drop-shadow(0 8px 16px #000)}.two div{font-size:70px;letter-spacing:3px}.two b{display:block;font-weight:400;font-size:112px;letter-spacing:8px;color:#ff3347;margin-top:-2px}.bg{inset:0;background:url(stad.jpg)}.hal{left:90px;top:70px;width:900px;height:900px;background:radial-gradient(circle,#ff2a3f99,#d61c2a55 40%,#0000 68%)}
.cr{left:200px;top:86px;width:680px;filter:drop-shadow(0 0 5px #fff8) drop-shadow(0 0 46px #ff2338)}.sh{inset:0;background:radial-gradient(430px 560px at 50% 60%,#0008,#0000)}
.pl{filter:drop-shadow(0 0 1px #000) drop-shadow(-3px 0 5px #ff5a66aa) drop-shadow(3px 0 5px #ff5a66aa) drop-shadow(0 22px 40px #000d)}.pl.hd{z-index:1;filter:drop-shadow(0 0 14px #ff3a4c99) drop-shadow(0 22px 40px #000c)}.hd~*{z-index:2}
.dk{left:0;right:0;bottom:0;height:600px;background:linear-gradient(#07080c00,#07080ce6 44%,#07080c 66%)}.cf{inset:0;background:url(conf.png)}
.of{left:0;right:0;top:924px;display:flex;align-items:center;justify-content:center;gap:20px;font:800 38px B;letter-spacing:11px;text-transform:uppercase}.of i{width:190px;height:5px;background:linear-gradient(90deg,#0000,#e3263b)}.of i:last-child{transform:scaleX(-1)}
.nm{left:60px;top:988px;filter:drop-shadow(0 8px 16px #000)}.nm b{font-weight:400;color:#ff3347}
.pl2{left:60px;right:60px;top:1196px;height:86px;display:flex;background:#e3263b;clip-path:polygon(0 0,100% 0,97.500% 100%,2.500% 100%);align-items:center;justify-content:center;font-size:42px;letter-spacing:3px}
.ft{left:60px;right:60px;top:1299px;display:flex;justify-content:space-between;font:600 23px I;color:#c9ccd6}''',f'''<div class=bg></div><div class=hal></div><img class=cr src=crest.png><div class=sh></div><img class="pl{" hd" if p.get("hd") else ""}" src={p['s']} style="{p['F']}"><div class=dk></div><div class=cf{' style="z-index:0"' if p.get('hd') else ''}></div>
<div style="left:54px;top:48px;font-size:38px;line-height:1.08;letter-spacing:1px;text-shadow:0 3px 10px #000">WCG<br><span style="font:800 27px B;letter-spacing:2px">eFOOTBALL CLUB</span></div><div class=of><i></i>Official signing<i></i></div>{f'<div class=two><div>{a}</div><b>{b}</b></div>' if p.get('two') else f'<div class="nm fit" data-w=960 data-h=176 style="font-size:160px">{a} <b>{b}</b></div>'}
<div class=pl2>WELCOME TO WCG eFOOTBALL CLUB</div><div class=ft><span>Join The Revolution</span><span>wcgefootball.com</span></div>'''+FIT

PL=[dict(k='alamin-hossain',s='p1.png',n=('Alamin','Hossain'),F='left:226px;top:204px;width:628px'),
dict(k='showroar-islam-shajib',s='p2.png',n=('Md Showroar Islam','Shajib'),two=1,F='left:222px;top:196px;width:636px'),
dict(k='inzamul-hassan',s='p3.png',n=('Inzamul','Hassan'),F='left:196px;top:196px;width:640px'),
dict(k='asif-ahmed',s='p4.png',n=('Asif','Ahmed'),hd=1,F='left:112px;top:232px;width:850px'),
dict(k='fahim-moon-m',s='p5.png',n=('Fahim','Moon M'),hd=1,F='left:150px;top:196px;width:780px')]

def TEAM():
    F0='';pos=[(3,'left:-150px;top:340px;width:600px;'+F0,1),(4,'left:668px;top:336px;width:520px',1),(1,'left:92px;top:318px;width:450px',2),(2,'left:566px;top:314px;width:470px;'+F0,2),(0,'left:290px;top:352px;width:500px',3)]
    im=''.join(f'<img class=pl src={PL[k]["s"].replace("p3.","p3f.").replace("p4.","p4f.")} style="{c};z-index:{z}">' for k,c,z in pos)
    nm=''.join(f'<div>{n}</div>' for n in('ALAMIN HOSSAIN','MD SHOWROAR ISLAM SHAJIB','INZAMUL HASSAN','ASIF AHMED','FAHIM MOON M'))
    c,_=Fd(PL[0]);return c+"""
.cr{top:60px;left:236px;width:608px}.h{left:0;right:0;top:884px;text-align:center;font-size:136px;line-height:1;letter-spacing:1px;z-index:6;filter:drop-shadow(0 8px 16px #000)}.h b{font-weight:400;color:#ff3347}.dk{z-index:4;height:640px}.cf{z-index:0}
.ns{left:50px;right:50px;top:1066px;z-index:6;display:flex;flex-wrap:wrap;justify-content:center;gap:10px}.ns div{background:#161922;border-left:6px solid #e3263b;font-size:31px;padding:7px 18px 8px;letter-spacing:1px}.pl2,.ft,.of,.tp{z-index:6}.pl2{top:1206px;height:76px}.of{top:846px}""",f"""<div class=bg></div><div class=hal></div><img class=cr src=crest.png>{im}<div class=dk></div><div class=cf></div><div class=tp style="left:54px;top:48px;font-size:38px;line-height:1.08;letter-spacing:1px;text-shadow:0 3px 10px #000">WCG<br><span style="font:800 27px B;letter-spacing:2px">eFOOTBALL CLUB</span></div>
<div class=of><i></i>Official signings<i></i></div><div class=h>FIVE <b>NEW PLAYERS</b></div><div class=ns>{nm}</div><div class=pl2>WELCOME TO WCG eFOOTBALL CLUB</div><div class=ft><span>Join The Revolution</span><span>wcgefootball.com</span></div>"""
if __name__=='__main__':
    with P() as q:
        b=q.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        for p in PL:
            c,h=Fd(p);open('t.html','w').write('<!doctype html><meta charset=utf8><style>'+c+'</style><body>'+h);g.goto('file:///home/claude/sg/t.html');g.wait_for_timeout(700);g.screenshot(path=p['k']+'.png')
        c,h=TEAM();open('t.html','w').write('<!doctype html><meta charset=utf8><style>'+c+'</style><body>'+h);g.goto('file:///home/claude/sg/t.html');g.wait_for_timeout(900);g.screenshot(path='team.png')
    s=Image.new('RGB',(2460,620))
    for i,p in enumerate(PL):s.paste(Image.open(p['k']+'.png').convert('RGB').resize((488,610),3),(i*493,0))
    s.save('s.png');z=Image.new('RGB',(1900,1000));z.paste(Image.open('team.png').convert('RGB').resize((800,1000),3),(0,0))
    for i,n in enumerate(('inzamul-hassan','fahim-moon-m','showroar-islam-shajib','asif-ahmed')):z.paste(Image.open(n+'.png').convert('RGB').crop((560,340,1640,1340)).resize((540,500),3),(810+(i%2)*545,(i//2)*503))
    z.save('z.png')
