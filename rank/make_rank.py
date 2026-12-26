"""WCG Club Rank cards (design A 'Crest', 2160x2700 HD) for the top N of the Player Performance Database (PPD).
Usage (repo root, local server on :8765 serving the repo): python3 tools/rank/make_rank.py [N=8] ["NOV – DEC 2026"]
- Reads RAW (name|points|win%|P|W|D|L|GF|GA) from index.html; rank = order by points.
- Extra per player from the live page (wcgPlayerBuild): communities played, total MOTM, GKEC position.
- Photo: cut-out from tools/potw/cut/<key>.png or tools/stars/cut/<key>.webp; else the site photo in a frame.
- Writes rank/<slug>/<key>.jpg and replaces window.RANKP in index.html (/*RANKP-START*/ ... /*RANKP-END*/).
Monthly: Romel sends the new PPD around the 30th -> update RAW + the period text in #rankings, then run this.
"""
import json, sys, os, re, html as H, unicodedata
from playwright.sync_api import sync_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, '..', '..'))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
s = open(os.path.join(R, 'index.html')).read()
per = sys.argv[2] if len(sys.argv) > 2 else re.search(r'Player Performance Database 3\.0 · ([^<]+)</p>', s).group(1).strip()
PER = re.sub(r'\b(JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER)\b', lambda m: m.group(1)[:3], per.upper().replace(' TO ', ' – '))
slug = re.sub(r'[^a-z0-9]+', '-', per.lower()).strip('-')
i = s.find('const RAW=`'); j = s.find('`', i + 11)
rows = [l.split('|') for l in s[i + 11:j].strip().split('\n') if l.strip()]
rows.sort(key=lambda r: -float(r[1])); total = len(rows)
key = lambda n: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower())
RED = '#e11b22'; MAR = '#7a0a0e'; SIL = '#d9dde3'
FONTS = ('@font-face{font-family:B;src:url(barlowcondensed-800-normal.ttf.woff2)}'
         '@font-face{font-family:I;src:url(inter-wght-normal.ttf.woff2);font-weight:100 900}'
         '*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;font-family:I,sans-serif;position:relative;background:#f2f2f3}')

def cut_for(n):
    for k in {key(n), key(n).replace('al', '', 1)}:
        for c in (os.path.join(R, 'tools', 'potw', 'cut', k + '.png'), os.path.join(R, 'tools', 'stars', 'cut', k + '.webp')):
            if os.path.exists(c): return c
    return None

def card(r, rank, ex):
    n, pts, win, P, W, Dr, L, GF, GA = r[:9]
    GD = int(GF) - int(GA); gds = ('+' if GD > 0 else '') + str(GD)
    nm = ex.get('name') or n
    cut = cut_for(n) or cut_for(nm)
    if cut:
        pic = f'<img src="file://{cut}" style="position:absolute;right:20px;top:200px;height:700px;-webkit-mask:linear-gradient(#000 86%,transparent)">'
    else:
        ph = os.path.join(R, ex['img'].split('?')[0]) if ex.get('img') else None
        pic = (f'<div style="position:absolute;right:80px;top:250px;width:470px;height:470px;border-radius:50%;overflow:hidden;border:12px solid #111;box-shadow:0 0 0 8px {RED},0 20px 40px rgba(0,0,0,.35);background:#111">'
               + (f'<img src="file://{ph}" style="width:112%;height:112%;margin:-6%;object-fit:cover">' if ph and os.path.exists(ph) else f'<div style="width:100%;height:100%;background:#111;display:grid;place-items:center;font:800 200px B;color:#fff">{H.escape(n[:1])}</div>')
               + '</div>')
    st = [(P, 'Played'), (W, 'Wins'), (Dr, 'Draws'), (L, 'Losses'), (win + '%', 'Win rate'), (GF, 'Goals for'), (GA, 'Goals against'), (gds, 'Goal diff')]
    grid = '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px">' + ''.join(
        f'<div style="background:#1b1b1f;border-top:5px solid {RED};border-radius:10px;padding:10px 8px;text-align:center"><div style="font:800 48px/1 B;color:#fff">{v}</div>'
        f'<div style="font:700 13px I;letter-spacing:2.5px;text-transform:uppercase;color:#aab;margin-top:5px">{l}</div></div>' for v, l in st) + '</div>'
    chips = ''.join(f'<span style="border:2px solid {RED};color:#fff;border-radius:99px;padding:4px 12px;font:700 15px I;letter-spacing:1.5px">{x}</span>' for x in ex.get('comms', []))
    extra = []
    if ex.get('motm'): extra.append(f"{ex['motm']} MOTM")
    if ex.get('pos'): extra.append(ex['pos'])
    gpm = f"{int(GF) / max(int(P), 1):.2f} goals per match"; extra.append(gpm)
    fs = int(min(104, 900 / (0.47 * max(len(n), 1))))
    h = f'''<!doctype html><html><head><meta charset="utf-8"><base href="file://{D}/"><style>{FONTS}</style></head><body>
<div style="position:absolute;inset:0;background:radial-gradient(circle at 70% 35%,#fff,#e4e5e8 70%)"></div>
<div style="position:absolute;left:0;right:0;top:470px;height:190px;background:{MAR}"></div>
<img src="emblem.png" style="position:absolute;left:470px;top:110px;height:760px;opacity:.13">
{pic}
<div style="position:absolute;left:70px;top:64px;display:flex;align-items:center;gap:16px"><img src="emblem.png" style="height:78px"><div style="font:800 26px/1.05 B;letter-spacing:3px;color:#111">WCG<br>eFOOTBALL CLUB</div></div>
<div style="position:absolute;left:70px;top:200px;font:800 92px/0.9 B;color:#111">WCG<br><span style="color:{RED}">CLUB RANK</span></div>
<div style="position:absolute;left:70px;top:395px;width:260px;height:260px;border-radius:50%;background:#111;border:16px solid {RED};box-shadow:0 0 0 6px #fff,0 18px 40px rgba(0,0,0,.35);display:grid;place-items:center;text-align:center"><div><div style="font:800 150px/0.8 B;color:#fff">#{rank}</div><div style="font:700 16px I;letter-spacing:3px;color:{SIL};margin-top:10px">OF {total} PLAYERS</div></div></div>
<div style="position:absolute;left:70px;top:690px"><div style="font:800 76px/1 B;color:{RED}">{float(pts):.2f}</div><div style="font:800 18px I;letter-spacing:5px;color:#111">RANK POINTS</div><div style="font:600 17px I;color:#444;margin-top:8px">{H.escape(' · '.join(extra))}</div></div>
<div style="position:absolute;left:0;right:0;top:860px;bottom:0;background:#0d0d0f;clip-path:polygon(0 40px,100% 0,100% 100%,0 100%)"></div>
<div style="position:absolute;left:70px;top:{893 + (104 - fs) // 2}px;font:800 {fs}px/1 B,sans-serif;color:#fff;text-transform:uppercase;white-space:nowrap">{H.escape(n)}</div>

<div style="position:absolute;left:70px;right:70px;top:1000px">{grid}</div>
<div style="position:absolute;left:70px;right:70px;top:1228px;display:flex;gap:8px;align-items:center;flex-wrap:nowrap"><span style="font:700 15px I;letter-spacing:3px;color:#99a;margin-right:6px">PLAYS IN</span>{chips}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:62px;background:{MAR};display:flex;justify-content:space-between;align-items:center;padding:0 70px;font:700 18px I;letter-spacing:3px;color:#fff"><span>PLAYER PERFORMANCE DATABASE 3.0 · {H.escape(PER)}</span><span>wcgefootball.com</span></div>
</body></html>'''
    return h

out = os.path.join(R, 'rank', slug); os.makedirs(out, exist_ok=True)
L = []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page()
    pg.route('**/*', lambda rt: rt.abort() if any(x in rt.request.url for x in ['gstatic', 'googleapis', 'cloudinary', 'youtube', 'firebase', 'emailjs', 'tawk']) else rt.continue_())
    pg.goto('http://localhost:8765/index.html'); pg.wait_for_timeout(2500)
    ex = {}
    for r in rows[:N]:
        ex[r[0]] = pg.evaluate('''n=>{const b=wcgPlayerBuild(n)||{};const nk=x=>String(x||'').toLowerCase().replace(/[^a-z0-9]/g,'');const q=nk(wcgSqName(n));const S=new Set();
          const hs=((b.stats||'').match(/<h4>[^<]+<\\/h4>/g)||[]).join(' ');
          if(/eFCOB/.test(hs))S.add('eFCOB');if(/COBEG/.test(hs)||b.a)S.add('COBEG');if(/GKEC/.test(hs)||b.gk)S.add('GKEC');if(/>ECOB/.test(hs)||b.ec)S.add('ECOB');if(/EFOB/.test(hs)||b.eb)S.add('EFOB');
          (window.MC||[]).forEach(m=>{if((m[6]||[]).some(p=>nk(wcgSqName(p[0]))===q||nk(p[0])===q))S.add(m[2])});
          (window.CP_ALL||[]).forEach(c=>{if(nk(wcgSqName(c[0]))===q)(c[2]||[]).forEach(x=>S.add(x))});
          const O=['eFCOB','COBEG','GKEC','ECOB','EFOB','PESBD','TTSBD','eKickHub'];
          return {name:wcgSqName(n),comms:O.filter(x=>S.has(x)),motm:+b.mt||0,pos:(b.gk&&b.gk.pos)||'',img:(window.wcgPhoto&&wcgPhoto(n))||''}}''', r[0])
    cp = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
    tmp = os.path.join(D, '_card.html'); png = os.path.join(D, '_card.png')
    for k, r in enumerate(rows[:N]):
        open(tmp, 'w').write(card(r, k + 1, ex[r[0]])); cp.goto('file://' + tmp); cp.wait_for_timeout(500); cp.screenshot(path=png)
        f = key(r[0]) + '.jpg'
        Image.open(png).convert('RGB').save(os.path.join(out, f), quality=93, progressive=True, subsampling=0)
        L.append([r[0], per, k + 1, total, float(r[1]), f'rank/{slug}/{f}?v={int(__import__("time").time())}']); print('card', k + 1, r[0])
    b.close()
for f in (tmp, png):
    try: os.remove(f)
    except OSError: pass
a = s.find('/*RANKP-START*/'); z = s.find('/*RANKP-END*/')
s = open(os.path.join(R, 'index.html')).read(); a = s.find('/*RANKP-START*/'); z = s.find('/*RANKP-END*/')
new = '/*RANKP-START*/ /* WCG Club Rank cards (top of the PPD), current period only: [ppd name, period, rank, of, points, image] */\nwindow.RANKP=' + json.dumps(L, ensure_ascii=False) + ';'
s = s[:a] + new + s[z:]; open(os.path.join(R, 'index.html'), 'w').write(s); print('RANKP updated:', len(L))
