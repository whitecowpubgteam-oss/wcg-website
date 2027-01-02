"""Wins Club series: put today's club poster first in News (website + app) with the full explanation, and first in the home slider.
  python3 tools/milestone/wins_club_publish.py 50        (after wins_club_data.py and wins_club.py; repo served on :8765)"""
import re,json,sys,os,datetime,html
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
K=int(sys.argv[1]);now=datetime.datetime.utcnow()+datetime.timedelta(hours=6);day=now.strftime('%Y-%m-%d');nice=now.strftime('%-d %B %Y')
SH=eval(re.search(r'^SH=(\{.*?\})$',open('tools/milestone/wins_club.py').read(),re.M)[1])
P=[r for r in json.load(open('/tmp/lg/club.json')) if K<=r[1]<K+50];L=sorted({r[1]//50*50 for r in json.load(open('/tmp/lg/club.json'))});nx=L[L.index(K)+1] if K!=L[-1] else None
nm=lambda r:SH.get(r[0],r[0]);n=len(P);assert P and all(sum(r[4].values())==r[1] for r in P)
os.makedirs('wins',exist_ok=True);f=f'wins/{K}-{day}.jpg';im=Image.open(f'/home/claude/out/WCG {K} wins club.jpg').convert('RGB');im.save(f,quality=88)
one=n==1;who=f'{n} player{"" if one else "s"}'
br=lambda r:' + '.join(f'{a} {v}' for a,v in r[4].items() if v)
en=[['Who is in it?',f'Every WCG player who has {K} to {K+49} wins today. The player with the most wins comes first.'],
['How do we count the wins?','We add his official wins from six communities: COBEG, ECOB, EFOB and eKickHub (all matches), eFCOB (2025/26 season) and GKEC (2026). A draw is not a win.'],
['Each player, community by community',' · '.join(f'{nm(r)}: {br(r)} = {r[1]} wins in {r[2]} matches' for r in P)+'.'],
['Why is my number different on COBEG?','COBEG shows two boxes. All-Time is official matches. Career is the same matches plus unofficial ones. We count only official matches, so no match is counted twice.'],
['What is not counted?','PESBD and TTSBD. This series started before we could read PESBD, so all its posters use the same six communities. TTSBD numbers cannot be read.'],
['I am not in it. Why?',f'You may be in another Wins Club, or not at 50 wins yet. When you reach the next number, you move up. Numbers are from {nice}.']]
bn=[['কারা আছেন?',f'আজ পর্যন্ত যে WCG খেলোয়াড়দের {K} থেকে {K+49} জয় আছে, তারা সবাই। বেশি জয় যার, তিনি আগে।'],
['জয় কীভাবে গোনা হয়?','ছয়টি কমিউনিটির অফিসিয়াল জয় যোগ করা হয়: COBEG, ECOB, EFOB ও eKickHub (সব ম্যাচ), eFCOB (২০২৫/২৬ সিজন) এবং GKEC (২০২৬)। ড্র জয় হিসেবে ধরা হয় না।'],
['প্রত্যেক খেলোয়াড়ের হিসাব',' · '.join(f'{nm(r)}: {br(r)} = {r[1]} জয়, {r[2]} ম্যাচ' for r in P)+'।'],
['COBEG-এ আমার সংখ্যা আলাদা কেন?','COBEG-এ All-Time মানে অফিসিয়াল ম্যাচ। Career মানে সেই একই ম্যাচের সঙ্গে আনঅফিসিয়াল ম্যাচও। আমরা শুধু অফিসিয়াল ম্যাচ গুনি, তাই কোনো ম্যাচ দুইবার গোনা হয় না।'],
['কী গোনা হয়নি?','PESBD ও TTSBD। PESBD-এর সংখ্যা পাওয়ার আগেই এই সিরিজ শুরু হয়েছে, তাই সব পোস্টারে একই ছয়টি কমিউনিটি ধরা হয়। TTSBD-এর সংখ্যা পাওয়া যায় না।'],
['আমি নেই কেন?',f'আপনি হয়তো অন্য Wins Club-এ আছেন, অথবা এখনো ৫০ জয় হয়নি। পরের সংখ্যায় পৌঁছালে আপনি উপরের ক্লাবে যাবেন। সংখ্যাগুলো {nice}-এর।']]
item=[f,f'WCG {K} Wins Club, {nice}: '+', '.join(f'{nm(r)} {r[1]} wins' for r in P),nice,'Milestones',f'WCG {K} Wins Club',
 (f'{nm(P[0])} is the only WCG player with {K} to {K+49} wins: {P[0][1]} wins in {P[0][2]} matches.' if one else f'{who} have {K} to {K+49} wins for WCG. {nm(P[0])} is first with {P[0][1]}. Also in the club: '+', '.join(f'{nm(r)} ({r[1]})' for r in P[1:])+'.')+(f' Next poster: the {nx} Wins Club.' if nx else '')]
s=open('index.html',encoding='utf-8').read()
m=re.search(r'^const N=(\[.*?\]);$',s,re.M);N=[x for x in json.loads(m[1]) if x[0].split('?')[0]!=f];N.insert(next((i for i,x in enumerate(N) if not x[0].startswith(('events/','news-rewards'))),0),item);s=s[:m.start(1)]+json.dumps(N,ensure_ascii=False)+s[m.end(1):]
m=re.search(r'/\*HOW-START\*/window\.NHOW=(\{.*?\});?/\*HOW-END\*/',s,re.S);H=json.loads(m[1]);H={f:{'en':en,'bn':bn},**{k:v for k,v in H.items() if k!=f}};s=s[:m.start(1)]+json.dumps(H,ensure_ascii=False)+s[m.end(1):]
# home slider (Romel, 27 Dec 2026: "I want this in both"): one Wins Club slide, first in the slider, replaced every day. No other slide is removed.
e=html.escape
sl=(f'<!--WINS-SLIDE--><a class="fsl on" href="#news" data-more="See all news" data-poster="{f}"><img loading="lazy" decoding="async" src="{f}" alt="{e(item[1])}" style="object-position:50% 20%">'
 f'<div class="fcap"><span class="kick">Wins Club · {L.index(K)+1} of {len(L)}</span><h2>{K} Wins Club: {who}</h2><span class="dt">{nice} · tap to see the full poster</span></div></a><!--/WINS-SLIDE-->')
s=re.sub(r'<!--WINS-SLIDE-->.*?<!--/WINS-SLIDE-->\n?','',s,flags=re.S);a=s.find('id="fCar"');b=s.find('</section>',a);car=s[a:b].replace('class="fsl on','class="fsl');q=re.search(r'(<!--[A-Z]+-SLIDE-->)?<a class="fsl',car).start()
s=s[:a]+car[:q]+sl+'\n'+car[q:]+s[b:];print('slides:',(car[:q]+sl+car[q:]).count('class="fsl'))
open('index.html','w',encoding='utf-8').write(s);print('News:',f,'|',item[5])
