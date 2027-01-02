"""safety tests on fake data: nothing touches the network or index.html"""
import sys,os,json,io,contextlib;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.argv=['x','--dry-run']
for k in ('GITHUB_STEP_SUMMARY','RUN_REPORT','OUT_PAGE'):os.environ.pop(k,None)
import update_data as u,re;P=u.P;a,b=P.block('EC');P.t=P.t[:a]+re.sub(r'upd:"[^"]*"','upd:"1 December 2026"',P.t[a:b],count=1)+P.t[b:];S0=P.t;ok=0   # an old ECOB date, so that a new one always shows
def t(name,f,want=None):
    global ok
    P.t=S0;u.rep.update({k:[] for k in u.rep})
    try:r=f();e=None
    except (u.Odd,u.Skip) as x:r=None;e=type(x).__name__+': '+str(x)
    good=(e and want and want in e) or (not want and not e and r is not False);ok+=bool(good);print('PASS' if good else 'FAIL',name,'|',(e or str(r))[:150])
base=[list(x) for x in P.read('EC','pl')]
def mod(i,j,v):
    r=[list(x) for x in base];r[i][j]=v;return r
put=lambda rows:u.put_players('ECOB','EC',rows,2,1,{1:'played',2:'wins'},lambda r:(-r[1],-r[2]))
t('wins go down -> stop',lambda:put(mod(0,2,5)),'went down')
t('wins double -> stop',lambda:put(mod(0,2,base[0][2]*2+2)),'doubled')
t('same player twice -> stop',lambda:put(base+[[base[0][0].upper(),40,20,1]]),'twice')
t('most players missing -> kept, not deleted',lambda:(put(base[:3]) is False) and len(P.read('EC','pl'))==len(base))
t('normal win is written',lambda:put(mod(0,2,base[0][2]+1)) and any(r[2]==base[0][2]+1 for r in P.read('EC','pl')))
D=lambda r:r[0];T=lambda r:(r[1],r[4])
res=lambda new:u.put_results('ECOB','EC','res',new,D,T,u.Score(2,3));o=P.read('EC','res')
t('same result again -> nothing',lambda:res([list(o[0])]) is False)
t('same match, home and away swapped, other spelling -> nothing',lambda:res([[o[0][0],o[0][4],o[0][3],o[0][2],o[0][1].upper()+' (ABC)',o[0][5]]]) is False)
def fix():
    x=list(o[0]);x[2]+=1;res([x]);n=P.read('EC','res');return len(n)==len(o) and n[0][2]==o[0][2]+1
t('corrected score -> updated in place, no second row',fix)
t('old match outside the window -> ignored',lambda:res([['2026-01-01','WCG eFootball Club',5,1,'Old Fc','Cup']]) is False)
def code():
    r=[list(x) for x in o];r[0][5]='<script>x</script>"';P.write('EC','res',r);return '<' not in P.read('EC','res')[0][5] and '"' not in P.read('EC','res')[0][5]
t('code inside a name from another site is removed',code)
def lay():
    n=S0.count('\n',*P._at('','CBALL'));P.write('','CBALL',P.read('','CBALL'));return n==P.t.count('\n',*P._at('','CBALL'))
t('one-line lists stay on one line (WCG Control needs that)',lay)
def runall(d):
    def bad():raise ValueError('boom')
    def good():P.stamp('EC');u.rep['changes'].append('x')
    u.JOBS=[('A',bad),('B',good)]
    with contextlib.redirect_stdout(io.StringIO()):u.main()
    return u.rep['odd'] and P.t!=S0 and 'boom' in str(u.rep['odd'])
t('one broken site does not stop the others',lambda:runall(1))
import re
FR=lambda:json.loads(re.search(r'^(\[\[.*\]\])(?=\.forEach\(x=>\{if\(!GK\.pl\.some)',P.t,re.M)[1])
def free(d,stay):
    a=[list(x) for x in FR()];b=list(a[0]);b[5]+=d;b[6]+=d;u.put_free('GKEC','GK',[b],6,5,{5:'played'});n=FR();return len(n)==len(a) and n[1:]==a[1:] and n[0]==(a[0] if stay else b)
t('free agent played one more match -> written',lambda:free(1,False))
t('free agent numbers go down -> old numbers kept',lambda:free(-3,True))
pg=dict(p=10,w=5,d=2,g=20,rk=9,pts=100);nw=lambda p,w,g,q:(lambda r:(r['p'],r['w'],r['d'],r['g']))(u.newer(pg,dict(played=p,wins=w,goalsFor=g,points=q,rank=8)))
t('COBEG squad list is newer: win, draw, loss counted right',lambda:nw(11,6,22,113)==(11,6,2,22) and nw(11,5,22,103)==(11,5,3,22) and nw(11,5,21,94)==(11,5,2,21))
t('COBEG: two new matches, result not certain -> wait for the page',lambda:nw(12,6,22,110)==(10,5,2,20) and nw(10,5,20,100)==(10,5,2,20))
def dates():
    for n in ('eFCOB','COBEG','GKEC','ECOB','EFOB','eKickHub'):u.checked(n)
    d=u.long(u.TODAY);return all(f'upd:"{d}"' in P.t[slice(*P.block(b))] for b in ('CBC','GK','EC','EB','EK')) and P.t.count(d+' (BD time)')>=2 and P.read('EC','pl')==base
t('community read, nothing new -> only its date is new',dates)
PG='eKickHub\nCLASH OF TITANS\nQUARTER-FINAL · JAN 01\nCHATTALA EMPIRE\n3\n:\n1\nLIVE - 11 VS 11\nWCG EFOOTBALL CLUB\n4/11 played\nGoals 13-6\nMATCH\n1\nAbdullah\n4\n1'
t('eKickHub match still being played -> not a result',lambda:u.ek_match(PG,'x',2027)==(['2027-01-01','Chattala Empire',3,1,'WCG','Clash of Titans · Quarter-Final'],False))
t('eKickHub match finished -> result with our name',lambda:u.ek_match(PG.replace('4/11','11/11').replace('LIVE - 11 VS 11','FULL TIME').replace('3\n:\n1\n','3 : 8\n'),'x',2027)==(['2027-01-01','Chattala Empire',3,8,'WCG','Clash of Titans · Quarter-Final'],True))
print(ok,'of 19 passed');sys.exit(ok!=19)
