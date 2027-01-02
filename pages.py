"""SEO pages (Step 3, 26 Dec 2026). Runs by itself before every commit that changes index.html (pre-commit hook) and in tools/health.py.
  python3 tools/pages.py            build everything
  python3 tools/pages.py --check    only test (one h1, titles, hreflang, JSON-LD, links, sitemap)
Makes: news/<story>.html for every poster in the News list (+ pictures in news/img/), news/results-<month>.html, news/index.html (all stories),
bn/index.html (Bangla page), Event data of the next matches + story links in index.html, sitemap.xml.
Story texts are kept in tools/pages/*.json, so a story stays online after its poster leaves the News list. See tools/pages/README.md."""
import re,json,os,sys,datetime as dt,html,threading,functools,http.server,unicodedata,glob
from PIL import Image,ImageFilter,ImageEnhance
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));os.chdir(R)
U='https://wcgefootball.com/';FB='https://www.facebook.com/wcgefootballclub';FG='https://www.facebook.com/share/g/1FwJCzRDLu/'
TODAY=dt.datetime.now(dt.timezone.utc).date().isoformat();BDAY=(dt.datetime.now(dt.timezone.utc)+dt.timedelta(hours=6)).date().isoformat()
E=lambda x:html.escape(str(x),quote=True);J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
MON='January February March April May June July August September October November December'.split();MBN='জানুয়ারি ফেব্রুয়ারি মার্চ এপ্রিল মে জুন জুলাই আগস্ট সেপ্টেম্বর অক্টোবর নভেম্বর ডিসেম্বর'.split()
BN=lambda x:str(x).translate(str.maketrans('0123456789','০১২৩৪৫৬৭৮৯'))
def day(s): # last "26 Dec 2026" / "26 December 2026" in a text
    m=re.findall(r'(\d{1,2}) ([A-Z][a-z]{2})[a-z]* (\d{4})',s);return f'{m[-1][2]}-{[x[:3] for x in MON].index(m[-1][1])+1:02d}-{int(m[-1][0]):02d}' if m else ''
nice=lambda d:f'{int(d[8:])} {MON[int(d[5:7])-1]} {d[:4]}';nbn=lambda d:f'{BN(int(d[8:]))} {MBN[int(d[5:7])-1]} {BN(d[:4])}'
def slugify(t):
    t=unicodedata.normalize('NFKD',re.sub('[–—]','-',t)).encode('ascii','ignore').decode().lower();return re.sub(r'[^a-z0-9]+','-',t).strip('-')[:70].strip('-')
pl=lambda n,w:f'{n} {w}'+('' if n==1 else 's')
short=lambda t:'WCG' if re.fullmatch(r'WCG eFootball Club',str(t),re.I) else str(t)
# ---------- read the home page like a visitor
def read():
    from playwright.sync_api import sync_playwright
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a):pass
    sv=http.server.ThreadingHTTPServer(('localhost',0),functools.partial(H,directory=R));threading.Thread(target=sv.serve_forever,daemon=True).start();B=f'http://localhost:{sv.server_port}/'
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page();g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort());g.goto(B,wait_until='domcontentloaded');g.wait_for_function('window.wcgFixtures&&window.CBALL&&window.CB_ALL&&window.RS_ALL',timeout=30000)
        D=g.evaluate("""()=>({FX:wcgFixtures().map(x=>({c:x.c,t:x.t,h:x.h,a:x.a,comp:x.comp,timed:x.timed,day:x.day})),HOW:window.NHOW||{},MILEP:MILEP,CB:CBALL,POTW:POTWP,RANK:RANKP,STAR:STARP,RS:RS_ALL,CBR:CB_ALL,
          GK:{res:GK.res,club:GK.club},EC:{res:EC.res,club:EC.club},EB:{res:EB.res,club:EB.club},PB:{res:PB.res.map(r=>r.slice(0,6)),club:PB.club},EK:{res:EK.res||[],club:EK.club||null},CBC:window.CBCLUB,MC:MC,members:(document.getElementById('clubN')||{}).textContent,ef:[...document.querySelectorAll('.club4 b')].map(e=>e.textContent)})""")
        b.close()
    sv.shutdown();return D
S=open('index.html',encoding='utf-8').read();N=json.loads(re.search(r'^const N=(\[.*?\]);$',S,re.M).group(1))
# ---------- look
FONT=lambda pre:re.search(r'<style id="fonts">(.*?)</style>',S,re.S)[1].replace('url(/fonts/',f'url({pre}fonts/')
CSS=''':root{--red:#d71920;--ink:#1b1d21;--soft:#5c6068;--line:#e3e3df}*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}body{margin:0;background:#f7f6f3;color:var(--ink);font:17px/1.6 Inter,system-ui,"Hind Siliguri","Noto Sans Bengali",sans-serif}
a{color:#b3121a}.w{max-width:820px;margin:0 auto;padding:0 18px}h1,h2,h3{font-family:"Barlow Condensed",Impact,"Hind Siliguri","Noto Sans Bengali",sans-serif;font-weight:800;line-height:1.1}
:lang(bn){font-family:"Hind Siliguri","Noto Sans Bengali",Inter,sans-serif}:lang(bn) h1,:lang(bn) h2,h1:lang(bn),h2:lang(bn){line-height:1.35;font-weight:700}
header{background:#1b1d21;border-bottom:4px solid var(--red)}header .w{display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:64px}header a{color:#fff;text-decoration:none;font-size:15px;font-weight:600;padding:10px 0}
header .b{font:800 22px "Barlow Condensed",Impact,sans-serif;display:flex;align-items:center;gap:9px;white-space:nowrap}header .b em{font-style:normal;color:#ff4a50}header nav{display:flex;gap:18px}
.crumb{font-size:14px;color:var(--soft);padding:14px 0 0}.crumb a{color:var(--soft);display:inline-block;padding:5px 0}.kick{display:inline-block;background:var(--red);color:#fff;font:700 12px Inter,sans-serif;letter-spacing:.04em;border-radius:999px;padding:5px 12px;margin-top:10px}
h1{font-size:clamp(31px,6.4vw,46px);margin:12px 0 6px}h2{font-size:27px;margin:34px 0 10px;padding-left:12px;border-left:4px solid var(--red)}time{color:var(--soft);font-size:14px}p{margin:12px 0}
.hero{display:block;width:100%;max-width:560px;height:auto;border-radius:16px;margin:18px auto;background:#e9e7e1}.cap{font-size:14px;color:var(--soft);text-align:center;margin:-8px 0 8px}
.tb{overflow-x:auto;background:#fff;border:1px solid var(--line);border-radius:14px}table{border-collapse:collapse;width:100%;font-size:15px}th,td{text-align:left;padding:10px 12px;border-top:1px solid var(--line);vertical-align:top}thead th{border:0;font-size:13px;color:var(--soft);white-space:nowrap}td b{white-space:nowrap}
.card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:13px 16px;margin:10px 0}.card b{color:#b3121a}.card small{color:var(--soft);font-size:14px}.res{display:flex;gap:12px;align-items:flex-start}.res i{flex:none;width:28px;height:28px;border-radius:8px;display:grid;place-items:center;font:700 14px Inter,sans-serif;color:#fff;background:#7a808a}.res i.w1{background:#17803d}.res i.l1{background:#b3121a}
.bnb{background:#1b1d21;color:#e8e8e6;border-radius:16px;padding:6px 20px 14px;margin:34px 0}.bnb h2{color:#fff;margin-top:14px;font-size:23px}
.btn{display:inline-block;background:var(--red);color:#fff;text-decoration:none;font:700 16px Inter,"Noto Sans Bengali",sans-serif;border-radius:999px;padding:13px 21px;margin:8px 8px 0 0}.btn.o{background:#fff;color:#1b1d21;box-shadow:inset 0 0 0 2px #1b1d21}
.li{display:grid;grid-template-columns:92px minmax(0,1fr);gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px;margin:10px 0;color:inherit;text-decoration:none}.li img{width:92px;height:92px;object-fit:cover;object-position:50% 0;border-radius:10px;background:#e9e7e1}.li b{display:block;font-size:17px;line-height:1.3}.li small{color:var(--soft);font-size:14px}
.st{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:18px 0}.st div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 6px;text-align:center;font-size:13px;color:var(--soft)}.st b{display:block;font:800 28px/1.1 "Barlow Condensed",Impact,sans-serif;color:var(--ink)}
footer{background:#1b1d21;color:#b9bdc4;font-size:14px;margin-top:40px;padding:20px 0 26px}footer a{color:#fff;display:inline-block;padding:6px 14px 6px 0}
@media(max-width:560px){.st{grid-template-columns:repeat(2,minmax(0,1fr))}header nav{gap:13px}th,td{padding:9px 5px}th:first-child,td:first-child{padding-left:10px}table{font-size:14px;line-height:1.4}td b,thead th{white-space:normal}thead th{font-size:12px}}'''
ICON=lambda p:f'<link rel="icon" href="{p}favicon.ico?v=4" sizes="any"><link rel="icon" type="image/png" sizes="48x48" href="{p}favicon-48.png?v=4"><link rel="apple-touch-icon" href="{p}apple-touch-icon.png">'
ORG={'@type':'SportsTeam','@id':U+'#team','name':'WCG eFootball Club','url':U,'logo':{'@type':'ImageObject','url':U+'logo.png'}}
def page(path,title,desc,body,kind='article',img='og.jpg?v=2',size=(1200,630),alt='WCG eFootball Club',lang='en',ld=(),pre='../',head='',robots=''):
    url=U+path.replace('index.html','');og=f'<meta property="og:type" content="{kind}"><meta property="og:site_name" content="WCG eFootball Club"><meta property="og:locale" content="{"bn_BD" if lang=="bn" else "en_GB"}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{U}{img}"><meta property="og:image:width" content="{size[0]}"><meta property="og:image:height" content="{size[1]}"><meta property="og:image:alt" content="{E(alt)}"><meta name="twitter:card" content="summary_large_image">'
    nav=f'<a href="{pre}" hreflang="en" lang="en">English</a><a href="{pre}news/">খবর</a>' if lang=='bn' else f'<a href="{pre}news/">All news</a><a href="{pre}bn/" lang="bn" hreflang="bn">বাংলা</a>'
    foot=(f'<a href="{pre}">wcgefootball.com</a><a href="{pre}news/">{"সব খবর" if lang=="bn" else "All news"}</a>'+(f'<a href="{pre}" hreflang="en">English</a>' if lang=='bn' else f'<a href="{pre}bn/" lang="bn" hreflang="bn">বাংলা</a>')+f'<a href="{FB}">Facebook Page</a><a href="{FG}">Facebook group</a><a href="{pre}privacy.html">Privacy policy</a><br>© {TODAY[:4]} WCG eFootball Club, Dhaka, Bangladesh. eFootball is a trademark of KONAMI; this is an unofficial fan club.')
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)} | WCG eFootball Club</title>
<meta name="description" content="{E(desc)}">{robots}
<link rel="canonical" href="{url}">{head}{ICON(pre)}<meta name="theme-color" content="#1b1d21">
{og}
<link rel="preload" as="font" type="font/woff2" href="{pre}fonts/barlow-800.woff2" crossorigin><link rel="preload" as="font" type="font/woff2" href="{pre}fonts/inter.woff2" crossorigin>
{"".join('<script type="application/ld+json">'+J(x)+'</script>' for x in ld)}
<style>{FONT(pre)}
{CSS}</style></head><body>
<header><div class="w"><a class="b" lang="en" href="{pre}"><img src="{pre}wmark.png" alt="" width="29" height="38"><span>WCG <em>eFootball Club</em></span></a><nav>{nav}</nav></div></header>
<main class="w">{body}</main>
<footer><div class="w">{foot}</div></footer>
</body></html>
'''
sys.path.insert(0,os.path.join(R,'tools'));from dress import dress
def put(f,t):
    if f.endswith('.html') and f!='index.html':t=dress(t)
    os.makedirs(os.path.dirname(f) or '.',exist_ok=True)
    if not os.path.exists(f) or open(f,encoding='utf-8').read()!=t:open(f,'w',encoding='utf-8').write(t);print('  wrote',f)
NM={'Fa Him':'FaHim','Mahbubur Rahmn':'Mahbubur Rahman'}
def table(h,rows):
    rows=[[NM.get(c,c) for c in r] for r in rows];return '<div class="tb"><table><thead><tr>'+''.join(f'<th scope="col">{E(x)}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{"<b>" if i==hb else ""}{E(c)}{"</b>" if i==hb else ""}</td>' for hb in [1 if h[0]=='#' else 0] for i,c in enumerate(r))+'</tr>' for r in rows)+'</tbody></table></div>'
qa=lambda L:''.join(f'<div class="card"><b>{E(q)}</b><br>{E(a)}</div>' for q,a in L)
cut=lambda t,n=157:t if len(t)<=n else t[:n-1].rsplit(' ',1)[0].rstrip(' ,.;:·')+'…'
# ---------- one builder per kind of poster: returns slug,title,desc,intro,sections[(heading,html)],bn(title,[text])
SHN={'Al Vèè':'Alvee','Md Yousuf Howlader':'Yousuf Howlader','Md Wahidur Zzaman':'Wahidur Zzaman','Abdullah AL Rafi':'Abdullah Rafi','Md Nipu Sheikh':'Nipu Sheikh','Rakin Ahmed Zyan':'Rakin Zyan','Nizamul Islam Ramim':'Nizamul Ramim','Fa Him':'FaHim'}
def ranks(alt):return re.findall(r'(?:: |, )([^,:#]+?) #(\d+)',alt)
def story(n,D):
    src,alt,date,tag,t,p=n;f=src.split('?')[0];b=re.sub(r'\.\w+$','',f);d=day(date) or (re.search(r'\d{4}-\d\d-\d\d',f) or [''])[0];m=re.search(r'(\d{4})-(\d\d)',f);my=f'{MON[int(m[2])-1]} {m[1]}' if m else '';mb=f'{MBN[int(m[2])-1]} {BN(m[1])}' if m else ''
    o=dict(src=src,alt=alt,kick=tag,when=date,date=d,title=t,desc=p,intro=[p],sec=[],bn=[t,[]],slug='')
    if f.startswith('records/'):
        h=D['HOW'].get(f,{'en':[],'bn':[]});g=re.findall(r'(?:: |, )([^,:]+?) (most|best|top|number)([^,]*?) ([\d.]+%?)(?=,|$)',alt)
        o.update(slug='record-holders-'+slugify(my),title=(lambda w:f'WCG Record Holders, {my}: {w[1]} leads with {w[2]} wins' if w else f'WCG Record Holders, {my}')(re.match(r'(.+?) has the most wins \((\d+)\)',p)),intro=[p,'Every number is a real, official result from the communities WCG plays in. This is how each record was calculated.'],sec=[['How we calculated each record',qa(h['en'])]] if h['en'] else [],
          bn=[f'WCG রেকর্ড হোল্ডারস, {mb}',[f'{a}: {c}' for a,c in h['bn'][:6]]])
    elif f.startswith('community/'):
        c=tag;L=ranks(alt);ws=re.search(r'(\d+) wins in (\d+) matches',p);last=json.load(open('tools/community/last.json')) if os.path.exists('tools/community/last.json') else {}
        X={x[0]:x[2] for x in last.get('top',[])} if last.get('comm')==c else {}
        rows=[[('#'+r),nm]+([X[nm]] if X.get(nm) else []) for nm,r in L] or [[str(i+1),x] for i,x in enumerate(re.sub(r'^.*?: ','',alt).split(', '))]
        lead=L[0] if L else None
        o.update(slug=slugify(f'{c} top players {nice(d)}'),title=f'WCG on {c}: '+(f'{lead[0]} is ranked #{lead[1]}' if lead else t),intro=[p,f'These are the seven WCG players shown on our {c} poster of {nice(d)}, with their place in the {c} player ranking on that day.'],sec=[[f'WCG players in the {c} ranking, {nice(d)}',table(['#','Player']+(['Points'] if X else []),rows)]] if L else [],
          bn=[f'{c}-এ WCG: '+(f'{lead[0]} এখন #{BN(lead[1])}' if lead else 'সেরা খেলোয়াড়রা'),([f'{nbn(d)} তারিখের {c} প্লেয়ার র‍্যাঙ্কিংয়ে WCG-র সেরা অবস্থান {lead[0]}-এর, #{BN(lead[1])}।'+(f' তিনি {BN(ws[2])} ম্যাচে {BN(ws[1])}টি জয় পেয়েছেন।' if ws else ''),'পোস্টারে আরও আছেন: '+', '.join(f'{a} (#{BN(r)})' for a,r in L[1:])+'।'] if lead else [])])
    elif f.startswith('bestxi/'):
        A={x['n']:x for x in json.load(open('tools/bestxi/now.json' if os.path.exists('tools/bestxi/now.json') else 'tools/bestxi/last.json'))};inv={SHN.get(k,k):k for k in A}
        xi,su=[[y.strip() for y in x.split(',')] for x in re.search(r': (.*?)\. Subs: (.*)$',alt).groups()]
        row=lambda i,q:[str(i),q]+((lambda z:[z['w'],f"{z['w']/z['p']*100:.0f}%",z['mt'],f"{z['s']:.1f}"])(A[inv[q]]) if q in inv else ['','','',''])
        H=['#','Player','Wins','Won','MOTM','Points'];xi.sort(key=lambda q:-(A[inv[q]]['s'] if q in inv else 0))
        o.update(slug='best-xi-'+slugify(my),title=f'WCG Best XI, {my}: {xi[0]} is captain',intro=[p],sec=[['The first eleven',table(H,[row(i+1,q) for i,q in enumerate(xi)])],['On the bench',table(H,[row(i+12,q) for i,q in enumerate(su)])],['How the points work',qa([('Win rate: up to 50 points','A draw counts as half a win, and a few lucky matches are not enough.'),('Wins: up to 25 points','The more official wins, the more points.'),('Man of the Match awards: up to 15 points','Every MOTM award from every community counts.'),('Communities: up to 10 points','Playing in all six communities gives the full 10. At least 5 matches are needed in each.'),('Which matches count?','COBEG, ECOB, EFOB and eKickHub: all time. eFCOB: season 2025/26. GKEC: 2026. PESBD and TTSBD are not counted, because full player numbers cannot be read there.')])]],
          bn=[f'WCG সেরা একাদশ, {mb}',[f'ছয়টি কমিউনিটির (COBEG, eFCOB, GKEC, ECOB, EFOB, eKickHub) মোট পরিসংখ্যান মিলিয়ে আমাদের সেরা দল। অধিনায়ক {xi[0]}।','একাদশ: '+', '.join(xi)+'।','বেঞ্চ: '+', '.join(su)+'।','১০০ পয়েন্টের হিসাব: জয়ের হার ৫০, জয় ২৫, ম্যান অব দ্য ম্যাচ ১৫, কমিউনিটির সংখ্যা ১০।']])
    elif f.startswith('allstars/'):
        L=re.findall(r'(?:: |, )([^,:(]+?) (\d+–\d+) \(([^)]+)\)',alt);sp=[json.load(open(x)) for x in glob.glob('tools/allstars/spec-*.json')];sp=[x for x in sp if x.get('out')==f]
        rows=[[x[0],x[1],x[2],f'{x[3]} ({x[4]})',x[5]] for x in sp[0]['players']] if sp else [[c,a,s,'',''] for a,s,c in L]
        o.update(slug='one-club-stars-'+slugify(nice(day(sp[0]['date']) if sp else d)),title=f'One club, {["zero","one","two","three","four","five","six","seven","eight"][len(rows)]} stars: '+(rows[0][1]+' wins '+rows[0][2]),intro=[p],sec=[['The star of each community',table(['Community','WCG player','Score','Opponent','Date'],rows)]],
          bn=[f'এক ক্লাব, {BN(len(rows))} তারকা',['প্রতিটি কমিউনিটি থেকে WCG-র একজন করে তারকা: '+', '.join(f'{r[1]} ({r[0]}, {BN(r[2])})' for r in rows)+'।']])
        if sp:o['date']=day(sp[0]['date'])
    elif f.startswith('signings/'): # new player posters, tools/signings/add.py (1 Jan 2027)
        L=re.sub(r'^.*?: ','',alt).split(', ');im=lambda q:f'<a href="../signings/{slugify(q)}.jpg"><img src="../signings/{slugify(q)}-640.webp" alt="{E(q)} signs for WCG eFootball Club" width="640" height="800" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px;margin:6px 0 4px"></a>'
        o.update(slug='new-signings-'+slugify(nice(d)),title=f'{t}: {", ".join(L[:2])} and more',intro=[p],sec=[[q,im(q)+'<p>Tap the poster to open it in full size, then press and hold to save it.</p>'] for q in L],
          bn=['WCG-তে নতুন খেলোয়াড়',[f'{nbn(d)}: WCG eFootball Club-এ যোগ দিলেন {BN(len(L))} জন নতুন খেলোয়াড়।','নতুন খেলোয়াড়: '+', '.join(L)+'। সবাইকে স্বাগতম!']])
    elif f.startswith('milestones/'):
        W={r[0]:r for r in D['CB']};lv=sorted({x[1] for x in D['MILEP']},reverse=True);nm=lambda q:q
        sec=[[f'{l} wins club',table(['Player','Wins','Matches','Goals','Win rate'],[[x[0],W[x[0]][3],W[x[0]][2],W[x[0]][4],W[x[0]][5]] for x in sorted([y for y in D['MILEP'] if y[1]==l and y[0] in W],key=lambda y:-W[y[0]][3])])] for l in lv];k=len(D['MILEP']);top=max((W[x[0]] for x in D['MILEP'] if x[0] in W),key=lambda r:r[3])
        dd=(re.search(r'\d{4}-\d\d-\d\d',f) or [d])[0]
        o.update(slug='win-milestones-'+slugify(my),date=dd,when=nice(dd),title=f'WCG win milestones: {k} players with 50 to {lv[0]} wins on COBEG',intro=[p,f'All numbers are official all-time COBEG totals on {nice(dd)}.'],sec=sec,
          bn=[f'WCG জয়ের মাইলফলক: {BN(k)} জন খেলোয়াড়',[f'COBEG-এ সর্বকালের হিসাবে ৫০ বা তার বেশি জয় পাওয়া {BN(k)} জন WCG খেলোয়াড়ের নিজস্ব মাইলফলক পোস্টার আছে। সবার উপরে {top[0]}, {BN(top[3])} জয়।','আপনার প্রোফাইল খুলে নিজের পোস্টার দেখুন ও ডাউনলোড করুন। পোস্টার নেই? জার্সি পরা একটি পরিষ্কার ছবি WCG-কে পাঠান।']])
    elif f.startswith('bigwins/'):
        L=re.findall(r'(?:: |, )([^,:]+?) (\d+)–(\d+)(?=,|$)',alt);k=lambda q:re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',q).lower());rows=[]
        for a,g1,g2 in L:
            h=[m for m in D['MC'] if len(m)>6 and any((k(x[0])==k(a) or k(x[0]).endswith(k(a)) and len(k(a))>8) and x[1]==int(g1) and x[2]==int(g2) for x in (m[6] or []))]
            q=re.sub(r'^.*?\d+–\d+ ','',h[0][3]) if h and re.match(r'WCG',h[0][3]) else re.sub(r' \d+–\d+.*$','',h[0][3]) if h else '';rows.append([a,f'{g1}–{g2}',q,h[0][2] if h else ''])
        o.update(slug='big-wins-'+slugify(nice(m and re.search(r'\d{4}-\d\d-\d\d',f)[0])),title=f'WCG Big Wins, {date}: {L[0][0]} wins {L[0][1]}–{L[0][2]}',intro=[p,'Big Wins shows the biggest individual wins of WCG players in one week, taken from the official match scorecards. Goal difference comes first, then goals scored.'],sec=[['The biggest wins',table(['Player','Score','Against','Community'],rows)]],
          bn=['WCG বিগ উইনস: সপ্তাহের বড় জয়',[f'সপ্তাহের সবচেয়ে বড় জয় {L[0][0]}-এর, {BN(L[0][1])}–{BN(L[0][2])}।','পোস্টারে আরও আছেন: '+', '.join(f'{a} ({BN(x)}–{BN(y)})' for a,x,y in L[1:])+'।']])
    elif f.startswith('potw/'):
        L=[x for x in D['POTW'] if x[1]==date] or [x for x in D['POTW'] if x[1]==D['POTW'][0][1]]
        o.update(slug='players-of-the-week-'+slugify(nice(d)),title=f'WCG Players of the Week, {date}: {L[0][0]} is number 1',intro=[p,'Players of the Week uses only real matches of that week, from every community where the player scores could be read.'],sec=[['The ranking of the week',table(['#','Player','Points','Matches, goals and awards'],[[x[2],x[0],f'{x[3]:g}',x[4]] for x in L])]],
          bn=[f'WCG সপ্তাহের সেরা খেলোয়াড়: {L[0][0]}',[f'{L[0][0]} {BN(f"{L[0][3]:g}")} পয়েন্ট নিয়ে সপ্তাহের সেরা।','আরও আছেন: '+', '.join(x[0] for x in L[1:])+'।']])
    elif 'rank' in f.split('/')[-1]:
        L=D['RANK'];per=L[0][1]
        o.update(slug='club-rank-'+slugify(per.replace(' to ',' ')),title=f'WCG Club Rank, {per}: {L[0][0]} is number 1',intro=[p,'WCG Club Rank follows the club\'s own Player Performance Database. It counts the club matches of the period.'],sec=[[f'Top {len(L)} of {L[0][3]} players',table(['#','Player','Points'],[[x[2],x[0],f'{x[4]:.2f}'] for x in L])]],
          bn=[f'WCG ক্লাব র‍্যাঙ্ক: {L[0][0]} এক নম্বরে',[f'{BN(L[0][3])} জন খেলোয়াড়ের মধ্যে {L[0][0]} {BN(f"{L[0][4]:.2f}")} পয়েন্ট নিয়ে প্রথম।','সেরা আট: '+', '.join(x[0] for x in L)+'।']])
    elif 'stars' in f.split('/')[-1]:
        L=[x for x in D['STAR'] if x[1]==D['STAR'][0][1]];per=t.replace('Stars of ','')+('' if re.search(r'\d{4}',t) else ' '+(d or TODAY)[:4])
        o.update(slug='stars-of-'+slugify(per),title=f'WCG Stars of {per}: '+', '.join(x[0].replace('Fa Him','FaHim') for x in L[:2])+' and more',intro=[p],sec=[['The stars and why they were chosen',table(['Player','Award'],[[x[0].replace('Fa Him','FaHim'),x[2]] for x in L])]],
          bn=['WCG তারকা খেলোয়াড়',[f'{per}-এর তারকারা: '+', '.join(x[0].replace('Fa Him','FaHim') for x in L)+'।']])
    elif f.startswith('events/club-anniversary'):
        o.update(slug='wcg-club-anniversary-2027',title='WCG Club Anniversary starts on 1 February 2027',sec=[['What we know now',qa([('When does it start?','1 February 2027, 12:00 AM Bangladesh time.'),('How many coins?','That is still a surprise. The number will be shown here and on our home page.'),('How can I follow it?','Open wcgefootball.com to see the live countdown. Tap "Remind me" to save the date in your phone calendar.')])]],
          bn=['WCG ক্লাব বর্ষপূর্তি শুরু ১ ফেব্রুয়ারি ২০২৭',['আরও একটি উদযাপন, এ বছর আবারও ...K??? কয়েন। ইভেন্ট শুরু ১ ফেব্রুয়ারি ২০২৭, বাংলাদেশ সময় রাত ১২টায়।','কত কয়েন, সেটা এখনও চমক। wcgefootball.com-এ লাইভ কাউন্টডাউন দেখুন।']])
    elif 'reminders-vote' in f:
        o.update(slug='match-reminders-and-fan-vote',title='WCG match reminders in your phone calendar and the fans\' MOTM vote',sec=[['How to get match reminders',qa([('1. Open wcgefootball.com','Go to Matches and tap "Never miss a WCG match".'),('2. Choose your communities','All of them, or only the ones you play in.'),('3. Add them to your phone calendar','You get an alert one hour before kick-off when the time is known. New matches are added by themselves.')])],['How the fans\' Man of the Match vote works',qa([('1. Open a scorecard in the Match Centre','Tap "Fans\' MOTM vote".'),('2. Log in','Only approved WCG members can vote, one vote for each match.'),('3. See the result','The vote closes three days after the match.')])]],
          bn=['ম্যাচ রিমাইন্ডার ও ফ্যানদের MOTM ভোট',['WCG-র সব ম্যাচ এখন আপনার ফোনের ক্যালেন্ডারে: Matches → Never miss a WCG match। সময় জানা থাকলে ম্যাচের ১ ঘণ্টা আগে অ্যালার্ট আসে।','Match Centre-এর যেকোনো স্কোরকার্ডে ফ্যানদের ম্যান অব দ্য ম্যাচ ভোট দিন। শুধু অনুমোদিত সদস্যরা ভোট দিতে পারেন, প্রতি ম্যাচে একটি।']])
    elif re.fullmatch(r'WCG \d+ Wins Club',t): # Wins Club series (27 Dec 2026)
        h=D['HOW'].get(f,{'en':[]});k=re.search(r'\d+',t)[0];rows=re.findall(r'(?:: |, )([^,:]+?) (\d+) wins',alt)
        o.update(slug=f'{k}-wins-club-'+slugify(nice(d)),title=f'WCG {k} Wins Club: {len(rows)} player{"s" if len(rows)>1 else ""} with {k} to {int(k)+49} wins',sec=[[f'Players in the {k} Wins Club, {nice(d)}',table(['#','Player','Wins'],[[i+1,x[0],x[1]] for i,x in enumerate(rows)])]]+([['How we counted',qa(h['en'])]] if h['en'] else []),
          bn=[f'WCG {BN(k)} Wins Club: {BN(len(rows))} জন খেলোয়াড়',[f'{BN(k)} থেকে {BN(int(k)+49)} জয় আছে এমন WCG খেলোয়াড়: '+', '.join(f'{x[0]} ({BN(x[1])})' for x in rows)+'।','ছয়টি কমিউনিটির অফিসিয়াল জয় একসঙ্গে যোগ করা হয়েছে।']])
    else: # a player's milestone card or anything new
        w=re.search(r'^(.*?) reaches (\d+) wins',t);a=re.search(r'(\d+) played, (\d+) wins, (\d+) goals, all-time rank #(\d+)',alt)
        o['slug']=slugify(t+('' if re.search(r'\d{4}',t) else ' '+(d or TODAY)[:4]) if not w else t)
        if w:o['title']=f'{w[1]} reaches {w[2]} wins on COBEG';o['bn']=[f'{w[1]}: COBEG-এ {BN(w[2])} জয়',[f'{BN(a[1])} ম্যাচে {BN(a[2])} জয় ও {BN(a[3])} গোল, সর্বকালের র‍্যাঙ্ক #{BN(a[4])}। অভিনন্দন!'] if a else []]
        if a:o['sec']=[['All-time numbers on COBEG',table(['Matches','Wins','Goals','All-time rank'],[[a[1],a[2],a[3],'#'+a[4]]])]]
    o['desc']=cut(o['desc'] if len(o['desc'])>70 else o['desc']+' '+o['title']);o['date']=o['date'] or TODAY;return o
OLD=[dict(slug='anniversary-2026',title='WhiteCow Gaming anniversary: 70,000+ eFootball coins for club players',date='2026-12-01',mod='2026-12-31',thumb='news-anniversary.jpg',kick='Anniversary',bn=['WhiteCow Gaming বার্ষিকী: ৭০,০০০+ eFootball কয়েন',[]]),
     dict(slug='player-milestones-2026',title='Md. Raju passes 300 wins as WCG players hit new milestones',date='2026-11-21',mod='2026-12-26',thumb='a/5.jpg',kick='Milestones',bn=['WCG খেলোয়াড়দের মাইলফলক ২০২৬',[]])]
def art(o,url,imgs,mod):
    return [{'@context':'https://schema.org','@type':'NewsArticle','headline':cut(o['title'],110),'description':o['desc'],'image':imgs,'datePublished':o['date'],'dateModified':mod,'inLanguage':'en','author':{'@type':'Organization','name':'WCG eFootball Club','url':U},'publisher':ORG,'about':{'@id':U+'#team'},'mainEntityOfPage':url},
      {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':U},{'@type':'ListItem','position':2,'name':'News','item':U+'news/'},{'@type':'ListItem','position':3,'name':o['title'],'item':url}]}]
crumb=lambda t:f'<nav class="crumb" aria-label="You are here"><a href="../">Home</a> › <a href="./">News</a> › {E(t)}</nav>'
def pics(slug,src): # page picture (900 and 480 wide), list picture and a 1200x630 share picture
    os.makedirs('news/img',exist_ok=True);f=src.split('?')[0];im=Image.open(f).convert('RGB');W,H=im.size;key=f'{src}|{os.path.getsize(f)}'
    P=STORE['pics'].get(slug)
    if P!=key or not all(os.path.exists(f'news/img/{slug}{x}') for x in('.webp','-480.webp','-s.webp','-og.jpg')):
        for w,x in((900,''),(480,'-480')):
            w=min(w,W);im.resize((w,round(H*w/W)),Image.LANCZOS).save(f'news/img/{slug}{x}.webp',quality=82,method=6)
        s=im.crop((0,0,W,min(W,H)));s.thumbnail((190,190),Image.LANCZOS);s.save(f'news/img/{slug}-s.webp',quality=78,method=6)
        bg=im.resize((1200,round(H*1200/W)),Image.BILINEAR);y=max(0,(bg.height-630)//3);bg=bg.crop((0,y,1200,y+630)) if bg.height>=630 else bg.resize((1200,630));bg=ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(28))).enhance(.45)
        z=min(630/H,1200/W);a=im.resize((round(W*z),round(H*z)),Image.LANCZOS);bg.paste(a,((1200-a.width)//2,(630-a.height)//2));bg.save(f'news/img/{slug}-og.jpg',quality=84);STORE['pics'][slug]=key
    return W,H
STF='tools/pages/stories.json';STORE=json.load(open(STF,encoding='utf-8')) if os.path.exists(STF) else {'pics':{},'st':{},'res':{},'mod':{}}
def modified(k,sig): # date of the last real change of a page
    m=STORE['mod'].get(k)
    if not m or m[0]!=sig:m=STORE['mod'][k]=[sig,TODAY]
    return m[1]
sig=lambda x:__import__('hashlib').sha1(json.dumps(x,ensure_ascii=False,sort_keys=True).encode()).hexdigest()[:12]
li=lambda s,pre='':f'<a class="li" href="{pre}{s["slug"]}.html"><img src="{pre}img/{s["slug"]}-s.webp" alt="" width="92" height="92" loading="lazy" decoding="async"><span><b>{E(s["title"])}</b><small>{E(s["kick"])} · {nice(s.get("show",s["date"]))}</small></span></a>'
def build():
    global S
    D=read();NPG={};left=re.compile(r'Mahmudul Islam|Shofiqul Islam|Yasin Mahmud|Jahidul Hossain Dihan')
    for n in N:
        if re.fullmatch(r'Event (live|ended)|Rewards',n[3]) or n[0].split('?')[0] in('news-anniversary.jpg','news-rewards.jpg'):NPG[n[0].split('?')[0]]='news/anniversary-2026.html';continue
        q=sig(n)+('' if '--force' not in sys.argv else TODAY);old=next((s for s in STORE['st'].values() if s['q']==sig(n)),None)
        if old and '--force' not in sys.argv:o=old
        else:
            try:o=story(n,D)
            except Exception as e:print('  !! simple page for',n[0],repr(e)[:160]);o=dict(src=n[0],alt=n[1],kick=n[3],when=n[2],date=day(n[2]) or TODAY,title=n[4],desc=cut(n[5]),intro=[n[5]],sec=[],bn=[n[4],[]],slug=slugify(n[4]+' '+(day(n[2]) or TODAY)))
            o['q']=sig(n);prev=STORE['st'].get(o['slug'])
            if prev:o['date']=min(o['date'],prev['date'])
            o['date']=min(o['date'],TODAY);STORE['st'][o['slug']]=o
        NPG[n[0].split('?')[0]]=f'news/{o["slug"]}.html'
    ST=sorted(STORE['st'].values(),key=lambda s:(s['date'],s['slug']),reverse=True)
    # results of the month: every community, kept in the store so nothing is lost when a list on the home page gets shorter
    def add(c,d,comp,h,hs,as_,a):
        if not d or d<'2026-12-01':return
        h,a=short(h),short(a);STORE['res'].setdefault(d[:7],{})['|'.join([c,d,slugify(h),slugify(a),slugify(comp)[:18]])]=[c,d,comp,h,hs,as_,a]
    for r in D['RS']:add('eFCOB',day(r[1]),r[0],*r[2:6])
    for r in D['CBR']:add('COBEG',day(r[1]),r[0]+' · '+re.sub(r' · \d.*$','',r[1]),*r[2:6])
    for d in STORE['res'].values():
        for q in [q for q in d if q.startswith('eKickHub|')]:del d[q]   # from the match list below, not from the scorecards
    for c in('GK','EC','EB','PB','EK'):
        for r in D[c]['res']:add({'EK':'eKickHub','GK':'GKEC','EC':'ECOB','EB':'EFOB','PB':'PESBD'}[c],r[0],r[5],*r[1:5])
    for m in D['MC']:
        x=re.match(r'(.*?) (\d+)–(\d+) (.*)$',m[3])
        if m[1]=='score' and m[2]=='TTSBD' and x:add(m[2],day(m[4]),re.sub(r' · \d{1,2} \w+ \d{4}.*$','',m[4]),x[1],int(x[2]),int(x[3]),x[4])
    fx=[x for x in D['FX'] if x['day'] and x['day']>=BDAY];cur=BDAY[:7];MP=[]
    fxrow=lambda x,bn=0:(lambda T:f'<div class="card" data-d="{x["day"]}"><b>{E(x["h"])} vs {E(x["a"])}</b><br><small>{E(x["c"])} · {E(x["comp"])}<br>{T}</small></div>')((nbn(x['day'])+(', '+BN(x['t'][11:16])+' (বাংলাদেশ সময়)' if x['timed'] else ', সময় এখনো ঠিক হয়নি')) if bn else nice(x['day'])+(', '+x['t'][11:16]+' Bangladesh time' if x['timed'] else ', time not set yet'))
    HIDE='<script>/* a match that is over is never shown as "next" */(function(){var t=new Date(Date.now()+216e5).toISOString().slice(0,10);document.querySelectorAll("[data-d]").forEach(function(e){if(e.dataset.d<t)e.remove()})})()</script>'
    def wdl(r):
        us=4 if re.match(r'WCG',r[3],re.I) else 5;a,b=r[us],r[9-us];return 'W' if a=='W/O' else 'L' if b=='W/O' else 'W' if a>b else 'L' if a<b else 'D'
    def rrow(r,bn=0):
        k=wdl(r);wo='W/O' in(r[4],r[5]);s=f'{E(r[3])} {r[4]}–{r[5]} {E(r[6])}' if not wo else (f'{E(r[3] if r[4]=="W/O" else r[6])} beat {E(r[6] if r[4]=="W/O" else r[3])} by walkover' if not bn else f'{E(r[3])} বনাম {E(r[6])}: ওয়াকওভার')
        return f'<div class="card res"><i class="{"w1" if k=="W" else "l1" if k=="L" else ""}">{k}</i><span><b>{s}</b><br><small>{E(r[0])} · {E(r[2])} · {nbn(r[1]) if bn else nice(r[1])}</small></span></div>'
    for ym in sorted(STORE['res']):
        L=sorted(STORE['res'][ym].values(),key=lambda r:r[1],reverse=True);mn=f'{MON[int(ym[5:])-1]} {ym[:4]}';mb=f'{MBN[int(ym[5:])-1]} {BN(ym[:4])}';C={k:sum(wdl(r)==k for r in L) for k in'WDL'};cs=list(dict.fromkeys(r[0] for r in L));big=max((r for r in L if wdl(r)=='W' and 'W/O' not in(r[4],r[5])),key=lambda r:abs(r[4]-r[5]),default=None)
        o=dict(slug=slugify('results '+mn),title=f'WCG results, {mn}: {C["W"]} wins, {pl(C["D"],"draw")}, {pl(C["L"],"defeat")}',kick='Results',date=ym+'-01' if ym!='2026-12' else '2026-12-17',desc=cut(f'All WCG eFootball Club results in {mn} on {", ".join(cs)}: {C["W"]} wins, {pl(C["D"],"draw")} and {pl(C["L"],"defeat")} in {len(L)} listed matches, with scores and dates.'),bn=[f'WCG ম্যাচের ফলাফল, {mb}',[]])
        mod=modified(o['slug'],sig(L));o['mod']=mod;f=f'news/{o["slug"]}.html';url=U+f;live=ym==cur
        body=crumb('Results, '+mn)+f'<span class="kick">Results</span><h1>WCG results: {mn}</h1><time datetime="{mod}">Updated {nice(mod)}</time><p>These are the results of WCG eFootball Club teams in {mn} that are on our website, from {", ".join(cs[:-1])+" and "+cs[-1] if len(cs)>1 else cs[0]}. '+(f'The biggest win: {E(big[3])} {big[4]}–{big[5]} {E(big[6])} ({E(big[0])}).' if big else '')+f'</p><div class="st"><div><b>{len(L)}</b>matches</div><div><b>{C["W"]}</b>wins</div><div><b>{C["D"]}</b>{"draw" if C["D"]==1 else "draws"}</div><div><b>{C["L"]}</b>defeats</div></div><h2>All results</h2>'+''.join(rrow(r) for r in L)
        if live and fx:body+='<h2>Next matches</h2>'+''.join(fxrow(x) for x in fx[:8])+HIDE
        body+=f'<p>Live fixtures, scorecards and Man of the Match are always on <a href="../#matches">wcgefootball.com</a>.</p><div class="bnb" lang="bn"><h2>WCG ম্যাচের ফলাফল, {mb}</h2><p>তালিকার {BN(len(L))} ম্যাচে {BN(C["W"])} জয়, {BN(C["D"])} ড্র ও {BN(C["L"])} হার।'+(f' সবচেয়ে বড় জয়: {E(big[3])} {BN(big[4])}–{BN(big[5])} {E(big[6])}।' if big else '')+' সব ফিক্সচার ও ফলাফল দেখুন <a href="../bn/" style="color:#ffcf3d">বাংলা পেজে</a>।</p></div><h2>More WCG news</h2>'+''.join(li(s) for s in ST[:4])
        put(f,page(f,f'WCG results {mn}: {C["W"]} wins, scores and fixtures' if live else f'WCG results {mn}: {C["W"]} wins and all scores',o['desc'],body,ld=art(o,url,[U+'og.jpg?v=2'],mod)));o['thumb']='og.jpg';o['show']=mod;MP.append(o)
    for o in ST:
        W,H=pics(o['slug'],o['src']);f=f'news/{o["slug"]}.html';mod=max(modified(o['slug'],sig({k:v for k,v in o.items() if k!='q'})),o['date']);o['mod']=mod;full=o['src'];w=min(900,W)
        body=crumb(o['kick'])+f'<span class="kick">{E(o["kick"])}</span><h1>{E(o["title"])}</h1><time datetime="{o["date"]}">{nice(o["date"])}</time>'+f'<p>{E(o["intro"][0])}</p><a href="../{E(full)}"><img class="hero" fetchpriority="high" src="img/{o["slug"]}.webp" srcset="img/{o["slug"]}-480.webp {min(480,W)}w, img/{o["slug"]}.webp {w}w" sizes="(max-width:596px) calc(100vw - 36px), 560px" width="{w}" height="{round(H*w/W)}" alt="{E(o["alt"])}"></a><p class="cap">Tap the picture to see it full size.</p>'+''.join(f'<p>{E(x)}</p>' for x in o['intro'][1:])+''.join(f'<h2>{E(a)}</h2>{b}' for a,b in o['sec'])
        if o['bn'][1]:body+=f'<div class="bnb" lang="bn"><h2>{E(o["bn"][0])}</h2>'+''.join(f'<p>{E(x)}</p>' for x in o['bn'][1])+'</div>'
        body+='<p><a class="btn" href="../#news">See WCG news</a><a class="btn o" href="../#members">Your WCG profile</a></p><h2>More WCG news</h2>'+''.join(li(s) for s in [x for x in ST if x is not o][:4])
        put(f,page(f,o['title'],o['desc'],body,img=f'news/img/{o["slug"]}-og.jpg',alt=o['alt'],ld=art(o,U+f,[U+full.split('?')[0],f'{U}news/img/{o["slug"]}-og.jpg'],mod)))
    for o in OLD+MP:
        t=o['thumb'];q=f'news/img/{o["slug"]}-s.webp'
        if not os.path.exists(q):x=Image.open(t).convert('RGB');k=min(x.size);x=x.crop(((x.width-k)//2,0,(x.width+k)//2,k));x.thumbnail((190,190),Image.LANCZOS);x.save(q,quality=80)
    ALL=sorted(ST+OLD+MP,key=lambda s:(s.get('mod',s['date']) if s in MP else s['date'],s['slug']),reverse=True);mod=modified('news/',sig([[s['slug'],s['title']] for s in ALL]))
    put('news/index.html',page('news/index.html','WhiteCow Gaming (WCG) news: posters, results, player stories',f'All WCG eFootball Club (WhiteCow Gaming) news on one page: match results, Players of the Week, Best XI, records, win milestones and community rankings from Bangladesh eFootball.','<nav class="crumb" aria-label="You are here"><a href="../">Home</a> › News</nav><h1>WCG news</h1><p>Results, player awards, records and community rankings of WCG eFootball Club, newest first.</p>'+''.join(li(s) for s in ALL),kind='website',ld=[{'@context':'https://schema.org','@type':'CollectionPage','name':'WCG news','url':U+'news/','inLanguage':'en','about':{'@id':U+'#team'},'publisher':ORG}]))
    # ---------- Bangla page
    HL=f'<link rel="alternate" hreflang="en" href="{U}"><link rel="alternate" hreflang="bn" href="{U}bn/"><link rel="alternate" hreflang="x-default" href="{U}">'
    W={r[0]:r for r in D['CB']};top=sorted((r for r in D['CB'] if not left.search(r[0])),key=lambda r:-r[3])[:10];ef=D['ef'];eg=S[S.find('On eFCOB it is ranked'):][:200];x=re.search(r'ranked #(\d+) of (\d+) clubs, with ([\d,]+) wins from ([\d,]+) matches',re.sub('<[^>]+>','',eg));g=D['GK']['club'][0];c=D['EC']['club'][0];b=D['EB']['club'][0];cb=D['CBC'];rk=[]
    if x:rk.append(['eFCOB','#'+BN(x[1]),BN(x[2]),f'{BN(x[4])} ম্যাচে {BN(x[3])} জয়'])
    for nme,q in(('EFOB',b),('ECOB',c),('GKEC',g)):rk.append([nme,'#'+BN(q['rk']),BN(q['of']),f'{BN(q["p"])} ম্যাচে {BN(q["w"])} জয়'])
    if cb and cb.get('rk'):rk.append(['COBEG','#'+BN(cb['rk']),'—',f'{BN(cb["p"])} ম্যাচে {BN(cb["w"])} জয়'])
    rec=sorted((r for q in STORE['res'].values() for r in q.values()),key=lambda r:r[1],reverse=True)[:8];R8=D['RANK']
    def bnli(s):return f'<a class="li" href="../news/{s["slug"]}.html"><img src="../news/img/{s["slug"]}-s.webp" alt="" width="92" height="92" loading="lazy" decoding="async"><span><b>{E(s["bn"][0])}</b><small>{nbn(s["date"])}</small></span></a>'
    go=lambda h,t,o='':f'<a class="btn{o}" data-bn href="../#{h}">{t}</a>'
    body=f'''<span class="kick" style="margin-top:22px">ঢাকা, বাংলাদেশ · প্রতিষ্ঠিত ২০২২</span><h1>WCG ইফুটবল ক্লাব (হোয়াইটকাউ গেমিং)</h1><p>WCG eFootball Club ঢাকার একটি ইফুটবল মোবাইল ক্লাব। আমরা বাংলাদেশের আটটি অনলাইন কমিউনিটিতে খেলি: eFCOB, COBEG, PESBD, TTSBD, GKEC, ECOB, EFOB ও eKickHub। এই পেজে পাবেন আমাদের পরের ম্যাচ, সর্বশেষ ফলাফল, র‍্যাঙ্কিং, সেরা খেলোয়াড় ও খবর। পেজটি নিয়মিত আপডেট হয়।</p>
<div class="st"><div><b>{BN(D["members"])}</b>ক্লাব সদস্য</div><div><b>{BN(ef[1])}</b>eFCOB ক্লাব র‍্যাঙ্ক</div><div><b>{BN(ef[2])}</b>eFCOB জয়</div><div><b>২০২২</b>প্রতিষ্ঠিত</div></div><p>{go("members","প্রোফাইল তৈরি করুন")}{go("join","WCG-তে যোগ দিন"," o")}</p>'''
    if fx:body+='<h2>পরের ম্যাচ</h2>'+''.join(fxrow(q,1) for q in fx[:6])+HIDE+f'<p>{go("matches","সব ফিক্সচার দেখুন"," o")}</p>'
    body+='<h2>সর্বশেষ ফলাফল</h2>'+''.join(rrow(r,1) for r in rec).replace('>W</i>','>জয়</i>').replace('>L</i>','>হার</i>').replace('>D</i>','>ড্র</i>')+f'<p><a class="btn o" href="../news/{MP[-1]["slug"]}.html">মাসের সব ফলাফল</a></p>'
    body+='<h2>ক্লাব র‍্যাঙ্কিং</h2>'+table(['কমিউনিটি','WCG-র অবস্থান','মোট ক্লাব','রেকর্ড'],rk)+f'<h2>WCG ক্লাব র‍্যাঙ্ক: সেরা {BN(len(R8))} খেলোয়াড়</h2>'+table(['#','খেলোয়াড়','পয়েন্ট'],[[BN(q[2]),q[0],BN(f'{q[4]:.2f}')] for q in R8])
    body+='<h2>COBEG-এ সবচেয়ে বেশি জয়</h2>'+table(['খেলোয়াড়','জয়','ম্যাচ','গোল','জয়ের হার'],[[q[0],BN(q[3]),BN(q[2]),BN(q[4]),BN(q[5])] for q in top])+f'<p>{go("rankings","সব খেলোয়াড়ের র‍্যাঙ্কিং"," o")}</p>'
    body+='<h2>সর্বশেষ খবর</h2>'+''.join(bnli(s) for s in ST[:6])+'<p><a class="btn o" href="../news/">সব খবর</a></p>'
    body+=f'''<h2>সাধারণ প্রশ্ন</h2>{qa([("WCG কী?","WCG মানে হোয়াইটকাউ গেমিং (WhiteCow Gaming)। এটি ঢাকার একটি ইফুটবল ক্লাব, প্রতিষ্ঠিত ২০২২ সালে। আমাদের মূলমন্ত্র: Join The Revolution।"),("কীভাবে WCG-তে যোগ দেব?","আমাদের ফেসবুক গ্রুপে যোগ দিন, তারপর ওয়েবসাইটের Join WCG ফর্মটি পূরণ করে মেসেজটি একজন WCG অ্যাডমিনকে পাঠান।"),("আমি WCG-র খেলোয়াড়। আমার কার্ড কোথায়?","ওয়েবসাইটে সাইন আপ করে প্রোফাইল তৈরি করুন। অ্যাডমিন অনুমোদন দিলে আপনার পরিসংখ্যান দেখতে ও আপনার কার্ড ডাউনলোড করতে পারবেন।"),("ম্যাচের রিমাইন্ডার কীভাবে পাব?","ওয়েবসাইটে Matches অংশে “Never miss a WCG match” খুলুন এবং ম্যাচগুলো আপনার ফোনের ক্যালেন্ডারে যোগ করুন।")])}
<p><a class="btn" href="{FB}">ফেসবুক পেজ</a><a class="btn o" href="{FG}">ফেসবুক গ্রুপ</a>{go("top","পুরো ওয়েবসাইট দেখুন"," o")}</p><script>/* the full website then also opens in Bangla */document.querySelectorAll("[data-bn]").forEach(function(a){{a.addEventListener("click",function(){{try{{localStorage.setItem("wcgLang","bn")}}catch(e){{}}}})}});document.querySelectorAll('a[hreflang=en],header nav a:first-child').forEach(function(a){{a.addEventListener("click",function(){{try{{localStorage.setItem("wcgLang","en")}}catch(e){{}}}})}})</script>'''
    ds='WCG ইফুটবল ক্লাব (হোয়াইটকাউ গেমিং), ঢাকা: পরের ম্যাচ, ফলাফল, ক্লাব র‍্যাঙ্কিং, সেরা খেলোয়াড় ও খবর। COBEG, eFCOB, EFOB, ECOB, GKEC ও আরও কমিউনিটিতে খেলি।'
    put('bn/index.html',page('bn/index.html','WCG ইফুটবল ক্লাব, বাংলাদেশ: ম্যাচ, ফলাফল ও র‍্যাঙ্কিং',ds,body,kind='website',lang='bn',head=HL,ld=[{'@context':'https://schema.org','@type':'WebPage','name':'WCG ইফুটবল ক্লাব','url':U+'bn/','inLanguage':'bn','description':ds,'about':{'@id':U+'#team'},'isPartOf':{'@type':'WebSite','name':'WCG eFootball Club','url':U}}]))
    bmod=modified('bn/',sig(re.sub(r'\s+',' ',body)))
    # ---------- home page: one h1, language links, story links, next matches for Google
    a=S.find('id="fCar"');z=S.find('</section>',a);S=S[:a]+S[a:z].replace('<h1>','<h2>').replace('</h1>','</h2>')+S[z:]
    CU={'eFCOB':'https://www.efcob.com/','COBEG':'https://cobegbd.com/','TTSBD':'https://www.ttsbd.xyz/','GKEC':'https://gkecbd.com/','ECOB':'https://ecob27.xyz/','EFOB':'https://www.efob.net/'}
    team=lambda n:{'@type':'SportsTeam','name':'WCG eFootball Club' if n=='WCG' else n,**({'@id':U+'#team','url':U} if n=='WCG' else {})}
    def ev(x):return {'@type':'SportsEvent','name':f'{x["h"]} vs {x["a"]} ({x["c"]})','startDate':x['t'] if x['timed'] else x['day'],'eventStatus':'https://schema.org/EventScheduled','eventAttendanceMode':'https://schema.org/OnlineEventAttendanceMode','location':{'@type':'VirtualLocation','url':U+'#matches'},'url':U+'#matches','sport':'eFootball','description':f'{x["comp"]}, an online eFootball match on {x["c"]}.','image':U+'og.jpg?v=2','homeTeam':team(x['h']),'awayTeam':team(x['a']),'competitor':[team(x['h']),team(x['a'])],'organizer':{'@type':'Organization','name':x['c'],**({'url':CU[x['c']]} if x['c'] in CU else {})}}
    evs=[ev(x) for x in fx[:16]];blk='<!--EVENTS-->'+(f'<script type="application/ld+json">{J({"@context":"https://schema.org","@graph":evs})}</script>' if evs else '')+'<!--/EVENTS-->'
    S=re.sub(r'<!--EVENTS-->.*?<!--/EVENTS-->',lambda _:blk,S,flags=re.S);S=re.sub(r'/\*NPG\*/.*?/\*NPG-END\*/',lambda _:'/*NPG*/window.NPG='+J(NPG)+'/*NPG-END*/',S,flags=re.S)
    S=re.sub(r'<!--RESL-->.*?<!--/RESL-->',lambda _:f'<!--RESL--><a href="news/{MP[-1]["slug"]}.html">{MON[int(sorted(STORE["res"])[-1][5:])-1]} results</a><!--/RESL-->',S)
    put('index.html',S)
    rows=[('',TODAY,'daily','1.0',[]),('bn/',bmod,'daily','0.9',[]),('news/',mod,'daily','0.8',[])]+[(f'news/{o["slug"]}.html',o['mod'],'daily' if o is MP[-1] else 'monthly','0.7',[]) for o in MP[::-1]]+[(f'news/{o["slug"]}.html',o['mod'],'monthly','0.7',[o['src'].split('?')[0]]) for o in ST]+[(f'news/{o["slug"]}.html',o['mod'],'monthly','0.5',[]) for o in OLD]+[('privacy.html','2026-12-26','yearly','0.2',[]),('delete-account.html','2026-12-26','yearly','0.1',[])]
    alt=''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{U}{u}"/>' for l,u in(('en',''),('bn','bn/'),('x-default','')))
    put('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'+''.join(f'  <url><loc>{U}{u}</loc>{alt if u in("","bn/") else ""}<lastmod>{m}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority>'+''.join(f'<image:image><image:loc>{U}{i}</image:loc></image:image>' for i in im)+'</url>\n' for u,m,c,p,im in rows)+'</urlset>\n')
    os.makedirs('tools/pages',exist_ok=True);json.dump(STORE,open(STF,'w',encoding='utf-8'),ensure_ascii=False,indent=0);print('pages:',len(ST),'stories,',len(MP),'results page(s), Bangla page,',len(evs),'events,',len(rows),'URLs in the sitemap')
def check():
    bad=[];sm=re.findall(r'<loc>'+re.escape(U)+r'([^<]*)</loc>',open('sitemap.xml',encoding='utf-8').read());files=['index.html','404.html']+[u+'index.html' if u.endswith('/') else u for u in sm if u]
    for f in files:
        if not os.path.exists(f):bad.append('missing '+f);continue
        t=open(f,encoding='utf-8').read();h=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
        if len(re.findall(r'<h1[ >]',h))!=1:bad.append(f'{f}: {len(re.findall("<h1[ >]",h))} h1')
        for q in(r'<title>[^<]{15,}',r'name="description" content="[^"]{40,}'):
            if not re.search(q,t):bad.append(f'{f}: no {q[:20]}')
        if f!='404.html' and not re.search(r'property="og:image"',t):bad.append(f+': no og:image')
        u=U+('' if f=='index.html' else f.replace('index.html',''))
        if f!='404.html' and f'rel="canonical" href="{u}"' not in t:bad.append(f+': canonical')
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
            try:json.loads(m)
            except Exception as e:bad.append(f'{f}: JSON-LD {e}')
        for l in re.findall(r'(?:href|src)="([^"#?:]+)(?:[?#][^"]*)?"',h):
            if '${' in l or l.startswith('//') or "'" in l:continue
            p=os.path.normpath(l.lstrip('/') if l.startswith('/') else os.path.join(os.path.dirname(f),l)) if l not in('/',) else '.'
            if not os.path.exists(p):bad.append(f'{f}: dead link {l}')
        if re.search(r'Mahmudul Islam|Shofiqul Islam|Yasin Mahmud|Jahidul Hossain Dihan',re.sub(r'<!--(TROPHY|TKJS)-START-->.*?<!--\1-END-->','',h,flags=re.S)): # the Trophy Cabinet may name Yasin Mahmud as leader of the 2025 title (Romel, 31 Dec 2026)
            bad.append(f+': a player who left')
    for f in('index.html','bn/index.html'):
        for l,u in(('en',''),('bn','bn/'),('x-default','')):
            if f'hreflang="{l}" href="{U}{u}"' not in open(f,encoding='utf-8').read():bad.append(f'{f}: hreflang {l}')
    if 'Sitemap: '+U+'sitemap.xml' not in open('robots.txt').read():bad.append('robots.txt')
    print('SEO check:',len(files),'pages,','all OK' if not bad else bad);return bad
if '--check' not in sys.argv:build()
check()
