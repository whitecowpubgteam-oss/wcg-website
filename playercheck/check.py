"""Player by player check after a data update: the live website against the communities themselves.
Needs open internet, so run it in the Composio workbench:
  import requests; exec(requests.get('https://raw.githubusercontent.com/whitecowpubgteam-oss/wcg-website/work/playercheck/check.py').text)
Only public stats are read and printed (no ids, phones, devices or emails). It changes nothing."""
import re,json,html,time,unicodedata,requests
UA={'User-Agent':'Mozilla/5.0 (compatible; club-stats-updater)'}
def G(u,js=False):
    for n in range(3):
        try:
            r=requests.get(u,headers=UA,timeout=60);return r.json() if js else r.text
        except Exception: time.sleep(3)
    return None
cl=lambda x:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip()
K=lambda n:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',str(n)).lower()) or str(n).strip()
RAW='https://raw.githubusercontent.com/whitecowpubgteam-oss/wcg-website/main/'
T=G('https://wcgefootball.com/?check='+str(int(time.time())));IDS=G(RAW+'.github/scripts/players.json',True)
def arr(s,rx):
    m=re.search(rx+r'(?=\[\s*\[)',s);d=0;q=False
    for j in range(m.end(),len(s)):
        c=s[j]
        if c=='"' and s[j-1]!='\\': q=not q
        elif not q and c in '[]':
            d+=1 if c=='[' else -1
            if not d: break
    return json.loads(re.sub(r',\s*\]$',']',s[m.end():j+1]))
def blk(b,n): return arr(T[T.find(f'/*{b}-START*/'):T.find(f'/*{b}-END*/')],rf'\b{n}:\s*')
def free(b): return json.loads(re.search(r'(?m)^(\[\[.*\]\])(?=\.forEach\(x=>\{if\(!'+b+r'\.pl\.some)',T)[1])
bad=[];ok={};new=[];down=[]
def cmp(c,site,live,names):
    """site, live: {key:[name,numbers...]}"""
    n=0
    for k,r in live.items():
        s=site.get(k)
        if not s: new.append(f'{c}: {r[0]} is missing on our site {dict(zip(names,r[1:]))}');continue
        d=[f'{names[i]} {s[i+1]} -> {r[i+1]}' for i in range(len(names)) if s[i+1]!=r[i+1]]
        if d: bad.append(f'{c}: {r[0]}: '+', '.join(d))
        else: n+=1
    ok[c]=f'{n} of {len(live)} the same';gone=[v[0] for k,v in site.items() if k not in live]
    if gone: ok[c]+=f' (on our site but not listed there now: {", ".join(gone)})'
def twice(c,rows):
    s=set()
    for r in rows:
        if K(r[0]) in s: bad.append(f'{c}: {r[0]} stands twice in our list')
        s.add(K(r[0]))
def wdl(c,rows,p,w,d,l):
    for r in rows:
        if r[w]+r[d]+r[l]!=r[p]: bad.append(f'{c}: {r[0]}: {r[w]}W {r[d]}D {r[l]}L is not {r[p]} matches')
# eFCOB
d=G('https://www.efcob.com/api/clubs/zofox49hx7drt6eeyanurbk8',True)
if d:
    EF=json.loads(re.search(r'(?s)const EF=(\{.*?\});',T)[1]);site={k:[k,v[0],v[2],v[3],v[4],v[1]] for k,v in EF.items()};h=list(dict.fromkeys([p['handle'] for p in d['players']]+list(IDS['efcob'])));live={}
    for i in range(0,len(h),2):
        for p in (G('https://www.efcob.com/api/players/compare?players='+','.join(h[i:i+2]),True) or {}).get('players',[]):
            n=IDS['efcob'].get(p['handle'],p['fullName'])
            if p['totalMatches']: live[K(n)]=[n,p['totalMatches'],p['wins'],p['draws'],p['losses'],p['goalsScored']]
    cmp('eFCOB',site,live,['played','W','D','L','goals']);wdl('eFCOB',list(site.values()),1,2,3,4)
else: down.append('eFCOB')
# COBEG
d=G('https://cobegbd.com/api/club/mirror?id=1163&matches=1',True)
if d:
    R=arr(T,r'const CBALL=(?:window\.CBALL=)?');twice('COBEG',R);live={}
    for p in d['squad']:
        n=IDS['cobeg'].get(p['id'],p['name']);s=p['stats']
        if s.get('played'): live[K(n)]=[n,s['played'],s['wins'],s['goalsFor']]
    cmp('COBEG',{K(r[0]):[r[0],r[2],r[3],r[4]] for r in R},live,['played','W','goals'])
else: down.append('COBEG')
# GKEC (club list + our free agents)
d=(G('https://gkecbd.com/api_ranking.php',True) or {}).get('playersRanking')
if d:
    R=blk('GK','pl');F=[r for r in free('GK') if K(r[0]) not in {K(x[0]) for x in R}];twice('GKEC',R);wdl('GKEC',R+F,5,6,7,8);byid={r[12]:r[0] for r in R if r[12]};live={}
    for p in d:
        n=byid.get(p['customId']) or IDS['gkec_free'].get(p['customId']) or (p['name'] if p.get('club') in('WCG eFootball Club','WCG Titans') and p['played'] else None)
        if n: live[K(n)]=[n,p['played'],p['win'],p['draw'],p['loss'],p['motm']]
    by={}
    for p in d: by.setdefault(K(p['name']),[]).append(p)
    for r in R:
        c=by.get(K(r[0]),[])
        if not r[12] and K(r[0]) not in live and len(c)==1: p=c[0];live[K(r[0])]=[r[0],p['played'],p['win'],p['draw'],p['loss'],p['motm']]
    cmp('GKEC',{K(r[0]):[r[0],r[5],r[6],r[7],r[8],r[10]] for r in R+F},live,['played','W','D','L','MOTM'])
else: down.append('GKEC')
# ECOB
t=G('https://ecob27.xyz/club/view.php?club_id=19')
if t:
    v=cl(re.sub(r'(?s)<(script|style).*?</\1>',' ',t));R=blk('EC','pl');twice('ECOB',R)
    cmp('ECOB',{K(r[0]):r for r in R},{K(m[1]):[m[1],int(m[2]),int(m[3]),int(m[4])] for m in re.finditer(r'(?:\d+D(?: - Renew)?|FREE|EXPIRED)\s+(?:👑\s*)?([^|]{2,60}?)\s+UID\b.*?\bPL\s+(\d+)\s+W\s+(\d+)\s+MOTM\s+(\d+)',v)},['played','W','MOTM'])
else: down.append('ECOB')
# EFOB
def rows(u): return [r for r in ([cl(x) for x in re.findall(r'(?s)<td.*?</td>',q)] for q in re.findall(r'(?s)<tr.*?</tr>',G(u) or '')) if len(r)>=12 and r[0].isdigit()]
E=[]
for n in range(1,9):
    q=rows(f'https://www.efob.net/player-rankings?search=WCG&page={n}');E+=[r for r in q if 'WCG eFootball Club' in r[1]]
    if len(q)<20: break
if E:
    R=blk('EB','pl')+free('EB');twice('EFOB',blk('EB','pl'));wdl('EFOB',R,2,3,4,5);live={}
    for r in E: n=re.sub(r'\s*WCG eFootball Club.*$','',r[1]);live[K(n)]=[n,*map(int,r[2:7])]
    for r in rows('https://www.efob.net/player-rankings?search=Rifat+Hossain'):
        if r[1].startswith('Rifat Hossain Free Agent') and int(r[2])>=60: live[K('Rifat Hossain')]=['Rifat Hossain',*map(int,r[2:7])]
    cmp('EFOB',{K(r[0]):[r[0],r[2],r[3],r[4],r[5],r[6]] for r in R},live,['played','W','D','L','MOTM'])
else: down.append('EFOB')
# PESBD
t=G('https://pesbdofficial.com/player_ranking.php?filter=overall&search=WCG')
if t:
    R=blk('PB','pl');twice('PESBD',R);wdl('PESBD',R,2,3,4,5);live={};z=lambda x:int(re.sub(r'[^\d-]','',x) or 0)
    for q in re.findall(r'(?s)<tr.*?</tr>',t):
        i=re.search(r'player\.php\?id=(\d+)',q);c=[cl(x) for x in re.findall(r'(?s)<td.*?</td>',q)]
        if not i or len(c)<12 or not z(c[2]): continue
        n=IDS['pesbd'].get(i[1],c[1].split(' WCG ')[0]);w,dd,l=z(c[3]),z(c[4]),z(c[5]);live[K(n)]=[n,z(c[2]) if abs(z(c[2])-w-dd-l)!=1 else w+dd+l,w,dd,l,z(c[7]),z(c[8])]
    cmp('PESBD',{K(r[0]):[r[0],r[2],r[3],r[4],r[5],r[6],r[7]] for r in R},live,['played','W','D','L','MOTM','goals'])
else: down.append('PESBD')
# eKickHub fills in only in a real browser: here only our own sums and doubles
R=blk('EK','pl');twice('eKickHub',R);wdl('eKickHub',R,2,3,4,5);ok['eKickHub']=f'{len(R)} players, our sums are right (the update itself reads their page)'
# squad list and results standing twice
SQ=json.loads(re.search(r'(?m)^const SQ=(\[.*?\]);',T)[1]);twice('Squad',[[n] for n in SQ])
for c,L,f in (('eFCOB',arr(T,r'const RS='),lambda r:(r[1],K(r[2]),K(r[5]),r[0])),('COBEG',arr(T,r'const CB='),lambda r:(r[1],K(r[2]),K(r[5]),r[0])),('GKEC',blk('GK','res'),lambda r:(r[0],K(r[1]),K(r[4]),r[5])),('ECOB',blk('EC','res'),lambda r:(r[0],K(r[1]),K(r[4]),r[5])),('EFOB',blk('EB','res'),lambda r:(r[0],K(r[1]),K(r[4]),r[5])),('PESBD',blk('PB','res'),lambda r:r[6])):
    s=set()
    for r in L:
        if f(r) in s: bad.append(f'{c} result stands twice: {r}')
        s.add(f(r))
for c,v in ok.items(): print('OK ' if not any(b.startswith(c+':') for b in bad) else 'SEE',c,v)
print('\nDIFFERENT OR DOUBLE:',*(bad or ['nothing']),sep='\n- ');print('\nMISSING ON OUR SITE:',*(new or ['nobody']),sep='\n- ');print('\nNOT READABLE NOW:',', '.join(down) or 'none');print(len(SQ),'players in the squad')
