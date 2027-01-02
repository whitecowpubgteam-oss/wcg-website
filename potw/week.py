"""Pick WCG Players of the Week from real stat changes across all communities.
Usage (from repo root, site served on :8765):
  python3 tools/potw/week.py snap  YYYY-MM-DD          -> saves tools/potw/snapshots/YYYY-MM-DD.json (all players, all communities)
  python3 tools/potw/week.py pick  OLD.json NEW.json "16 – 22 Dec 2026" STYLE OUT.jpg [EXTRA.json]  -> writes tools/potw/last-spec.json and prints the table
  EXTRA.json = per-match player results read from that week's scorecards (mc/*.jpg, COBEG/PESBD), see extra-*.json
Points per player for the week (difference between two snapshots). Sources: club performance sheet (Player Performance Database),
  eFCOB, GKEC, ECOB, EFOB. Community gains are summed; the club sheet and the community sum are never added together (the bigger counts).
  3 per win · 1 per draw · 5 per MOTM award · 0.5 per goal (where the source counts goals).
Only players with at least 1 new match or MOTM count. Ties: more wins, then more goals. Max 10 (Romel, 2 Jan 2027), best first."""
import json,sys,os,subprocess
D=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(os.path.join(D,'..','..'))
def snap(date):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page()
        pg.route('**/*',lambda r:r.abort() if any(x in r.request.url for x in ['gstatic','googleapis','cloudinary','youtube','firebase','emailjs']) else r.continue_())
        pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(3000)
        data=pg.evaluate("""(()=>{const out={};(window.wcgSquadNames?wcgSquadNames():[]).forEach(n=>{let d;try{d=wcgPlayerBuild(n)}catch(e){}if(!d)return;
          out[n]={photo:(window.wcgPhoto?wcgPhoto(n):'')||'',mt:d.mt||0,mo:d.mo||{},ef:d.ef||null,
          gk:d.gk?{p:d.gk.p,w:d.gk.w,d:d.gk.d,l:d.gk.l,motm:d.gk.motm}:null,
          ec:d.ec?{p:d.ec.p,w:d.ec.w,motm:d.ec.motm}:null,
          eb:d.eb?{p:d.eb.p,w:d.eb.w,d:d.eb.d,l:d.eb.l,gf:d.eb.gf,motm:d.eb.motm}:null}});
          return out})()""")
        # Club performance sheet (Player Performance Database, RAW block in index.html): name|pts|win|p|w|d|l|gf|ga|new
        import re
        src=open(os.path.join(R,'index.html'),encoding='utf-8').read()
        m=re.search(r"const RAW=`(.*?)`",src,re.S);rows=[x.split('|') for x in (m.group(1).strip().split('\n') if m else []) if x.strip()]
        names=[r[0] for r in rows]
        mp=pg.evaluate("ns=>ns.map(n=>{let k=n,ph='';try{k=(window.wcgSqName&&wcgSqName(n))||n}catch(e){}try{ph=window.wcgPhoto?wcgPhoto(n):''}catch(e){}return [k,ph||'']})",names)
        for r,(k,ph) in zip(rows,mp):
            o=data.setdefault(k,{'photo':ph,'mt':0,'mo':{}})
            if not o.get('photo'):o['photo']=ph
            f=lambda i:float(r[i]) if i<len(r) and r[i] not in ('',None) else 0
            o['pp']={'p':int(f(3)),'w':int(f(4)),'d':int(f(5)),'gf':int(f(7)),'pts':f(1)}
        b.close()
    # players who left the club never appear (same list as window.WCG_LEFT in index.html)
    import unicodedata
    LEFT={'mahmudulislam','mahmudulislamneel','shofiqulislam','yasinmahmud','jahidulhossaindihan'}
    nk=lambda n:re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower())
    data={k:v for k,v in data.items() if nk(k) not in LEFT}
    os.makedirs(os.path.join(D,'snapshots'),exist_ok=True)
    f=os.path.join(D,'snapshots',date+'.json');json.dump(data,open(f,'w'),ensure_ascii=False,indent=0);print(len(data),'players ->',f)
def parts(d):
    """per-source (played, wins, draws, goals) + total MOTM"""
    s={}
    e=d.get('ef')
    if e:s['eFCOB']=(e[0] or 0,e[2] or 0,e[3] or 0,e[1] or 0)
    x=d.get('pp')
    if x:s['Club sheet']=(x.get('p') or 0,x.get('w') or 0,x.get('d') or 0,x.get('gf') or 0)
    for k,lab in (('gk','GKEC'),('eb','EFOB'),('ec','ECOB')):
        x=d.get(k)
        if x:s[lab]=(x.get('p') or 0,x.get('w') or 0,x.get('d') or 0,x.get('gf') or 0)
    mo=d.get('mo') or {}
    return s,sum(mo.get(k) or 0 for k in ('ef','gk','ec','eb'))   # only the four sources in every snapshot; COBEG, eKickHub and scorecard MOTMs come from the week's scorecards (extra), so nothing is counted twice
def pick(old,new,week,style,out,extra=None):
    O=json.load(open(old));N=json.load(open(new));rows=[]
    # extra: per-match results read from that week's scorecards (COBEG, PESBD...), not in any snapshot source.
    # [{"n":name as on the site,"w":1,"d":0,"l":0,"g":6,"motm":1,"src":"COBEG"}, ...] one item per match
    X={}
    for e in (json.load(open(extra)) if extra else []):
        k=e['n'];x=X.setdefault(k,[0,0,0,0,0,set(),0]);x[0]+=e.get('w',0)+e.get('d',0)+e.get('l',0);x[1]+=e.get('w',0);x[2]+=e.get('d',0);x[3]+=e.get('g',0);x[4]+=e.get('motm',0);x[6]+=e.get('l',0);x[5].add(e.get('src','scorecard'))
    for k in X:
        if k not in N:N[k]={'photo':X[k][5] and '' ,'mt':0,'mo':{}};O.setdefault(k,{})
    for n,d in N.items():
        a,ma=parts(d);b,mb=parts(O.get(n,{}))
        if n not in O:continue          # brand-new player: no baseline yet, start next week
        xs=X.get(n)
        tot={'sheet':[0,0,0,0],'comm':[0,0,0,0]};src=[]
        for k,(p,w,dr,g) in a.items():
            q=b.get(k,(p,w,dr,g)) if k in b else (p,w,dr,g)   # new source for a player = baseline, not gains
            dd=[max(0,x-y) for x,y in zip((p,w,dr,g),q)]
            if dd[0]:src.append(k)
            t=tot['sheet' if k=='Club sheet' else 'comm'];t[:]=[x+y for x,y in zip(t,dd)]
        # the club sheet may already include community matches: never add both, take the bigger one
        P,W,Dr,G=max(tot['sheet'],tot['comm'],key=lambda t:(3*t[1]+t[2]+0.5*t[3],t[0]))
        M=max(0,ma-mb);Ls=0
        if xs:Ls=xs[6]
        if xs:                          # scorecards are separate competitions: add them
            P+=xs[0];W+=xs[1];Dr+=xs[2];G+=xs[3];M+=xs[4];src+=sorted(xs[5])
        if P==0 and M==0:continue
        pts=3*W+Dr+5*M+0.5*G
        line=' · '.join(x for x in [f'{W}W' if W else '',f'{Dr}D' if Dr else '',f'{Ls}L' if Ls else '',f'{int(G)} goals' if G else '',f'{M} MOTM' if M else ''] if x) or f'{P} played'
        rows.append({'n':n,'ph':d.get('photo',''),'pts':int(pts) if pts==int(pts) else round(pts,1),'line':line,'played':P,'w':W,'g':G,'src':src,'_k':(pts,W,G)})
    rows.sort(key=lambda r:r['_k'],reverse=True)
    for r in rows:r.pop('_k')
    top=rows[:10]
    for r in top:print(f"{r['n']:<24}{r['pts']:>6}  {r['line']:<34}{','.join(r['src'])}")
    spec={'week':week,'style':style,'out':out,'players':top}
    json.dump(spec,open(os.path.join(D,'last-spec.json'),'w'),ensure_ascii=False,indent=1)
    if not top:print('NO PLAYERS this week: no new stats in any community. Do not make a poster.')
    return top
if __name__=='__main__':
    if sys.argv[1]=='snap':snap(sys.argv[2])
    else:pick(*sys.argv[2:8])
