import json,sys,base64
K=int(sys.argv[1]);sys.argv=['x','none'];src=open('tools/group/group.py',encoding='utf-8').read();src=src[:src.index("GD='linear")];exec(src)
b=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
W=[r for r in json.load(open('/tmp/lg/club.json')) if K<=r[1]<K+50]
ff=lambda n,p:f"@font-face{{font-family:{n};src:url({b('/tmp/fx/ft/gf/ofl/'+p,'font/ttf')})}}"
def fg(n,x,w,y,z,m='#000 80%,transparent 99%'):
    k=C[n];q=H[k];h=w/q[1]
    return f'<img src="{U}cut/{k}.webp" style="position:absolute;z-index:{z};height:{h:.0f}px;left:{x-q[0]*h:.0f}px;top:{y-q[2]*h:.0f}px;-webkit-mask:linear-gradient({m}),linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent);-webkit-mask-composite:source-in;mask-composite:intersect;filter:drop-shadow(0 10px 22px #000d)">'
n=[r[0] for r in W];print(n)
# head centre x, head width, top of the head
P=json.loads(open('/tmp/fx/pos.json').read())[str(K)]
pl=''.join(fg(n[i],*P[i]) for i in range(len(n)))
top=W[:3];rest=W[3:]
c=lambda r,cl='':f'<div class="c {cl}"><small>{nm(r[0])}</small><b>{r[1]}</b></div>'
TG={250:[(560,800),(300,654),(796,652),(628,364),(926,338),(214,972),(884,972)]}.get(K)
tags=''.join(f'<div class=tg style="left:{x}px;top:{y}px"><span>{nm(r[0])}</span><b>{r[1]}</b></div>' for r,(x,y) in zip(W,TG)) if TG else ''
grid=f'<div class=sum><b>{len(W)} players</b><span>{K} TO {K+49} WINS FOR WCG</span></div>' if TG else f'<div class=g><div class="r a">{"".join(c(r) for r in top)}</div><div class=r>{"".join(c(r) for r in rest)}</div></div>'
html=f'''<meta charset=utf-8><style>{ff('EB','protestrevolution/ProtestRevolution-Regular.ttf')}{ff('MI','michroma/Michroma-Regular.ttf')}@font-face{{font-family:IN;font-weight:100 900;src:url({U}tools/potw/inter-wght-normal.ttf.woff2)}}*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:url({b('/tmp/fx/gb.jpg','image/jpeg')}) 0 0/100% 100%;color:#fff;font-family:IN}}
.f{{position:absolute;inset:0;z-index:20;width:1080px;height:1350px}}.lo{{position:absolute;left:38px;top:30px;display:flex;align-items:center;gap:14px;z-index:30;font:400 17px/1.5 MI}}.lo img{{height:74px}}
.t{{position:absolute;left:30px;top:128px;z-index:3;transform:rotate(-7deg);font-family:EB;line-height:.8}}.t b{{display:block;font-weight:400;font-size:276px;color:#0c0c0e;letter-spacing:-4px}}.t i{{display:block;font-style:normal;font-size:104px;color:#fff;margin:-30px 0 0 60px;position:relative;z-index:2}}
.h{{position:absolute;right:44px;top:44px;z-index:30;text-align:right;font:400 21px/1.5 MI}}.h em{{font-style:normal;color:#ff3340}}.h small{{display:block;font-size:12.5px;letter-spacing:4px}}
.g{{position:absolute;z-index:30;left:44px;right:44px;bottom:74px}}.r{{display:flex;justify-content:space-between}}.r+.r{{margin-top:6px}}.c{{text-align:center;flex:1}}.c small{{display:block;font:600 21px/1.2 IN;text-shadow:0 2px 6px #0007}}.c b{{font:400 76px/.9 EB;text-shadow:0 3px 10px #0006}}.r.a .c b{{font-size:{100 if len(W)>3 else 190}px}}.r.a .c small{{font-size:{25 if len(W)>3 else 40}px}}
.tg{{position:absolute;z-index:26;transform:translate(-50%,0) rotate(-4deg);background:#0b0b0df2;padding:5px 15px 3px;display:flex;align-items:center;gap:12px;white-space:nowrap;box-shadow:0 6px 18px #0009;border-left:5px solid #e01b28}}.tg span{{font:700 23px/1 IN}}.tg b{{font:400 50px/.95 EB;color:#ff3340}}.sum{{position:absolute;z-index:30;left:0;right:0;bottom:96px;text-align:center}}.sum b{{display:block;font:400 150px/.9 EB;text-shadow:0 4px 14px #0007}}.sum span{{font:400 23px/1.9 MI;letter-spacing:2px}}.ft{{position:absolute;z-index:30;left:44px;right:44px;bottom:28px;display:flex;justify-content:space-between;align-items:end;font:500 15px/1.35 IN}}.ft b{{font:400 15px MI}}</style>
<div class=lo><img src="{U}wsplash.webp"><span>WHITECOW GAMING<br>WCG eFOOTBALL CLUB</span></div><div class=h>WINS <em>CLUB</em><small>2 JANUARY 2027</small></div>
<div class=t><b>{K}</b><i>Wins Club</i></div>{pl}<img class=f src="{b('/tmp/fx/gf.webp','image/webp')}">
{tags}{grid}
<div class=ft><span>Official wins in COBEG, eFCOB, EFOB, GKEC, ECOB and eKickHub together. A draw is not a win.</span><b>wcgefootball.com</b></div>'''
shot(html,f'/tmp/fx/glitch{K}.jpg',1.5)
