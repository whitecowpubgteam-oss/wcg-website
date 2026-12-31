"""One-time patch (31 Dec 2026): Club Anniversary countdown (design B, scoreboard) replaces the December coins section; News item first. Start = 1 Feb 2027 00:00 BD time."""
import re
F='index.html';t=open(F,encoding='utf-8').read()
def rr(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
m=re.search(r'<section id="anniversary">.*?</section>',t,re.S);open('tools/section-anniversary.html','w',encoding='utf-8').write(m.group(0))
CAL='https://calendar.google.com/calendar/render?action=TEMPLATE&amp;text=%F0%9F%8E%89%20WCG%20Club%20Anniversary&amp;dates=20270201/20270202&amp;details=The%20WCG%20Club%20Anniversary%20event%20starts%20today.%20https%3A%2F%2Fwcgefootball.com%2F%23anniversary'
box=lambda i,l:f'<div class="evu"><b id="{i}">--</b><span>{l}</span></div>'
SEC=f'''<!--EVENT-START--><section id="anniversary" aria-labelledby="evT"><div class="evw"><div class="evl" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
 <div class="evb"><div class="evh"><img src="wsplash.webp" alt="" width="300" height="424" loading="lazy" decoding="async"><h2 id="evT"><span>WCG Club</span> <span>Anniversary</span></h2><div class="evk"><span>Kick-off</span><b>1 FEB</b><span>2027</span></div></div>
  <div class="evc" id="cd" role="timer" aria-live="off">{box('cdD','Days')}<i>:</i>{box('cdH','Hours')}<i>:</i>{box('cdM','Minutes')}<i>:</i>{box('cdS','Seconds')}</div>
  <p class="evgo" id="cdT" hidden>The event is live!</p>
  <p class="evp">...K??? coins · once again</p></div>
 <div class="evn"><a class="r" id="evR" href="{CAL}" target="_blank" rel="noopener">Remind me</a> <a href="https://www.facebook.com/share/g/1FwJCzRDLu/" target="_blank" rel="noopener">WCG Facebook group</a></div>
</div></section><!--EVENT-END-->'''
t=t[:m.start()]+SEC+t[m.end():]
CSS='''<style id="evcss">
#anniversary{padding:0!important;background:radial-gradient(90% 60% at 50% 0,#5a0f18,#07080c 75%)!important;color:#fff!important}
.evw{position:relative;max-width:620px;margin:0 auto;padding:44px 16px 24px;text-align:center}
.evl{position:absolute;left:16px;right:16px;top:12px;display:flex;justify-content:space-between}.evl i{width:42px;height:9px;border-radius:9px;background:#ffd9dc;box-shadow:0 0 24px 8px #ff233899}
.evb{border-radius:18px;border:2px solid #2d3444;background:linear-gradient(#151b29,#0a0d15);padding:16px 14px 15px;box-shadow:0 18px 50px #000,inset 0 0 0 4px #0a0d15}
.evh{display:flex;align-items:center;gap:12px;text-align:left;margin-bottom:14px}.evh img{height:74px;width:auto;flex:none}
#anniversary h2{font:800 37px/.94 "Barlow Condensed",sans-serif!important;text-transform:uppercase;margin:0!important;padding:0!important;border:0!important;color:#fff!important;letter-spacing:0}#anniversary h2:before,#anniversary h2:after{display:none!important}#anniversary h2 span{display:block;color:#fff!important}
.evk{margin-left:auto;text-align:right;flex:none}.evk span{display:block;font:700 12px/1.35 Inter,sans-serif;color:#c9ced8!important;text-transform:uppercase}.evk b{display:block;font:800 26px/1 "Barlow Condensed",sans-serif;color:#fff!important}
.evc{display:flex;gap:7px}.evc>i{font:800 40px/68px "Barlow Condensed",sans-serif;font-style:normal;color:#ff3b46;margin:0 -3px}.evu{flex:1;min-width:0}
.evu b{display:block;background:#140507 radial-gradient(circle,#ffffff0d 1px,#0000 1.3px) 0 0/6px 6px;border:1px solid #5a1219;border-radius:8px;padding:6px 0;font:800 56px/1 "Barlow Condensed",sans-serif;color:#ff3b46!important;text-shadow:0 0 16px #ff2338,0 0 3px #ff8a90;font-variant-numeric:tabular-nums}
.evu span{display:block;font:700 11px Inter,sans-serif;color:#ffb340!important;margin-top:7px;letter-spacing:.6px;text-transform:uppercase}
#anniversary p{margin:14px 0 0!important}#anniversary .evp{background:#140f05 radial-gradient(circle,#ffffff0d 1px,#0000 1.3px) 0 0/6px 6px;border:1px solid #5a4412;border-radius:8px;padding:10px;font:800 25px/1 "Barlow Condensed",sans-serif!important;color:#ffb340!important;text-transform:uppercase;text-shadow:0 0 12px #ffb34080}
#anniversary .evgo{margin:0!important;background:#140507;border:1px solid #5a1219;border-radius:8px;padding:20px 8px;font:800 42px/1 "Barlow Condensed",sans-serif!important;color:#ff3b46!important;text-transform:uppercase;text-shadow:0 0 16px #ff2338}#anniversary [hidden]{display:none!important}
.evn{display:flex;gap:10px;justify-content:center;margin-top:16px}.evn a{font:700 15px/1.2 Inter,sans-serif;border-radius:10px;padding:14px 18px;text-decoration:none;color:#fff!important;background:#ffffff14;border:1px solid #ffffff3a}.evn .r{background:#d61c2a;border-color:#d61c2a}
.evdl{display:inline-block;margin-left:7px;color:#ffb340}html.alt .nw .evdl{color:#b3121f}
@media(max-width:350px){.evb{padding:13px 10px}#anniversary h2{font-size:30px!important}.evh img{height:60px}.evu b{font-size:44px}.evc>i{line-height:56px;font-size:32px}.evu span{font-size:10px;letter-spacing:0}.evn a{padding:13px 12px;font-size:14px}#anniversary .evp{font-size:21px!important}}
@media(min-width:700px){.evu b{font-size:78px}.evc>i{line-height:90px;font-size:56px}#anniversary h2{font-size:48px!important}.evh img{height:96px}.evb{padding:24px}}
</style>
'''
i=t.index('</head>');t=t[:i]+CSS+t[i:]
i=t.index("const target=new Date('2027-01-01T00:00:00+06:00')");j=t.index('tick();setInterval(tick,1000);',i)
t=t[:i]+"""const target=new Date('2027-02-01T00:00:00+06:00').getTime(); /* WCG Club Anniversary: 1 February, midnight in Bangladesh (UTC+6), the same moment for every visitor */
window.wcgEv=()=>{const s=target-Date.now();return s<=0?'':s<864e5?'starts today':(n=>n+(n>1?' days':' day')+' to go')(Math.floor(s/864e5))};
function tick(){const c=$('cd');if(!c)return;let s=Math.floor((target-Date.now())/1000);if(s<=0){if(!c.hidden){c.hidden=true;$('cdT').hidden=false;$('evR').remove()}return}const p=x=>String(x).padStart(2,'0'),w=(i,v)=>{const b=$(i);if(b.textContent!==v)b.textContent=v};w('cdD',p(Math.floor(s/86400)));w('cdH',p(Math.floor(s%86400/3600)));w('cdM',p(Math.floor(s%3600/60)));w('cdS',p(s%60))}
"""+t[j:]
# News: new item first, December event ended
NEW='["events/club-anniversary-2027.jpg", "WCG Club Anniversary poster: stadium scoreboard with the date 1 February 2027 and the text ...K??? coins, once again", "1 February 2027", "Upcoming event", "WCG Club Anniversary", "One more celebration, with ...K??? coins once again this year. The event starts on 1 February 2027, midnight Bangladesh time. The countdown is running on our home page."], '
rr('const N=[[','const N=['+NEW+'[')
rr('"1 – 31 December 2026", "Event live", "WCG Anniversary Celebration", "We\'re celebrating for the whole of December. Join in, play and win exclusive rewards."','"1 – 31 December 2026", "Event ended", "WCG Anniversary Celebration", "We celebrated for the whole of December. The event has ended. Thank you to every player who took part!"')
rr("window.__NWN=all.length;","window.__NWN=all.length;{const h=[...document.querySelectorAll('#slides .nw h3')].find(x=>x.textContent==='WCG Club Anniversary'),d=window.wcgEv&&wcgEv();if(h&&d)h.insertAdjacentHTML('beforeend','<span class=\"evdl\">'+d+'</span>')}")
rr('<li><a href="#anniversary">Anniversary rewards</a></li>','<li><a href="#anniversary">Club Anniversary</a></li>')
rr('"Event live": "ইভেন্ট চলছে",','"Event live": "ইভেন্ট চলছে", "Event ended": "ইভেন্ট শেষ", "Upcoming event": "আসছে ইভেন্ট", "Club Anniversary": "ক্লাব বর্ষপূর্তি", "WCG Club Anniversary": "WCG ক্লাব বর্ষপূর্তি", "WCG Club": "WCG ক্লাব", "Kick-off": "শুরু", "1 FEB": "১ ফেব্রু", "The event is live!": "ইভেন্ট শুরু হয়েছে!", "...K??? coins · once again": "...K??? কয়েন · আবারও", "Remind me": "মনে করিয়ে দিন", "starts today": "আজ শুরু", "One more celebration, with ...K??? coins once again this year. The event starts on 1 February 2027, midnight Bangladesh time. The countdown is running on our home page.": "আরও একটি উদযাপন, এ বছর আবারও ...K??? কয়েন। ইভেন্ট শুরু ১ ফেব্রুয়ারি ২০২৭, বাংলাদেশ সময় রাত ১২টায়। কাউন্টডাউন চলছে আমাদের হোম পেজে।", "We celebrated for the whole of December. The event has ended. Thank you to every player who took part!": "পুরো ডিসেম্বর জুড়ে আমরা উদযাপন করেছি। ইভেন্ট শেষ। অংশ নেওয়া সব প্লেয়ারকে ধন্যবাদ!",')
rr("[/^Show fewer$/,()=>'কম দেখান']","[/^Show fewer$/,()=>'কম দেখান'],[/^(\\d+) days? to go$/,(m,n)=>'আর '+n+' দিন']")
# app: News > Club shows it on top
rr("kind=x=>nReach(x)?'Milestones'","kind=x=>/^events\\//.test(x[0])?'Club':nReach(x)?'Milestones'")
rr("[/^(wins|milestones)\\//,'#c98a1e','#2a1c05','wi']]","[/^(wins|milestones)\\//,'#c98a1e','#2a1c05','wi']],nEv=x=>/^events\\//.test(x[0])&&window.wcgEv?wcgEv():''")
rr("else if(/^news-stars/.test(r)){n=String(","else if(nEv(x))t+=': '+nEv(x);\n else if(/^news-stars/.test(r)){n=String(")
rr("nu:now-d<=864e5,","nu:now-d<=864e5&&(d<=now||!nEv(x)),")
rr("(H.d===now?'<i>ENDS TODAY</i>':'')","(nEv(H.x)?'<i>'+e(nEv(H.x).toUpperCase())+'</i>':/^events\\//.test(H.x[0])?'<i>LIVE</i>':H.d===now?'<i>ENDS TODAY</i>':'')")
rr("nDate(o.x[2])>=now)||null","(nDate(o.x[2])>=now||/^events\\//.test(o.x[0])))||null")
open(F,'w',encoding='utf-8').write(t)
# news page branch
p=open('tools/pages.py',encoding='utf-8').read()
if "events/" not in p:
    a="    elif 'reminders-vote' in f:";assert p.count(a)==1
    p=p.replace(a,"""    elif f.startswith('events/club-anniversary'):
        o.update(slug='wcg-club-anniversary-2027',title='WCG Club Anniversary starts on 1 February 2027',sec=[['What we know now',qa([('When does it start?','1 February 2027, 12:00 AM Bangladesh time.'),('How many coins?','That is still a surprise. The number will be shown here and on our home page.'),('How can I follow it?','Open wcgefootball.com to see the live countdown. Tap "Remind me" to save the date in your phone calendar.')])]],
          bn=['WCG ক্লাব বর্ষপূর্তি শুরু ১ ফেব্রুয়ারি ২০২৭',['আরও একটি উদযাপন, এ বছর আবারও ...K??? কয়েন। ইভেন্ট শুরু ১ ফেব্রুয়ারি ২০২৭, বাংলাদেশ সময় রাত ১২টায়।','কত কয়েন, সেটা এখনও চমক। wcgefootball.com-এ লাইভ কাউন্টডাউন দেখুন।']])
"""+a);open('tools/pages.py','w',encoding='utf-8').write(p)
