import subprocess,sys;subprocess.run([sys.executable,'tools/light.py'],check=True);subprocess.run([sys.executable,'tools/pages.py'],check=True);subprocess.run([sys.executable,'tools/photo/build.py'],check=True) # light posters, then story pages + Bangla page + sitemap
from playwright.sync_api import sync_playwright
import re,glob,os,json
with sync_playwright() as p:
  b=p.chromium.launch()
  pages=['index.html']+sorted(glob.glob('*.html'))+sorted(glob.glob('news/*.html'))+['bn/index.html','photo/index.html']
  for f in dict.fromkeys(pages):
    for w,h in((412,915),(1366,850)):
      pg=b.new_page(viewport={'width':w,'height':h});bad=[]
      pg.on('pageerror',lambda e:bad.append('JS '+str(e)[:200]))
      pg.on('response',lambda r:bad.append(f'{r.status} {r.url}') if 'localhost:8765' in r.url and r.status>=400 else None)
      pg.route('**/*',lambda r:r.continue_() if 'localhost:8765' in r.request.url else r.abort())
      pg.goto('http://localhost:8765/'+f);pg.wait_for_timeout(1500)
      pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}}");pg.wait_for_timeout(600)
      d=pg.evaluate("""()=>({ov:document.documentElement.scrollWidth-innerWidth,img:[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.src.includes('localhost')).map(i=>i.src),
        dead:[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!document.getElementById(h.slice(1))),
        dup:(()=>{const s={};document.querySelectorAll('[id]').forEach(e=>s[e.id]=(s[e.id]||0)+1);return Object.keys(s).filter(k=>s[k]>1)})(),
        und:(document.body.innerText.match(/.{0,30}\\b(undefined|NaN|\\[object).{0,30}/g)||[]).slice(0,5)})""")
      print(f,w,bad[:6],{k:(v if k=='ov' else sorted(set(v))) for k,v in d.items() if v})
      if f=='index.html' and w==412:
        r=pg.evaluate("""()=>{const out=[];const all=[...new Set([...CBALL.map(x=>x[0]),...GK.pl.map(x=>x[0]),...EC.pl.map(x=>x[0]),...EB.pl.map(x=>x[0])])];
         for(const n of all){try{wcgOpenPlayer(n);const t=document.body.innerText;if(/\\bNaN\\b|undefined/.test(t))out.push('text '+n)}catch(e){out.push(n+': '+e.message)}}
         const im=[...RANKP,...POTWP,...STARP].map(x=>x.find(v=>/\\.jpg/.test(v)));return {n:all.length,out,im}}""")
        print('vote buttons',pg.evaluate("document.querySelectorAll('#mcTr .mcs figcaption button').length"),'(0 = broken)');print('players opened',r['n'],r['out']);print('missing cards',[x for x in r['im'] if not os.path.exists(x.split('?')[0])])
      pg.close()
  b.close()
