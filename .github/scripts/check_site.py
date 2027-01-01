"""Opens the updated website in a browser (phone and desktop) before it is published: any script error or empty section stops the run."""
import os, sys
from playwright.sync_api import sync_playwright
bad = []
OUT = ('googleapis', 'gstatic', 'cloudinary', 'youtube', 'firebase', 'facebook', 'tawk', 'google')
with sync_playwright() as p:
    b = p.chromium.launch(**({'executable_path': os.environ['CHROMIUM']} if os.environ.get('CHROMIUM') else {}))
    for w, path in ((390, 'index.html'), (1366, 'index.html'), (390, 'bn/index.html')):
        g = b.new_page(viewport={'width': w, 'height': 850}); g.on('pageerror', lambda e, w=w, path=path: bad.append(f'{path} {w}px: {e}'))
        g.route('**/*', lambda r: r.abort() if any(k in r.request.url for k in OUT) else r.continue_())
        g.goto(f'http://localhost:8765/{path}', wait_until='load'); g.wait_for_timeout(2500)
        n = g.evaluate("""()=>{const c=q=>document.querySelectorAll(q).length,w=n=>window[n]&&window[n].pl?window[n].pl.length:0;return{cards:c('.moc'),fixtures:window.wcgFixtures?wcgFixtures().length:0,cobeg:(window.CBALL||[]).length,
          gkec:w('GK'),ecob:w('EC'),efob:w('EB'),ekickhub:w('EK'),pesbd:w('PB'),text:document.body.innerText.length,bad:(document.body.innerText.match(/.{0,30}\\b(?:undefined|NaN|\\[object)\\b.{0,30}/)||[''])[0],wide:document.documentElement.scrollWidth>innerWidth+1}}""")
        print(path, w, n)
        if n['bad'] or n['wide'] or n['text'] < 1500 or path == 'index.html' and min(n[k] for k in ('cards', 'cobeg', 'gkec', 'ecob', 'efob', 'ekickhub', 'pesbd')) < 5: bad.append(f'{path} {w}px: {n}')
        g.close()
    b.close()
if bad: print('\n'.join(bad)); sys.exit(1)
print('Site check OK')
