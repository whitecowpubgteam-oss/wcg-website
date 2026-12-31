import sys;sys.path.insert(0,'/home/claude/wcg-website/tools/appstyle')
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
import ap
D='/home/claude/wcg-website/tools/matchpage/'
P=[]
with sync_playwright() as p:
    b,g=ap.op(p,w=390,h=1010,me='S M Taj Ahmed');g.add_style_tag(path=D+'mock.css')
    for k,t in(('up','up'),('res','res'),('sc','sc'),('one','sc')):
        ap.tap(g,'tab:matches');g.wait_for_timeout(300);ap.tap(g,'mt:'+t);g.wait_for_timeout(500);r=g.evaluate(open(D+'mock.js').read(),k)
        if k=='up':print(r)
        g.wait_for_timeout(900);g.screenshot(path=f'/tmp/mp_{k}.png');P.append(Image.open(f'/tmp/mp_{k}.png').convert('RGB'))
    b.close()
w,h=P[0].size;f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',38);c=Image.new('RGB',(2*(w+50)+50,2*(h+120)+30),'#e9ebef');d=ImageDraw.Draw(c)
for i,(im,t) in enumerate(zip(P,('1  Upcoming','2  Results','3  Scorecards','4  Tap a match'))):
    x=50+(i%2)*(w+50);y=90+(i//2)*(h+120);d.text((x,y-62),t,font=f,fill='#111');c.paste(im,(x,y))
c.save('/home/claude/out/Matches page new design.png')
