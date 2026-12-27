"""wcgefootball.com/photo : the page where players send their photo. Runs inside tools/health.py (needs the test server on 8765).
Players without a photo, or with one under 200 px, are first in the list. Edit tools/photo/page.html, never photo/index.html."""
import json,os
from PIL import Image
from playwright.sync_api import sync_playwright as P
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
with P() as p:
    b=p.chromium.launch();g=b.new_page();g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort());g.goto('http://localhost:8765/?src=app');g.wait_for_timeout(3000)
    L=g.evaluate("wcgSquadNames().map(n=>[n,wcgPhoto(n)||''])");b.close()
def bad(s):
    f=s.split('?')[0]
    return not f or os.path.exists(f) and min(Image.open(f).size)<200
N=sorted((n for n,s in L if bad(s)),key=str.lower);O=sorted((n for n,s in L if not bad(s)),key=str.lower);assert len(L)>40
s=open('tools/photo/page.html',encoding='utf8').read()
for k,v in(('NEED',N),('REST',O)):s=s.replace('/*%s*/[]'%k,json.dumps(v,ensure_ascii=False))
os.makedirs('photo',exist_ok=True);open('photo/index.html','w',encoding='utf8').write(s);print('photo page: need',len(N),'| others',len(O))
