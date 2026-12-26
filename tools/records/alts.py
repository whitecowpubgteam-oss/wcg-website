src=open('/home/claude/wcg-website/tools/records/make.py').read()
import sys;sys.argv=['x','26 Dec 2026','/tmp/x.jpg'];__file__='/home/claude/wcg-website/tools/records/make.py'
exec(src.split("\nh=''\n")[0])
C=[];SZ={}
for (t,rec,num,un,sub,pr,xx) in rows:
    u,cx,ch=pic(t['n']);im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1])));C.append(dict(u=u,cx=cx,ch=ch,h=300*im.height/im.width,rec=rec,num=num,un=un,sub=sub.replace(' · 100+ matches only',''),pr=pr,xx=xx,nm=nm(t)))
def man(c,x,w,bot,face,maxh=None,cls=''):
    """cut-out inside a box (x, width w, its bottom), face = head height in px; bottom edge always hidden"""
    z=face/c['ch'];H=c['h']*z
    return x+w/2-(c['cx']*.6+150*.4)*z,z*300,H
def fig(c,x,y,w,h,face,top=0,extra=''):
    l,iw,H=man(c,0,w,0,face)
    if top+H<h:k=(h-top)/H;face*=k;l,iw,H=man(c,0,w,0,face)
    return f'<div class=a style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;{extra}"><img class=a src="{c["u"]}" style="left:{l:.0f}px;top:{top}px;width:{iw:.0f}px"></div>'
FT=lambda c1,c2,y=1258:f'<div class=a style="left:44px;right:44px;top:{y}px;font:600 16px/1.45 I;color:{c2}"><b style="color:{c1}">COBEG:</b> big numbers are official (All-Time box). Extra lines show Career box, with unofficial matches.<br><b style="color:{c1}">Others:</b> ECOB, EFOB, eKickHub all time. eFCOB season 2025/26. GKEC 2026. PESBD and TTSBD not counted.<br><b style="color:{c1}">How we calculated it:</b> wcgefootball.com → News → tap this poster</div>'
LG=lambda x,y,h:f'<img class=a src="{m.LOGO}" style="left:{x}px;top:{y}px;height:{h}px">'
O={}
# B white: one big star + four
c=C[0];b=LG(44,34,120)+f'''<div class=t style="position:absolute;left:196px;top:22px;font-size:104px;line-height:1.16;color:#15161a">Record <span style="color:#d3131b">holders</span></div><div class=a style="left:200px;top:140px;font:700 21px I;color:#555a63">The best of WCG. Every record shows its dates.</div>
<div class=a style="left:44px;top:214px;width:992px;height:470px;background:linear-gradient(115deg,#d3131b 0 56%,#a30d14 56%);border-radius:24px;overflow:hidden"><div class=t style="position:absolute;right:26px;top:-44px;font-size:430px;line-height:1.16;color:#ffffff14">{c['num']}</div></div>'''+fig(c,44,190,470,494,190,6,'border-radius:0 0 0 24px;')
b+=f'''<div class=a style="left:520px;top:246px;width:490px;color:#fff"><div style="font:800 25px I">{c['rec']}</div><div class=t style="font-size:200px;line-height:1.1">{c['num']}</div><div class=t style="font-size:58px;line-height:1.2;margin-top:-4px">{c['nm']}</div><div style="font:700 21px/1.4 I">{c['sub']}</div><div style="font:600 18px/1.4 I;color:#ffe1e1">{c['pr']}<br>{c['xx']}</div></div>'''
for i,c in enumerate(C[1:]):
    x=44+(i%2)*504;y=708+(i//2)*270
    b+=f'<div class=a style="left:{x}px;top:{y+24}px;width:488px;height:234px;background:#fff;border-radius:20px;box-shadow:0 6px 24px #0002;border-left:8px solid #d3131b"></div>'+fig(c,x+8,y,190,258,96,4,'border-radius:0 0 0 12px;')+f'''<div class=a style="left:{x+204}px;top:{y+36}px;width:276px;color:#15161a"><div style="font:800 16.5px/1.2 I;color:#d3131b">{c['rec']}</div><div class=t style="font-size:76px;line-height:1.14">{c['num']} <span style="font:800 19px I;text-transform:none">{c['un']}</span></div><div class=t style="font-size:33px;line-height:1.2">{c['nm']}</div><div style="font:700 15px/1.35 I;color:#333">{c['sub']}</div><div style="font:600 13.5px/1.35 I;color:#666b74">{c['pr'].replace('COBEG, GKEC, EFOB, eKickHub','4 communities')}</div><div style="font:700 13px/1.35 I;color:#a30d14">{c['xx'].replace('With COBEG unofficial matches','With unofficial')}</div></div>'''
O['B']=('#f1f1ef',b+FT('#15161a','#4b5058'))
# C gold line-up: five tall columns
b=f'<div class=a style="inset:0;background:radial-gradient(800px 700px at 50% 45%,#4a3a12,#0b0a08 75%)"></div>'+LG(476,22,128)+f'<div class=t style="position:absolute;left:0;right:0;top:146px;text-align:center;font-size:112px;line-height:1.16;background:linear-gradient(#fff0b8,#d19a2a);-webkit-background-clip:text;color:transparent">Record holders</div><div class=a style="left:0;right:0;top:280px;text-align:center;font:700 21px I;color:#e9dfc4">The best of WCG. Every record shows its dates.</div>'
for k,c in zip((2,1,0,3,4),(C[2],C[1],C[0],C[3],C[4])):
    i=[2,1,0,3,4].index(k);x=36+i*203;hi={0:0,1:1,2:2,3:1,4:2}[k]*46;y=330+hi;hh=1238-y
    b+=f'<div class=a style="left:{x}px;top:{y}px;width:196px;height:{hh}px;border-radius:16px;background:linear-gradient(#6b5218,#1b150a 60%);border:2px solid #d8aa45"></div><div class=a style="left:{x}px;top:{y+16}px;width:196px;text-align:center;font:800 16px/1.2 I;color:#ffe39a;height:40px">{c["rec"].replace("Man of the Match","MOTM").replace("in WCG Best XI","in Best XI")}</div><div class=t style="position:absolute;left:{x}px;top:{y+46}px;width:196px;text-align:center;font-size:92px;line-height:1.14;color:#fff">{c["num"]}</div><div class=a style="left:{x}px;top:{y+150}px;width:196px;text-align:center;font:800 18px I;color:#ffe39a">{c["un"]}</div>'
    b+=fig(c,x+2,y+180,192,1052-(y+180),104,4)
    b+=f'<div class=a style="left:{x}px;top:1052px;width:196px;height:188px;background:linear-gradient(#e2b451,#a87418);border-radius:0 0 16px 16px;text-align:center;color:#1a1305"><div class=t style="font-size:26.5px;line-height:1.2;margin-top:10px;white-space:nowrap">{c["nm"]}</div><div style="font:800 14px/1.35 I;margin:4px 6px 0">{c["sub"].replace(" in "," in<br>") if "wins in" in c["sub"] else c["sub"]}</div><div style="font:700 12.5px/1.35 I;margin:5px 6px 0">{c["pr"].replace(" · ","<br>").replace("COBEG, GKEC, EFOB, eKickHub","4 communities")}</div><div style="font:800 12px/1.3 I;margin:4px 4px 0;color:#7a0b10">{("Unofficial too: "+c["xx"].split(": ")[1]) if c["xx"] else ""}</div></div>'
O['C']=('#0b0a08',b+FT('#ffe39a','#e9dfc4'))
# D navy blue: big number strips, player breaks out on alternating sides
b=f'<div class=a style="inset:0;background:linear-gradient(160deg,#0b2a5b,#050d1f 70%)"></div>'+LG(44,24,124)+f'<div class=t style="position:absolute;left:192px;top:12px;font-size:108px;line-height:1.16;color:#fff">Record <span style="color:#5cc8ff">holders</span></div><div class=a style="left:196px;top:136px;font:700 21px I;color:#c7d8f0">The best of WCG. Every record shows its dates.</div>'
for i,c in enumerate(C):
    y=186+i*211;L=i%2==0;cl=['#e01b22','#1476d4','#e01b22','#1476d4','#e01b22'][i];px=56 if L else 764;al='left' if L else 'right'
    b+=f'<div class=a style="left:44px;top:{y+32}px;width:992px;height:168px;background:linear-gradient({"90deg" if L else "270deg"},{cl},#0e2246 78%);clip-path:polygon({"0 0,100% 0,97% 100%,3% 100%" if L else "0 0,100% 0,97% 100%,3% 100%"})"></div>'+fig(c,px,y-2,260,202,100,4)
    b+=f'<div class=a style="{"left:334px" if L else "right:334px"};top:{y+44}px;width:440px;text-align:{al};color:#fff"><div style="font:800 18px/1 I;color:#ffe08a">{c["rec"]}</div><div class=t style="font-size:46px;line-height:1.18;margin-top:2px">{c["nm"]}</div><div style="font:700 17px/1.3 I">{c["sub"]}</div><div style="font:600 14.500px/1.3 I;color:#dbe6f7">{c["pr"]}</div><div style="font:700 14.500px/1.3 I;color:#ffe08a">{c["xx"]}</div></div><div class=a style="{"right:70px" if L else "left:70px"};top:{y+40}px;width:236px;text-align:center;color:#fff"><div class=t style="font-size:102px;line-height:1.1">{c["num"]}</div><div style="font:800 19px/1 I;color:#9fd8ff">{c["un"]}</div></div>'
O['D']=('#050d1f',b+FT('#fff','#c7d8f0',1262))
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    for k,(bg,b) in O.items():
        g.set_content(m.FONT+f'<style>body{{background:{bg}}}</style>'+b,wait_until='load');g.wait_for_timeout(300);g.screenshot(path=f'/home/claude/records/Record Holders design {k}.jpg',type='jpeg',quality=90)
    br.close()
