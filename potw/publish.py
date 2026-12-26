"""Put a new Players of the Week poster on the site: first slide of the hero carousel (#fCar) + first item in News (N).
Usage (repo root): python3 tools/potw/publish.py potw/2026-12-28.jpg "22 – 28 Dec 2026" tools/potw/last-spec.json
Replaces the previous POTW slide; keeps at most 4 POTW items in News.
Also runs make_card.py: one Player of the Week card per player (potw/cards/<date>/), listed in window.POTWP for profiles."""
import json,sys,re,html
img,week,specf=sys.argv[1:4];P=json.load(open(specf))['players']
s=open('index.html',encoding='utf-8').read()
alt=f"WCG Players of the Week poster, {week}: "+', '.join(p['n'] for p in P[:12])
slide=(f'<!--POTW-SLIDE--><a class="fsl" href="#news" data-more="See all news" data-poster="{img}"><img decoding="async" src="{img}" alt="{html.escape(alt)}" style="object-position:50% 40%">'
       f'<div class="fcap"><span class="kick">Players of the week</span><h1>{html.escape(P[0]["n"])} leads the week</h1><span class="dt">{html.escape(week)} · tap to see the full poster</span></div></a><!--/POTW-SLIDE-->')
s,n=re.subn(r'<!--POTW-SLIDE-->.*?<!--/POTW-SLIDE-->',lambda m:slide,s,count=1,flags=re.S);assert n==1
top=P[0];rest=', '.join(p['n'] for p in P[1:4])
txt=f"{top['n']} tops the week with {top['pts']} points ({top['line']})."+(f" Also on the poster: {rest}{' and more' if len(P)>4 else ''}." if rest else '')
item=[img,alt,week,"Players of the week",f"Players of the Week: {week}",txt]
m=re.search(r'^const N=(\[.*?\]);$',s,re.M);N=json.loads(m.group(1))
N=[x for x in N if x[3]!="Players of the week" or x[0]!=img]
pot=[x for x in N if x[3]=="Players of the week"]
if len(pot)>=4:N.remove(pot[-1])
N.insert(0,item)
s=s[:m.start(1)]+json.dumps(N,ensure_ascii=False)+s[m.end(1):]
open('index.html','w',encoding='utf-8').write(s);print('published',img)
# Romel asked (24 Dec 2026) to be told when the home slider gets too long; he decides what to remove. Never remove slides yourself.
_c=s[s.find('id="fCar"'):];_c=_c[:_c.find('</section>')];_t=re.findall(r'<a class="fsl.*?<span class="kick">(.*?)</span><h1>(.*?)</h1>',_c,re.S)
print('home slider slides:',len(_t))
if len(_t)>=8:print('REPORT TO ROMEL: the home slider now has',len(_t),'slides and is getting long. Ask him which to remove:',' | '.join(f'{i+1}. {k}: {h}' for i,(k,h) in enumerate(_t)))
# Individual Player of the Week card for every player on the poster (profile pop-up + profile page, with Download)
import subprocess,os
subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'make_card.py'),specf],check=True)
subprocess.run(['git','add','potw/cards','index.html'],check=False)
