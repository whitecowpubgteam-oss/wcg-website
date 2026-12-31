t=open('film1.html',encoding='utf-8').read()
def rr(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
# grid comes from the track: U = seconds of one step, T0 = where step 0 is
rr("const BAR=60/140*4,HD=","const BAR=__U__,BB=__BB__,OFF=__OFF__,TEND=__END__,HD=")
rr("const b=t/BAR,bt=b*4,","const b=(t-OFF)/BAR,bt=b*BB,");rr("const bt=b*4,pu=Math.exp(-(bt%1)*2.6),T=b*BAR","const bt=b*BB+400,pu=Math.exp(-(bt%1)*2.6),T=b*BAR")
rr("pu=Math.exp(-(bt%1)*3)","pu=Math.exp(-(((bt%1)+1)%1)*3)")
# Rafi out: news gets NH Rony's team mate Ruhul? no: Tasriq
rr("['abdullahalrafi']","['fazlerabby2']")
rr("['redoanalazizrafy',1770]","['ridoy',1770]");rr("['rakinahmedzyan',395]","['alvee',395]");rr("['nazmulnayem',1280]","['mahbuburrahman',1280]")
rr('<div class="ph a" style="left:70px;top:56px;--g:#ff2338aa"><img src="s/news_0.jpg">','<div class="ph a" style="left:70px;top:56px;--g:#ff2338aa"><img src="s/home_0.jpg">')
# leaders 29-32, founder 32-34, end 34-
rr("const D4=mk(","const LD3=[['alvee','CAPTAIN','AL VÈÈ',330,'#ff2338'],['mahbuburrahman','MANAGER','MAHBUBUR RAHMAN',960,'#ffb01f'],['ridoy','FOUNDING MEMBER','RIFATUL ISLAM RIDOY',1590,'#1f9bff']];\nconst DL=mk('<div class=\"out\" id=\"lo\" style=\"top:40px;font-size:400px\">LEADERS</div>'+LD3.map(([n,r,nm,x,c],i)=>`<div class=\"ln ld\" style=\"--g:${c};z-index:${i===1?3:2};position:absolute;inset:0\">${man(n,i===1?236:222,x,i===1?170:196,c,1)}</div>`).join('')+'<div style=\"position:absolute;inset:600px 0 0;background:linear-gradient(#0000,#000000f0 42%);z-index:5\"></div>'+LD3.map(([n,r,nm,x,c])=>`<div class=\"lt\" style=\"position:absolute;left:${x-310}px;width:620px;top:812px;text-align:center;z-index:6\"><span style=\"display:inline-block;font:800 32px BC;letter-spacing:4px;background:${c};color:${c==='#ffb01f'?'#1b1206':'#fff'};border-radius:8px;padding:10px 20px 9px\">${r}</span><div class=\"lh\" style=\"font:800 78px/1 BC;margin-top:18px;white-space:nowrap\">${nm}</div></div>`).join(''));\nconst D4=mk(")
rr("26,29,31],COL","26,29,32,34],COL");rr("'#ffb01f','#ff5030'];\nfunction streaks","'#ffb01f','#5dffa0','#ff5030'];\nfunction streaks")
rr("c===26||c===29?1","c===26||c===32?1")
i=t.index(" // founder");j=t.index(" // end",i);f=t[i:j].replace("b>=29&&b<31","b>=32&&b<34").replace("(b-29)","(b-32)").replace("((31-b)","((34-b)");
L=""" // leaders
 show(DL,b>=29&&b<32);if(b>=29&&b<32){c1='#ff2338';c2='#ffb01f';const u=(b-29)*BAR,st=BAR*.5;$('#lo').style.transform=`translateX(${60-u*26}px)`;DL.querySelectorAll('.ld').forEach((m,i)=>{const a=eo((u-i*st)/.55),z=u-i*st;m.style.opacity=cl(z/.12);m.style.transform=`translate(${(1-a)*[-420,0,420][i]}px,${(1-a)*(i===1?380:0)+-4*z}px)`;m.style.filter=(a<.96?`blur(${(1-a)*20}px) `:'')+'drop-shadow(0 0 30px var(--g))'});DL.querySelectorAll('.lt').forEach((m,i)=>{const z=u-i*st-.12,k=eb(z/.4);m.style.opacity=cl(z/.1);m.style.transform=`scale(${1.7-.7*k})`;gl(m.querySelector('.lh'),z)});const o=cl(1-((32-b)*BAR)/.25);DL.style.transform=`scale(${1+o*o*.5})`;DL.style.filter=o?`blur(${o*20}px)`:'none'}
"""
t=t[:i]+L+f+t[j:]
rr("show(D5,b>=31);if(b>=31){const u=(b-31)","show(D5,b>=34);if(b>=34){const u=(b-34)")
rr("b<3||b>=31?'block'","b<3||b>=34?'block'");rr("if(b>=31){$('#lg')","if(b>=34){$('#lg')")
rr("cl((t-54.6)/1.1)","cl((t-TEND+1.3)/1.2)")
# intro times follow the first drop
rr("clear","clear",t.count("clear"))
open('film.html','w',encoding='utf-8').write(t)
f=open('film.py').read()
if '__U__' not in f:
    f=f.replace(".replace('__ICON__','icon-512.png')",".replace('__ICON__','icon-512.png');G=json.load(open('grid.json'));H=H.replace('__U__',str(G['U'])).replace('__BB__',str(G['BB'])).replace('__OFF__',str(G['OFF'])).replace('__END__',str(G['END']))");open('film.py','w').write(f)
