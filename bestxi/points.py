"""All-community points of every WCG player (COBEG, eFCOB, GKEC, ECOB, EFOB, eKickHub, PESBD) -> tools/bestxi/now.json. See README.md."""
from playwright.sync_api import sync_playwright
import json,math,subprocess,time,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
sv=subprocess.Popen(['python3','-m','http.server','8766'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1.5)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.route('**/*',lambda r:r.continue_() if 'localhost:8766' in r.request.url else r.abort());g.goto('http://localhost:8766/');g.wait_for_timeout(2500)
    D=g.evaluate("wcgSquadNames().map(n=>{const x=wcgPlayerBuild(n);return {n,a:x.a||null,ef:x.ef||null,gk:x.gk||null,ec:x.ec||null,eb:x.eb||null,ek:x.ek||null,pb:x.pb||null,mt:x.mt||0,r:x.r||null}})")
    g.unroute_all(behavior='ignoreErrors');b.close()
sv.terminate();T=[]
for x in D:
    C={}  # community: (played, wins, draws or None)
    if x['a']:
        P,W=x['a'][3],x['a'][4];wr=float(x['a'][8 if '%' in str(x['a'][8]) else 7].strip('%'))/100;C['COBEG']=(P,W,max(0,round(2*(wr*P-W))))
    if x['ef']:C['eFCOB']=(x['ef'][0],x['ef'][2],x['ef'][3])
    for k,t in(('gk','GKEC'),('eb','EFOB'),('ek','eKickHub'),('pb','PESBD')):
        if x[k] and x[k]['p']:C[t]=(x[k]['p'],x[k]['w'],x[k]['d'])
    if x['ec'] and x['ec']['p']:C['ECOB']=(x['ec']['p'],x['ec']['w'],0)
    P=sum(c[0] for c in C.values());W=sum(c[1] for c in C.values());Dr=sum(c[2] for c in C.values())
    if P<1:continue
    T.append(dict(n=x['n'],p=P,w=W,d=Dr,c=C,k=len([1 for c in C.values() if c[0]>=5]),mt=x['mt'],r=x['r'],ef=x['ef'] and x['ef'][:2],eb=x['eb'] and [x['eb']['p'],x['eb']['gf']]))
avg=sum(t['w']+.5*t['d'] for t in T)/sum(t['p'] for t in T);mw=max(t['w'] for t in T);mm=max(t['mt'] for t in T)
for t in T:
    t['rate']=(t['w']+.5*t['d'])/t['p'];sm=(t['w']+.5*t['d']+60*avg)/(t['p']+60);t['q']=50*min(1,max(0,(sm-.40)/.30));t['e']=25*math.sqrt(t['w']/mw);t['m']=15*math.sqrt(t['mt']/mm);t['v']=10*min(1,t['k']/6);t['s']=t['q']+t['e']+t['m']+t['v']
T.sort(key=lambda t:-t['s']);json.dump(T,open('tools/bestxi/now.json','w'),ensure_ascii=False)
if __name__=='__main__':
    print('avg',round(avg,3),'max wins',mw,'max motm',mm)
    for i,t in enumerate(T[:24],1):print(i,t['n'],'| score %.1f = %.1f+%.1f+%.1f+%.1f'%(t['s'],t['q'],t['e'],t['m'],t['v']),'|',t['p'],t['w'],'%.1f%%'%(100*t['rate']),'motm',t['mt'],{k:v[:2] for k,v in t['c'].items()},'PPD',t['r'] and t['r']['rk'])
