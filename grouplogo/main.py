# Main group logo (27 Dec 2026): same badge as Elite and Academy, 3 colour options
src=open('mk.py').read().split("TH={")[0];exec(src)
from PIL import Image,ImageDraw
red=[(0,'#ff8a8a'),(.3,'#e0121b'),(.55,'#ff5a60'),(.8,'#8d060c'),(1,'#f0323a')]
sil=[(0,'#fff'),(.35,'#c3c8d0'),(.55,'#fff'),(.8,'#9aa1ac'),(1,'#f2f4f7')]
dark=[(0,'#3a3d45'),(.6,'#15161a'),(1,'#050506')]
rb=[(0,'#f0232c'),(.5,'#c20f17'),(1,'#8f0a10')]
A=dict(m=sil,bg=dark,bar=rb,str='#ffffff08',out='#08080a',ring='#0c0d10',txt='#fff',name='#fff',sz=190,ls=12)
B=dict(m=red,bg=[(0,'#fff'),(.7,'#eceef1'),(1,'#cfd3d9')],bar=rb,str='#0000000a',out='#e9ebee',ring='#fff',txt='#c20f17',name='#fff',sz=190,ls=12)
C=dict(A,sz=106,ls=3)
TH={'A':('OFFICIAL',A),'B':('OFFICIAL',B),'C':('JOIN THE REVOLUTION',C)}
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':1200,'height':1200})
    for k,(n,T) in TH.items():
        g.set_content(f"<style>@font-face{{font-family:BC;font-weight:800;src:url(data:font/woff2;base64,{b(F)})}}body{{margin:0}}</style>"+art(n,T));g.evaluate("document.fonts.load('800 50px BC')");g.wait_for_timeout(400)
        g.screenshot(path=f'/home/claude/out/WCG Main logo {k}.png')
    br.close()
from PIL import ImageFont
W=Image.new('RGB',(1500,860),'#17181b');d=ImageDraw.Draw(W);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44)
for i,k in enumerate(TH):
    a=Image.open(f'/home/claude/out/WCG Main logo {k}.png').convert('RGB');W.paste(a.resize((480,480),Image.LANCZOS),(i*500+10,80));d.text((i*500+235,16),k,font=f,fill='#fff')
    for s,x in((180,70),(90,300)):
        m=Image.new('L',(s*4,s*4));ImageDraw.Draw(m).ellipse((0,0,s*4-1,s*4-1),fill=255);W.paste(a.resize((s,s),Image.LANCZOS),(i*500+x,610),m.resize((s,s)))
W.save('/home/claude/out/WCG Main logo options.png')
