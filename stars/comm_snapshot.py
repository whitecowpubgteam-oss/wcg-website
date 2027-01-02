"""python3 tools/stars/comm_snapshot.py <commit|HEAD> <out.json> : every squad player's numbers on every community at that commit (for Community Leaders: month = end minus start)"""
import sys,subprocess,json,http.server,threading,os,tempfile
from playwright.sync_api import sync_playwright
c,o=sys.argv[1:3];d=tempfile.mkdtemp();open(d+'/index.html','w').write(subprocess.run(['git','show',c+':index.html'],capture_output=True,text=True).stdout)
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a):super().__init__(*a,directory=d)
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('localhost',8799),H);threading.Thread(target=S.serve_forever,daemon=True).start()
with sync_playwright() as s:
    b=s.chromium.launch(args=["--host-resolver-rules=MAP * 127.0.0.1:9, EXCLUDE localhost"]);g=b.new_page();g.goto('http://localhost:8799/',wait_until='domcontentloaded');g.wait_for_timeout(4000)
    R=g.evaluate("Object.fromEntries(wcgSquadNames().map(n=>{const d=wcgPlayerBuild(n);return [n,d&&{cobeg:d.a,efcob:d.ef,efob:d.eb,gkec:d.gk,pesbd:d.pb,ecob:d.ec,ekickhub:d.ek}]}))")
json.dump({'commit':c,'players':R},open(o,'w'),ensure_ascii=False);print(len(R),{k:sum(1 for v in R.values() if v and v[k]) for k in('cobeg','efcob','efob','gkec','pesbd','ecob','ekickhub')})
