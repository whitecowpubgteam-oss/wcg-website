"""v3: no leaders scene; writes film.html (wide) or, with V, the 1080x1920 reel"""
import sys,re,subprocess
subprocess.run(['python3','ed2.py'],check=True)
t=open('film.html',encoding='utf-8').read()
def rr(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
i=t.index("const LD3=");j=t.index("const D4=mk(");t=t[:i]+t[j:]
i=t.index(" // leaders");j=t.index(" // founder");t=t[:i]+t[j:]
rr("64,72,82,88]","64,72,80]");rr("c===64||c===82?1","c===64||c===72?1")
rr("show(D4,b>=82&&b<88);if(b>=82&&b<88)","show(D4,b>=72&&b<80);if(b>=72&&b<80)");rr("(b-82)*BAR","(b-72)*BAR");rr("((88-b)*BAR)","((80-b)*BAR)")
rr("show(D5,b>=88);if(b>=88){const u=(b-88)*BAR","show(D5,b>=80);if(b>=80){const u=(b-80)*BAR");rr("b<0||b>=88?'block'","b<0||b>=80?'block'");rr("if(b>=88){$('#lg')","if(b>=80){$('#lg')")
if len(sys.argv)>1:
    rr("width:1920px;height:1080px","width:1080px;height:1920px",2);rr('width="960" height="540"','width="540" height="960"');rr('width="1920" height="1080"','width="1080" height="1920"',2)
    rr("w/trophies/stage-wide.webp) 50% 0/cover","w/trophies/stage.webp) 50% 0/cover")
    rr("clearRect(0,0,1920,1080)","clearRect(0,0,1080,1920)",2);rr("fillRect(0,0,1920,1080)","fillRect(0,0,1080,1920)")
    # streaks, sparks
    rr("let x=r()<.5?-200:2100,y=r()*1080","let x=r()<.5?-200:1280,y=r()*1920");rr("x+=dir*(330+r()*260)","x+=dir*(200+r()*190)");rr("(r()-.5)*1250,-80,1160","(r()-.5)*1700,-80,2000")
    rr("lx=r()*1920,ly=r()*500","lx=r()*1080,ly=r()*1000");rr("x0=r()*1920","x0=r()*1080");rr("y=1120-((T+ph)*sp)%1200","y=1960-((T+ph)*sp)%2050")
    # beams
    rr("clearRect(0,0,960,540)","clearRect(0,0,540,960)");rr("fillRect(0,0,960,540)","fillRect(0,0,540,960)");rr("x=60+i*120","x=30+i*68.5");rr("l=720,w=.055","l=1100,w=.045");rr("createRadialGradient(480,560,0,480,560,560)","createRadialGradient(270,820,0,270,820,620)")
    # section scenes: title and points on top, phone and player below
    rr("px=r?1235:685,mx=r?1660:262","px=r?360:720,mx=r?838:242");rr("man(c[9][0],r?190:190,mx,r?250:250,c[2])","man(c[9][0],196,mx,955,c[2])")
    rr("left:${px-231}px;top:56px","left:${px-231}px;top:815px");rr("left:${r?96:985}px;top:190px;width:900px","left:70px;top:215px;width:940px");rr("const w=r?860:840","const w=930")
    rr(".tx h1{font:800 178px/.88 BC;text-transform:uppercase;margin:22px 0 26px",".tx h1{font:800 178px/.88 BC;text-transform:uppercase;margin:18px 0 18px");rr("font:600 42px/1.2 Inter;margin-top:16px","font:600 40px/1.15 Inter;margin-top:12px")
    # intro
    rr('id="t0" style="top:760px;font-size:150px;text-transform:none">WCG eFOOTBALL CLUB','id="t0" style="top:1060px;font-size:152px;text-transform:none">WCG<br>eFOOTBALL CLUB');rr('id="t1" style="top:915px','id="t1" style="top:1400px')
    rr("burn(t,960,400,","burn(t,540,680,");rr("burn(u,960,390,","burn(u,540,680,");rr("LW=400","LW=520")
    # dark/light, search: two phones at a time
    rr("left:${120+i*430}px;top:220px","left:${70+(i%2)*480}px;top:560px");rr('style="top:44px;font-size:120px" id="q0">DARK OR LIGHT · ENGLISH OR বাংলা','style="top:190px;font-size:150px" id="q0">')
    rr("'DARK OR LIGHT · ENGLISH OR বাংলা':'SEARCH ANY PLAYER, CLUB OR MATCH';if(q.textContent!==w)q.textContent=w","'DARK OR LIGHT<br>ENGLISH OR বাংলা':'SEARCH ANY<br>PLAYER OR MATCH';if(q.dataset.w!==w){q.dataset.w=w;q.innerHTML=w}")
    rr("(b-54-i*.75)*BAR","(b-54-[0,.75,3,3.6][i])*BAR");rr("ho=(b<57&&(i<2||i===3))||(b>=57&&i===2)","ho=b<57?i<2:i>1");rr("p.style.opacity=cl(s/.08)","p.style.opacity=ho?cl(s/.08):0")
    # line-up
    i=t.index("const L=[[");j=t.index("const D2=mk(");t=t[:i]+"const L=[['shojibhossain2',170],['antu',420],['smtajahmed2',670],['rifathossain2',915],['nazmulnayem',540],['nhrony2',300],['mahbuburrahman',790],['alvee',215],['ridoy',870],['prothamsarker',540]];\n"+t[j:]
    rr("man(n,i>7?152:i>5?132:118,x,i>7?270:i>5?330:385,'#ff233855',i>7?4:i>5?3:1)","man(n,i>8?215:i>6?185:i>3?150:128,x,i>8?860:i>6?900:i>3?700:560,'#ff233855',i>8?6:i>6?5:i>3?3:1)")
    rr("Math.abs(4-j%9)*.02","j*.02");rr('id="o2" style="top:60px"','id="o2" style="top:190px;font-size:330px"');rr("inset:640px 0 0;background:linear-gradient(#0000,#000000e8 45%)","inset:1180px 0 0;background:linear-gradient(#0000,#000000f0 32%)");rr('style="top:800px;z-index:6" id="q2"','style="top:1370px;z-index:9;font-size:204px" id="q2"');rr("z-index:5\"></div><div class=\"big\"","z-index:8\"></div><div class=\"big\"")
    # google play
    rr('style="left:70px;top:56px;--g:#ff2338aa"','style="left:50px;top:1080px;--g:#ff2338aa"');rr('style="left:1388px;top:56px','style="left:568px;top:1080px')
    rr("left:830px;top:110px;width:260px","left:410px;top:200px;width:260px");rr('id="g0" style="top:440px;font-size:166px"','id="g0" style="top:490px;font-size:192px"');rr('id="g1" style="top:625px;font:800 92px','id="g1" style="top:690px;font:800 128px');rr('id="g2" style="top:755px;','id="g2" style="top:838px;');rr('id="g3" style="top:850px;','id="g3" style="top:925px;')
    rr("rotateY(24deg) rotate(-3deg)","rotateY(14deg) rotate(-4deg)");rr("rotateY(-24deg) rotate(3deg)","rotateY(-14deg) rotate(4deg)")
    # founder, end
    rr('style="top:150px;font-size:520px" id="f9"','style="top:200px;font-size:330px" id="f9"');rr("man('romel',400,1390,120,'#ffb01f',2)","man('romel',470,560,360,'#ffb01f',2)");rr("inset:560px 0 0;background:linear-gradient(#0000,#000000d0 80%)","inset:900px 0 0;background:linear-gradient(#0000,#000000f0 40%)");rr('style="left:110px;top:400px;z-index:4"','style="left:80px;top:1130px;z-index:4"');rr('id="f1" style="font-size:210px"','id="f1" style="font-size:236px"')
    rr('id="e0" style="top:760px;font-size:136px">JOIN THE REVOLUTION','id="e0" style="top:1090px;font-size:200px">JOIN THE<br>REVOLUTION');rr('id="e1" style="top:910px','id="e1" style="top:1480px')
open('film.html','w',encoding='utf-8').write(t)
