"""New player signing posters: News + home slider + story page. Romel, 1 Jan 2027. Design 1 "Stadium Night"; poster text says WCG eFootball Club, never WhiteCow Gaming.
Posters are drawn by tools/signings/draw.py. Run from the repo root after the pictures are in signings/."""
import re,json,html
e=html.escape;s=open('index.html',encoding='utf-8').read();out='signings/2027-01-01.jpg';L=['Alamin Hossain','Showroar Islam Shajib','Inzamul Hassan','Asif Ahmed','Fahim Moon M']
alt='WCG new signings, 1 January 2027: '+', '.join(L)
m=re.search(r'^const N=(\[.*?\]);$',s,re.M);N=[x for x in json.loads(m[1]) if x[0]!=out]
N.insert(next((i for i,x in enumerate(N) if not x[0].startswith(('events/','news-rewards'))),0),[out,alt,'1 January 2027','New signings','Five new players join WCG','Welcome to WCG eFootball Club: '+', '.join(L[:-1])+' and '+L[-1]+'. Each player has his own signing poster. Open the full story to see and save all five.'])
s=s[:m.start(1)]+json.dumps(N,ensure_ascii=False)+s[m.end(1):]
sl=f'<!--SIGN-SLIDE--><a class="fsl on" href="#news" data-more="See all news" data-poster="{out}"><img decoding="async" src="{out}" alt="{e(alt)}" style="object-position:50% 30%"><div class="fcap"><span class="kick">New signings</span><h2>Five new players join WCG</h2><span class="dt">1 January 2027 · tap to see the full poster</span></div></a><!--/SIGN-SLIDE-->'
s=re.sub(r'<!--SIGN-SLIDE-->.*?<!--/SIGN-SLIDE-->\n?','',s,flags=re.S);a=s.find('id="fCar"');z=s.find('</section>',a);c=s[a:z].replace('class="fsl on','class="fsl');i=c.find('<!--WINS-SLIDE-->');assert i>0
s=s[:a]+c[:i]+sl+'\n'+c[i:]+s[z:];open('index.html','w',encoding='utf-8').write(s);print('added',len(N))
