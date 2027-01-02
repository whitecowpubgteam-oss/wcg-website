import json,re,random,base64
from playwright.sync_api import sync_playwright as S
from PIL import Image
U='http://localhost:8765/';t=open('index.html').read();H=json.loads(re.search(r'const HDS=(\{.*?\})',t).group(1));H['sohel']=[.512,.60,0.0]
star=lambda s,c,w=0:f'<svg viewBox="0 0 100 96" width="{s}"><path d="M50 3l14.3 29.6 32.4 4.5-23.6 22.7 5.7 32.3L50 76.7 21.2 92.1l5.7-32.3L3.3 37.1l32.4-4.5z" fill="{"none" if w else c}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/></svg>'
G='linear-gradient(180deg,#fff3c4,#f3c767 38%,#c98a22 72%,#ffe7a3)';B='linear-gradient(180deg,#d8fbff,#22d3ee 45%,#0a8fae 75%,#b6f5ff)'
L=[('prothamsarker','Protham Sarker','TOP SCORER','311','goals','Most goals in the club: 311 in 106 matches',[('106','matches'),('69','wins'),('2.9','goals per match')],0),
('abdullahalrafi','Abdullah Al Rafi','BEST WIN RATE','65.2%','win rate','58 wins in 89 matches',[('89','matches'),('58','wins'),('283','goals')],0),
('raiyanzaman','Raiyan Zaman','HARDEST TO BEAT','14','losses','Only 14 losses in 63 matches',[('63','matches'),('40','wins'),('174','goals')],0),
('montasirmasudsajal3','Montasir Masud Sajal','GOAL MACHINE','3.02','goals per match','130 goals in only 43 matches',[('43','matches'),('28','wins'),('130','goals')],0),
('mdwahidurzzaman','Wahidur Zzaman','MOTM KING','42','MOTM awards','Most Man of the Match awards in the club',[('578','matches'),('322','wins'),('56%','win rate')],1),
('mdraju','Md. Raju','CLEAN SHEET KING','141','clean sheets','Most clean sheets in the club, COBEG',[('616','matches'),('316','wins'),('1,287','goals')],1)]
def page(k,n,a,v,l,why,st,bl):
    q=H[k];w={'raiyanzaman':262,'mdwahidurzzaman':262}.get(k,275);y=206;h=w/q[1];C=B if bl else G;cc='#22D3EE' if bl else '#F2BC55';cx=540
    u='data:image/webp;base64,'+base64.b64encode(open('/tmp/sohel.webp','rb').read()).decode() if k=='sohel' else f'{U}cut/{k}.webp'
    im=f'<img src="{u}" style="position:absolute;height:{h:.0f}px;left:{cx-q[0]*h:.0f}px;top:{y-q[2]*h:.0f}px;{"-webkit-mask:linear-gradient(90deg,transparent,#000 14%,#000 94%,transparent),linear-gradient(#000 74%,transparent 97%);-webkit-mask-composite:source-in;mask-composite:intersect" if k=="sohel" else f"filter:drop-shadow(0 0 30px {cc}55)"}">'
    random.seed(7);d=''.join(f'<s style="left:{random.randint(0,1080)}px;top:{random.randint(0,880)}px;width:{(r:=random.choice([2,3,4,6]))}px;height:{r}px;opacity:{random.uniform(.25,.9):.2f}"></s>' for _ in range(80))
    return f'''<meta charset=utf-8><style>@font-face{{font-family:BC;font-weight:800;src:url({U}tools/potw/barlowcondensed-800-normal.ttf.woff2)}}@font-face{{font-family:IN;font-weight:100 900;src:url({U}tools/potw/inter-wght-normal.ttf.woff2)}}*{{box-sizing:border-box;margin:0}}i,s{{font-style:normal;text-decoration:none}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:IN;color:#fff;text-align:center;background:radial-gradient(640px 620px at 50% 40%,{"#0d5570,#082534 48%" if bl else "#8a1426,#3a0c18 48%"},transparent 78%),#070B12}}
.fr{{position:absolute;inset:16px;border:4px solid {cc};border-radius:34px;box-shadow:inset 0 0 60px {cc}33}}s{{position:absolute;border-radius:50%;background:{"#b6f5ff" if bl else "#ffdf92"}}}.hd{{position:absolute;left:0;right:0;top:40px;display:flex;justify-content:center;align-items:center;gap:12px;font-weight:700;font-size:23px}}.hd img{{height:58px}}
h1{{position:absolute;left:0;right:0;top:106px;font:800 78px/1 BC;background:{C};-webkit-background-clip:text;color:transparent}}.sh{{position:absolute;left:20px;right:20px;top:900px;bottom:20px;border-radius:0 0 30px 30px;background:linear-gradient(transparent,#070B12d9 36%,#070B12 66%)}}.b{{position:absolute;left:54px;right:54px;bottom:92px;display:flex;align-items:flex-end;justify-content:space-between;gap:20px;text-align:left}}.b i{{display:inline-block;background:{C};color:#17110a;font:800 42px/1 BC;padding:11px 24px 8px;border-radius:12px}}.b h2{{font:800 {"80" if len(n)>17 else "96"}px/.98 BC;margin-top:14px;text-shadow:0 4px 18px #000}}.v{{text-align:right;flex:none}}.v b{{display:block;font:800 {"150" if len(v)<5 else "124"}px/.86 BC;color:#00D4FF;text-shadow:0 0 34px #00D4FF66,0 4px 14px #000}}.v span{{font-size:27px;font-weight:700;white-space:nowrap}}.ft{{position:absolute;left:54px;right:54px;bottom:44px;display:flex;justify-content:space-between;font-size:22px;color:#c8d3e1}}.ft b{{color:#fff}}</style>
{d}<div style="position:absolute;left:110px;top:210px;filter:drop-shadow(0 0 34px {cc})">{star(860,cc,1.3)}</div><div style="position:absolute;left:150px;top:250px;opacity:.15">{star(780,cc)}</div><div class=hd><img src="{U}wlogo.png">WHITECOW GAMING · WCG eFootball Club</div><div style="position:absolute;left:20px;top:20px;width:1040px;height:1310px;border-radius:30px;overflow:hidden"><div style="position:absolute;left:-20px;top:-20px;width:1080px;height:1350px">{im}</div></div><h1 style="z-index:0">STAR OF THE SEASON</h1><div class=sh></div>
<div class=b><div><i>{a}</i><h2>{n}</h2></div><div class=v><b>{v}</b><span>{l}</span></div></div><div class=ft><b>{why}</b><span>{"All-time record" if bl else "Nov – Dec 2026"}</span></div><div class=fr></div>'''
with S() as s:
    b=s.chromium.launch(args=["--host-resolver-rules=MAP * 127.0.0.1:9, EXCLUDE localhost"]);I=[]
    for r in L:
        g=b.new_page(viewport={'width':1080,'height':1350});g.goto(U+'robots.txt');g.set_content(page(*r));g.wait_for_timeout(900);p=f'/tmp/star_card_{r[0]}.png';g.screenshot(path=p);g.close();I.append(Image.open(p))
    b.close()
o=Image.new('RGB',(1080*3//2+40,1350+30),'#20262f')
for i,m in enumerate(I):o.paste(m.resize((540,675)),(10+(i%3)*550,10+(i//3)*685))
o.save('/tmp/star_cards_all.png')
