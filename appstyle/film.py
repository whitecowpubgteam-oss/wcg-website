from shots import *
import subprocess,io,sys,math
from PIL import ImageDraw,ImageFont
W,H,FPS=1080,1920,30;TEST=len(sys.argv)>1
import glob
subprocess.run("python3 -c \"from fontTools.ttLib import TTFont;f=TTFont('/home/claude/wcg-website/fonts/barlow-800.woff2');f.flavor=None;f.save('/home/claude/style/b.ttf')\"",shell=True)
try: BF=ImageFont.truetype('b.ttf',84)
except Exception: BF=None
IF=ImageFont.truetype(subprocess.run("fc-match -f '%{file}' 'Inter:medium'",shell=True,capture_output=True,text=True).stdout,32)
MASK=Image.new('L',(780,1688),0);ImageDraw.Draw(MASK).rounded_rectangle((0,0,779,1687),46,fill=255)
def plate(t,s):
    i=Image.new('RGB',(W,H),'#14171f');d=ImageDraw.Draw(i);d.rounded_rectangle((144,206,935,1905),54,fill='#2b303d')
    d.text((W/2,82),t,font=BF or IF,fill='#fff',anchor='mm');d.text((W/2,156),s,font=IF,fill='#b4bcc9',anchor='mm');return i
ff=None if TEST else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart','tmp.mp4'],stdin=subprocess.PIPE)
prev=None;P0=None;n=0;keys=[]
def out(i,k=1):
    global n,prev
    prev=i;n+=k
    if ff:
        b=i.tobytes()
        for _ in range(k): ff.stdin.write(b)
with sync_playwright() as p:
    b,c,g=start(p);g.add_style_tag(content='*:focus,*:focus-visible{outline:0!important}.tkS button:focus-visible{outline:0!important}html.aui .pcd :focus{outline:0!important}')
    q=b.new_page(viewport={'width':1080,'height':1920});q.goto('http://localhost:8765/robots.txt');q.set_content('<style>@font-face{font-family:B;src:url(http://localhost:8765/fonts/barlow-800.woff2)}body{margin:0;background:#14171f;text-align:center;color:#fff}h1{font:800 88px/1 B;margin:0;position:absolute;top:34px;width:100%}p{font:500 33px Inter;color:#b4bcc9;margin:0;position:absolute;top:134px;width:100%}i{position:absolute;left:144px;top:206px;width:792px;height:1700px;border-radius:54px;background:#2b303d}</style><h1>HOME</h1><p>x</p><i></i>',wait_until='networkidle');q.evaluate('document.fonts.ready.then(()=>1)');q.wait_for_timeout(500)
    def shot():
        i=P0.copy();i.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=92))).convert('RGB'),(150,212),MASK);return i
    def cap(t,s):
        global P0
        q.evaluate("([t,s])=>{document.querySelector('h1').textContent=t;document.querySelector('p').textContent=s}",[t,s]);P0=Image.open(io.BytesIO(q.screenshot())).convert('RGB')
    def show(sec,wait=900):
        g.wait_for_timeout(wait);i=shot()
        if prev is not None:
            a=prev
            for k in range(1,8): out(Image.blend(a,i,k/8))
        out(i,int(sec*FPS))
        if TEST: i.resize((270,480)).save(f't{len(keys):02}.png');keys.append(1)
    def scroll(sel,to,sec):
        y0=g.evaluate("s=>document.querySelector(s).scrollTop",sel);m=g.evaluate("s=>{const e=document.querySelector(s);return e.scrollHeight-e.clientHeight}",sel);to=min(to,m)
        if TEST: g.evaluate("([s,y])=>document.querySelector(s).scrollTop=y",[sel,to]);show(1,500);return
        N=int(sec*FPS)
        for k in range(1,N+1):
            q=k/N;q=q*q*(3-2*q);g.evaluate("([s,y])=>document.querySelector(s).scrollTop=y",[sel,y0+(to-y0)*q]);out(shot())
    def dot(js):
        r=g.evaluate("j=>{const e=eval(j),b=e.getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2]}",js);a=prev
        if TEST: return
        for k in range(9):
            i=a.copy();o=Image.new('RGBA',i.size,(0,0,0,0));R=52-k*2;x,y=150+r[0]*2,212+r[1]*2;ImageDraw.Draw(o).ellipse((x-R,y-R,x+R,y+R),fill=(255,255,255,120),outline=(255,255,255,230),width=5);i.paste(o,(0,0),o)
            out(i);
        globals()['prev']=a
    def go(a):
        dot("[...document.querySelectorAll('#wapp [data-a]')].find(e=>e.dataset.a===%s)"%json.dumps(a));tap(g,a)
    S='#wapp .sc'
    cap('HOME','Players of the week on top, next match, your stats');show(2.4);scroll(S,560,2.2);out(prev,30);scroll(S,9999,1.8);out(prev,30)
    cap('MATCHES','Upcoming, results and scorecards');go('tab:matches');show(1.8);scroll(S,420,1.2);out(prev,12);g.evaluate("document.querySelector('#wapp .sc').scrollTop=0");go('mt:res');show(1.8);go('mt:sc');show(1.6)
    cap('AWARDS: TROPHIES','Same trophy cabinet, tap a trophy for its story');go('tab:awards');show(1.8,2600);dot("document.querySelector('#wapp .tk [data-tk=befc]')");g.evaluate("document.querySelector('#wapp .tk [data-tk=befc]').click()");show(2,1300);g.go_back();g.wait_for_timeout(500)
    cap('AWARDS: RANKINGS','Top 3 stand on a podium');show(.3,300);go('aw:rank');show(2);scroll(S,420,1.3);out(prev,15);g.evaluate("document.querySelector('#wapp .sc').scrollTop=0")
    cap('PLAYER PAGE','Big photo, all stats, compare and share');go('player:Protham Sarker');show(2.2,1200)
    sel=g.evaluate("()=>{const e=[...document.querySelectorAll('.pcd,.pcd *')].find(x=>x.scrollHeight>x.clientHeight+80&&/auto|scroll/.test(getComputedStyle(x).overflowY));e.id=e.id||'scrX';return '#'+e.id}");scroll(sel,480,1.6);out(prev,15);g.go_back();g.wait_for_timeout(600)
    cap('AWARDS: MILESTONES','Who is close to the next wins club');go('aw:mile');show(1.7);scroll(S,520,1.3);out(prev,12);g.evaluate("document.querySelector('#wapp .sc').scrollTop=0")
    cap('AWARDS: STARS','Star of the month, players of the week');go('aw:star');show(1.7)
    cap('AWARDS: MY CARDS','Your card in 4 styles, share or download');go('aw:card');show(2,1800)
    cap('NEWS','Big poster first, then all news');go('tab:news');show(1.8);scroll(S,620,1.5);out(prev,15)
    cap('MORE','Every button is still here');go('tab:more');show(2.4)
    cap('SQUAD','All 69 players');go('squad');show(2);g.go_back();g.wait_for_timeout(600)
    cap("FANS' VOTE",'Vote for the man of the match');go('votes');show(1.8);g.go_back();g.wait_for_timeout(600)
    cap('STYLE A: STADIUM','Demo only. The live app has not changed');g.evaluate("[...document.querySelectorAll('#wapp [data-a]')].find(e=>e.dataset.a==='tab:home').click()");show(2.8)
    b.close()
if ff: ff.stdin.close();print(ff.wait())
print(n/30,'s')
if TEST:
    m=len(keys);w=Image.new('RGB',(270*9,480*math.ceil(m/9)));[w.paste(Image.open(f't{i:02}.png'),(270*(i%9),480*(i//9))) for i in range(m)];w.save('test.png')
