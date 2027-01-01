"""Save every WCG player's current stats from the live site code into snapshots/YYYY-MM.json.
Usage (from repo root, with `python3 -m http.server 8765` running): python3 tools/stars/snapshot.py 2026-12"""
import json,sys,os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__));os.makedirs(os.path.join(D,'snapshots'),exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    pg.route('**/*',lambda r:r.abort() if any(x in r.request.url for x in ['gstatic','googleapis','cloudinary','youtube','firebase','emailjs']) else r.continue_())
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(3000)
    data=pg.evaluate("""(()=>{const out={};(window.wcgSquadNames?wcgSquadNames():[]).forEach(n=>{let d;try{d=wcgPlayerBuild(n)}catch(e){}if(!d)return;
      out[n]={photo:(window.wcgPhoto?wcgPhoto(n):'')||'',mt:d.mt||0,mo:d.mo||{},ef:d.ef||null,a:d.a||null,
      gk:d.gk?{rk:d.gk.rk,pts:d.gk.pts,p:d.gk.p,w:d.gk.w,d:d.gk.d,l:d.gk.l,gd:d.gk.gd,motm:d.gk.motm}:null,
      ec:d.ec?{p:d.ec.p,w:d.ec.w,motm:d.ec.motm}:null,eb:d.eb?{rk:d.eb.rk,p:d.eb.p,w:d.eb.w,d:d.eb.d,l:d.eb.l,gf:d.eb.gf,ga:d.eb.ga,pts:d.eb.pts,motm:d.eb.motm}:null,
      pb:d.pb?{rk:d.pb.rk,p:d.pb.p,w:d.pb.w,d:d.pb.d,l:d.pb.l,gf:d.pb.gf,ga:d.pb.ga,pts:d.pb.pts,motm:d.pb.motm}:null}});return out})()""")
    b.close()
json.dump(data,open(os.path.join(D,'snapshots',sys.argv[1]+'.json'),'w'),ensure_ascii=False,indent=0)
print(len(data),'players saved')
