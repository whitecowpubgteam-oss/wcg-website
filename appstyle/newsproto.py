"""Mock-ups only: three looks for App > News plus one look for each tab. Output /tmp/news_abc.png and /tmp/news_tabs.png"""
import sys,json;sys.path.insert(0,__file__.rsplit('/',1)[0])
from ap import *
HD=json.load(open('/tmp/heads.json'))
def cut(n,head,x,top,z=1,dim=1):
    q=HD[n];H=head/q[1];return f'<img class="nk" src="cut/{n}.webp" style="height:{H:.0f}px;left:calc({x}% - {q[0]*H:.0f}px);top:{top-q[2]*H:.0f}px;z-index:{z};filter:brightness({dim})">'
def trio(a,h=54,t=60):
    o=''
    if len(a)>1:o+=cut(a[1],h*.8,20,t+34,1,.85)
    if len(a)>2:o+=cut(a[2],h*.8,80,t+34,1,.85)
    return o+cut(a[0],h,50,t,2)
T=dict(rec='#c98a1e,#2a1c05',rank='#d61c2a,#25060a',star='#7a5bd0,#150f2b',xi='#1c9a5b,#04170e',cob='#d61c2a,#25060a',week='#1c9a5b,#04170e',eco='#8d9bb0,#141a24',efo='#d8611c,#260f04',eki='#1794b8,#04161d',win='#c98a1e,#2a1c05')
S=[('rec','Records','Four players hold the WCG records','31 Dec',['mdraju','prothamsarker','mdwahidurzzaman'],'462','wins, the most in WCG'),
('rank','Club rank','Protham is number 1 of 60','31 Dec',['prothamsarker','antu','alvee'],'220.88','points'),
('star','Stars of the month','Four stars of November and December','31 Dec',['mdwahidurzzaman','abdullahalrafi','mdraju'],'4','stars'),
('xi','Best XI','The WCG Best XI of December','31 Dec',['mdraju','smtajahmed2','rakinahmedzyan'],'11','players'),
('cob','COBEG','Md. Raju leads WCG on COBEG','29 Dec',['mdraju','rakinahmedzyan','nazmulnayem'],'#190','all-time rank'),
('week','Players of the week','NH Rony wins the week','28 Dec',['nhrony2','nazmulnayem','redoanalazizrafy'],'34','points'),
('eco','ECOB','S M Taj Ahmed leads WCG on ECOB','27 Dec',['smtajahmed2','antu','prothamsarker'],'23','wins'),
('efo','EFOB','Mahbubur Rahman leads WCG on EFOB','26 Dec',['mahbuburrahman','mdraju','nhrony2'],'#54','player rank'),
('eki','eKickHub','Abdullah AL Rafi is number 1','25 Dec',['abdullahalrafi','mdraju','shojibhossain2'],'#1','all-time rank'),
('cob','Big wins','Redoan wins 9–1','25 Dec',['redoanalazizrafy','nhrony2','antu'],'9–1','biggest win')]
bg=lambda k:'background:radial-gradient(90%% 75%% at 50%% 30%%,%s 0,%s 100%%)'%tuple(T[k].split(','))
new='<em>NEW</em>'
def big(s,h=400,n=1,dots=1):
    k,l,t,d,c,x,y=s;return f'<div class="nb1" style="height:{h}px;{bg(k)}"><i class="wm">{x}</i>{trio(c,66,h*.2)}<div class="sh"></div><div class="tx"><p><u>{l}</u><span>{d}</span>{new if n else ""}</p><h2>{t}</h2>'+('<div class="ds">'+'<i class="o"></i>'+'<i></i>'*4+'</div>' if dots else '')+'</div></div>'
def tile(s,h=196,one=1,w=''):
    k,l,t,d,c,x,y=s;return f'<div class="nt1 {w}" style="height:{h}px;{bg(k)}"><i class="wm s">{x}</i>{cut(c[0],46 if h>120 else 38,66 if h>120 and w!="wd" else 80,26 if h>120 else 14,2)}<div class="sh"></div><div class="tx"><p><u>{l}</u></p><h3>{t}</h3><small>{d}</small></div></div>'
def row(s): k,l,t,d,c,x,y=s;return f'<div class="nr1"><div class="ph" style="{bg(k)}">{cut(c[0],36,50,14,2)}</div><div><u>{l}</u><h3>{t}</h3><small>{d}</small></div><b>{x}</b></div>'
H=lambda a,b='':f'<div class="nh"><b>{a}</b><span>{b}</span></div>'
A=big(S[0],345)+H('This week','swipe ›')+'<div class="g2">'+tile(S[4])+tile(S[5])+'</div>'+H('Earlier')+row(S[6])+row(S[7])+row(S[8])
B='<div class="ncr">'+''.join(f'<div><span class="{"rg" if i<4 else "rg gx"}"><i style="{bg(s[0])}">{cut(s[4][0],30,50,13)}</i></span>{n}</div>' for i,(s,n) in enumerate(zip([S[0],S[1],S[2],S[3],S[5],S[9]],['Records','Rank','Stars','Best XI','Week','Big wins'])))+'</div>'+big(S[1],505,1,0).replace('class="nb1"','class="nb1 dk"')+H('More stories')+'<div class="g2">'+tile(S[6],170)+tile(S[8],170)+'</div>'
C=H('Today','31 December')+big(S[0],270,1,0)+'<div class="g2" style="grid-template-columns:1.25fr 1fr">'+tile(S[1],230)+'<div class="g1">'+tile(('xi','Best XI','December','31 Dec')+S[3][4:],109)+tile(('star','Stars','4 stars of the month','31 Dec')+S[2][4:],109)+'</div></div>'+H('This week')+tile(S[5],150,1,'wd')+'<div class="g2">'+tile(S[4],180)+tile(S[6],180)+'</div>'
def ms(n,c,who,t,d,cc): return f'<div class="tm"><span class="sd" style="--c:{c}">{n}</span><div class="nt1 wd" style="height:128px;background:radial-gradient(90% 90% at 80% 30%,{cc},#0d1017)">{cut(who,42,82,20,2)}<div class="tx v"><small>{d}</small><h3>{t}</h3></div></div></div>'
M='<div class="tl0">'+ms('200','#ff4b57','nazmulnayem','Nazmul Nayem reaches 200 wins','23 December','#d61c2a')+ms('200','#ff4b57','alvee','Al Vèè reaches 200 wins','15 December','#d61c2a')+ms('200','#ff4b57','mdyousufhowlader','Md Yousuf reaches 200 wins','15 December','#d61c2a')+ms('300','#ffcf5a','mdraju','Md. Raju passes 300 wins','21 November','#c98a1e')+'</div>'+H('Who is next?')+'<div class="nx">'+''.join(f'<div><i style="{bg("rank")}">{cut(a,34,50,12)}</i><b>{n}</b><small>{w} to go</small><span><i style="width:{p}%"></i></span></div>' for a,n,w,p in(('shojibhossain2','Shojib','2 wins',99),('mdwahidurzzaman','Wahidur','4 wins',98),('smtajahmed2','Taj','6 wins',97)))+'</div><div class="bn">Win clubs: 50 · 100 · 150 · 200 · 300 ›</div>'
P='<div class="nch"><i class="o">All 16</i><i>Weekly</i><i>Monthly</i><i>Communities</i></div><div class="ms2"><div>'+''.join(f'<img src="{f}">' for f in('feed/records-2026-12c.webp','community/ecob-2026-12-27.jpg','feed/wins-50-2026-12-27.webp'))+'</div><div>'+''.join(f'<img src="{f}">' for f in('community/cobeg-2026-12-29.jpg','bestxi/2026-12d.jpg','community/ekickhub-2026-12-25.jpg'))+'</div></div>'
def ev(d,m,k,t,s,c): return f'<div class="ev" style="--c:{c}"><span><b>{d}</b>{m}</span><div><u>{k}</u><h3>{t}</h3><small>{s}</small></div></div>'
K='<div class="nt1 wd" style="height:190px;'+bg('rec')+'"><i class="wm s">70K</i>'+cut('mdraju',50,80,30,2)+cut('antu',44,55,52,1,.8)+'<div class="sh l"></div><div class="tx v"><p><u>Event</u><em>ENDS TODAY</em></p><h2 style="font-size:28px">WCG Anniversary</h2><small>70,000+ coins to share</small></div></div>'+H('Club notices')+ev('27','DEC','New in the app','Your WCG player card, in 4 styles','Open my card ›','#e5a93b')+ev('23','DEC','New on the site','Match reminders and fans\' MOTM vote','Vote now ›','#18c0e0')+H('Latest results','See all ›')+'<div class="g2"><div class="rs"><u>COBEG</u><em class="w">WIN</em><p>WCG<b>7</b></p><p>Thrill Seekers<b>3</b></p></div><div class="rs"><u>eFCOB</u><em class="w">WIN</em><p>WCG<b>26</b></p><p>Universal eF…<b>5</b></p></div></div>'+H('Club numbers')+'<div class="g3"><div><b>#7</b>ECOB</div><div><b>#8</b>EFOB</div><div><b>#6</b>eKickHub</div></div>'
CSS='''.nb1,.nt1{position:relative;overflow:hidden;border-radius:20px;isolation:isolate;color:#fff}.nb1.dk{box-shadow:14px 10px 0 -6px #3a0d14,26px 20px 0 -14px #23080d}
#wapp .nk{position:absolute;max-width:none;width:auto;background:none!important;animation:none!important;-webkit-mask:linear-gradient(#000 78%,#0000);mask:linear-gradient(#000 78%,#0000)}
.wm{position:absolute;left:0;right:0;top:4%;text-align:center;font:800 116px/1 var(--wbc);font-style:normal;color:#fff0;-webkit-text-stroke:1.5px #ffffff70;z-index:0}.wm.s{font-size:58px;text-align:left;left:12px;top:10px;right:auto}
.sh{position:absolute;inset:auto 0 0;height:62%;background:linear-gradient(#07080c00,#07080ce8 72%);z-index:3}.sh.l{inset:0 auto 0 0;width:70%;height:auto;background:linear-gradient(90deg,#07080cd0,#07080c00)}
.nb1 .tx,.nt1 .tx{position:absolute;inset:auto 0 0;padding:0 16px 14px;z-index:4}.nt1 .tx{padding:0 12px 11px}.nt1 .tx.v{inset:0 38% 0 0;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}
.tx p{display:flex;gap:8px;align-items:center;margin:0 0 5px;font:600 12px Inter}.nz u{text-decoration:none;font:700 11px Inter;letter-spacing:.3px;color:#ffd27a}#wapp .nz em{font-style:normal;font:800 10.5px Inter;background:#ffd27a;color:#1b1206!important;border-radius:9px;padding:3px 7px}
.nz h2{font:800 33px/1.02 var(--wbc);margin:0}.nz h3{font:800 19px/1.08 var(--wbc);margin:2px 0 3px}.nz small{font:500 12px Inter;color:#ffffffb5}
.ds{display:flex;gap:5px;margin-top:10px}.ds i{width:18px;height:4px;border-radius:9px;background:#ffffff40}.ds .o{width:34px;background:#fff}
.nh{display:flex;justify-content:space-between;align-items:baseline;margin:4px 2px -4px}.nh b{font:800 21px/1.1 var(--wbc)}.nh span{font:600 13px Inter;color:#ff6b74}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.g1{display:grid;gap:12px}.g1 h3{font-size:16px;max-width:92px}.g1 .wm{display:none}
.nr1{display:flex;gap:12px;align-items:center;background:var(--wcd);border:1px solid var(--wln);border-radius:16px;padding:8px 14px 8px 8px}.nr1 .ph{position:relative;overflow:hidden;width:76px;height:72px;border-radius:11px;flex:none}.nr1>b{margin-left:auto;font:800 25px var(--wbc);color:#ffd27a}
.ncr{display:flex;gap:13px;overflow:hidden;margin-right:-16px;font:600 11.5px Inter;text-align:center}.ncr>div{flex:none}.ncr .rg{display:block;width:62px;margin:0 auto;box-sizing:content-box;padding:3px;border-radius:50%;background:linear-gradient(45deg,#ffd27a,#d61c2a);margin-bottom:6px}.ncr .gx{background:#ffffff30}.ncr .rg i{display:block;box-sizing:border-box;position:relative;overflow:hidden;width:62px;height:62px;border-radius:50%;border:2.5px solid #08090d}
.tl0{display:grid;gap:14px;position:relative}.tl0:before{content:"";position:absolute;left:27px;top:20px;bottom:20px;width:2px;background:linear-gradient(#ff4b57,#ffcf5a)}.tm{display:grid;grid-template-columns:56px 1fr;gap:10px;align-items:center}.sd{position:relative;display:grid;place-items:center;height:62px;background:var(--c);clip-path:polygon(50% 0,100% 14%,96% 64%,50% 100%,4% 64%,0 14%);font:800 22px var(--wbc);color:#14090a}
.nx{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.nx>div{background:var(--wcd);border:1px solid var(--wln);border-radius:16px;padding:9px;text-align:center}.nx>div>i{display:block;position:relative;overflow:hidden;height:78px;border-radius:10px;margin-bottom:7px}.nx b{font:800 18px var(--wbc);display:block}.nx span{display:block;height:5px;border-radius:9px;background:#ffffff22;margin-top:7px}.nx span i{display:block;height:5px;border-radius:9px;background:linear-gradient(90deg,#d61c2a,#ffb340)}
.bn{background:#ffffff14;border-radius:14px;padding:14px;text-align:center;font:600 14px Inter}
.nch{display:flex;gap:7px}#wapp .nch{display:flex;gap:7px;margin:0;padding:0;min-height:0}#wapp .nch i{display:block;height:auto;min-height:0;width:auto;font:600 12.5px Inter!important;font-style:normal!important;color:#fff;padding:9px 11px;border-radius:99px;border:1px solid var(--wln);white-space:nowrap}.nch .o{background:#d61c2a33;border-color:#d61c2a}
.ms2{display:grid;grid-template-columns:1fr 1fr;gap:10px}.ms2>div{display:grid;gap:10px;align-content:start}#wapp .ms2 img{width:100%;border-radius:14px;display:block;animation:none!important;background:none!important}
.ev{display:flex;gap:14px;align-items:center;background:linear-gradient(100deg,color-mix(in srgb,var(--c) 20%,transparent),transparent 60%),var(--wcd);border:1px solid var(--wln);border-radius:16px;padding:12px 14px}.ev>span{flex:none;width:50px;text-align:center;font:700 11px Inter;color:var(--c)}.ev>span b{display:block;font:800 31px/1 var(--wbc);color:#fff}.nz .ev small{color:var(--c);font-weight:600}
.rs{position:relative;background:var(--wcd);border:1px solid var(--wln);border-radius:16px;padding:12px 14px}.rs p{display:flex;justify-content:space-between;margin:7px 0 0;font:600 14px Inter}.rs p b{font:800 21px/1 var(--wbc)}#wapp .nz .w{position:absolute;right:12px;top:11px;background:none;color:#4ade80!important;font-size:12px;padding:0}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;text-align:center;font:600 12px Inter}.g3 div{background:var(--wcd);border:1px solid var(--wln);border-radius:16px;padding:12px}.g3 b{display:block;font:800 28px/1.1 var(--wbc);color:#ffd27a}'''
def go(p,name,L):
    F=[]
    for lab,tab,h in L:
        b,g=op(p,390,980,me='Romel Is Romeo');tap(g,'tab:news');g.wait_for_timeout(400);tap(g,'nw:'+tab);g.wait_for_timeout(400);g.add_style_tag(content=CSS)
        g.evaluate("h=>{const w=document.querySelector('#wapp .sc .wr')||document.querySelector('#wapp .wr');const s=w.querySelector('.seg');[...w.children].forEach(c=>c!==s&&c.remove());w.classList.add('nz');s.insertAdjacentHTML('afterend',h)}",h);g.wait_for_timeout(2200)
        f=f'/tmp/np{len(F)}.png';g.screenshot(path=f);F.append((f,lab));b.close()
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1290,height=1080),device_scale_factor=1.6)
    import base64
    g.set_content('<body style="margin:0;background:#15181f;display:flex;gap:24px;padding:22px 24px;font:700 25px Inter,Arial,sans-serif;color:#fff">'+''.join(f'<div style="width:398px"><div style="margin-bottom:12px;text-align:center">{l}</div><img style="width:398px;border-radius:24px;display:block" src="data:image/png;base64,{base64.b64encode(open(f,"rb").read()).decode()}"></div>' for f,l in F));g.wait_for_timeout(500);g.screenshot(path=name);b.close()
with sync_playwright() as p:
    go(p,'/tmp/news_abc.png',[('A · Front page','All',A),('B · Stories','All',B),('C · Magazine','All',C)])
    go(p,'/tmp/news_tabs.png',[('Milestones','Milestones',M),('Posters','Posters',P),('Club','Club',K)])
