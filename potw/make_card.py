"""Individual 'Player of the Week' cards (Pitch-night style, 2160x2700 HD) for every player on a weekly poster.
Usage (repo root): python3 tools/potw/make_card.py tools/potw/last-spec.json [--no-index]
- Reads the spec written by week.py pick (players in poster order, rank = position).
- Photo: tools/potw/cut/<key>.png or tools/stars/cut/<key>.webp (cut-out, big layout); otherwise the player's
  site photo (spec 'ph') in a round frame; no photo -> initials. key = name lowercased, a-z0-9 only.
- Writes potw/cards/<YYYY-MM-DD>/<key>.jpg and puts the week at the top of window.POTWP in index.html
  (between /*POTWP-START*/ and /*POTWP-END*/), keeping the newest 8 weeks. Cards older than that stay on disk.
"""
import json, sys, os, re, html as H
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..', '..')
S = json.load(open(sys.argv[1]))
date = re.search(r'(\d{4}-\d\d-\d\d)', S['out']).group(1)
week = S['week']
outdir = os.path.join(R, 'potw', 'cards', date); os.makedirs(outdir, exist_ok=True)
T = '#3ee6c4'

def key(n, i):
    import unicodedata
    k = re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower())
    return k or f'player{i+1}'

def nums(p):
    L = p.get('line', '')
    g = lambda pat: int(m.group(1)) if (m := re.search(pat, L)) else 0
    w = p.get('w', g(r'(\d+)W')); d = p.get('d', g(r'(\d+)D')); l = p.get('l', g(r'(\d+)L'))
    mo = p.get('motm', g(r'(\d+) MOTM')); goals = p.get('g', g(r'(\d+) goals?'))
    played = p.get('played') or (w + d + l)
    return played, w, d, l, goals, mo

def fmt(x):
    return str(int(x)) if float(x) == int(x) else str(x)

FONTS = ('@font-face{font-family:B;src:url(barlowcondensed-800-normal.ttf.woff2)}'
         '@font-face{font-family:I;src:url(inter-wght-normal.ttf.woff2);font-weight:100 900}'
         '*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;font-family:I,sans-serif;color:#fff;position:relative;background:#06140f}')

def card(p, i):
    k = key(p['n'], i); rank = i + 1
    played, w, d, l, goals, mo = nums(p)
    cut = None
    for c in (os.path.join(D, 'cut', k + '.png'), os.path.join(R, 'tools', 'stars', 'cut', k + '.webp')):
        if os.path.exists(c): cut = c; break
    ph = (p.get('ph') or '').split('?')[0]
    ph = os.path.join(R, ph) if ph and os.path.exists(os.path.join(R, ph)) else None
    ini = ''.join(x[0] for x in p['n'].split()[:2]).upper()
    if cut:
        pic = (f'<img src="file://{cut}" style="position:absolute;right:-30px;top:400px;height:760px;'
               '-webkit-mask:linear-gradient(90deg,transparent,#000 14%),linear-gradient(#000 78%,transparent);-webkit-mask-composite:source-in">')
    else:
        inner = (f'<img src="file://{ph}" style="width:100%;height:100%;border-radius:50%;object-fit:cover;border:10px solid #06140f">' if ph else
                 f'<div style="width:100%;height:100%;border-radius:50%;border:10px solid #06140f;background:#0d2a21;display:grid;place-items:center;font:800 190px B;color:{T}">{H.escape(ini)}</div>')
        z = 470
        if ph:
            from PIL import Image as _I
            if min(_I.open(ph).size) < 300: z = 270      # tiny photo: smaller circle, not stretched
        pic = (f'<div style="position:absolute;right:{60+(470-z)//2}px;top:{430+(470-z)//2}px;width:{z}px;height:{z}px;border-radius:50%;padding:10px;'
               f'background:conic-gradient({T},#D71920,{T})">{inner}</div>')
    stats = [(str(played), 'Played'), (f'{w}–{d}–{l}', 'W–D–L'), (str(goals), 'Goals'), (str(mo), 'MOTM')]
    sh = ''.join(f'<div style="display:flex;align-items:baseline;gap:14px;padding:9px 0;border-bottom:2px solid rgba(62,230,196,.25)">'
                 f'<span style="font:800 58px/1 B;min-width:120px">{v}</span><span style="font:700 20px I;letter-spacing:4px;text-transform:uppercase;color:{T}">{lb}</span></div>'
                 for v, lb in stats)
    name = p['n']; fs = int(min(150, 930 / (0.47 * max(len(name), 1))))
    src = ' + '.join(p.get('src', []))
    big = f'#{rank}'
    h = f'''<!doctype html><html><head><meta charset="utf-8"><base href="file://{D}/"><style>{FONTS}</style></head><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 70% 55% at 68% 48%,rgba(62,230,196,.30),transparent 70%),linear-gradient(180deg,#071a14,#03100b)"></div>
<div style="position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.035) 0 60px,transparent 60px 140px)"></div>
<svg width="1080" height="1350" style="position:absolute;inset:0"><g fill="none" stroke="rgba(255,255,255,.13)" stroke-width="3"><path d="M-200 1350 L380 930 L700 930 L1280 1350"/><path d="M540 930 L540 1350"/><ellipse cx="540" cy="1080" rx="250" ry="70"/><path d="M200 1350 L430 1010 L650 1010 L880 1350"/></g></svg>
<div style="position:absolute;right:-20px;top:300px;font:800 {520 if rank<10 else 400}px/0.8 B;color:transparent;-webkit-text-stroke:3px rgba(62,230,196,.28)">{big}</div>
<div style="position:absolute;left:70px;top:70px"><div style="font:700 22px I;letter-spacing:7px;color:#cfe"><img src="wlogo.png" style="height:44px;vertical-align:-12px;margin-right:12px">WCG eFOOTBALL CLUB</div>
<div style="font:800 128px/0.86 B;text-transform:uppercase;margin-top:22px">Player of<br>the <span style="color:{T}">week</span></div>
<div style="display:inline-flex;margin-top:22px;border:2px solid {T};border-radius:999px;overflow:hidden;font:800 34px B;letter-spacing:1px"><span style="background:{T};color:#04241c;padding:6px 20px">RANK #{rank}</span><span style="padding:6px 20px">{H.escape(week.upper())}</span></div></div>
{pic}
<div style="position:absolute;left:70px;top:490px;width:360px">
<div style="font:800 180px/0.85 B;color:{T}">{fmt(p["pts"])}</div><div style="font:700 24px I;letter-spacing:6px;margin:6px 0 10px">POINTS</div>{sh}</div>
<div style="position:absolute;left:0;right:0;bottom:110px;height:300px;background:linear-gradient(transparent,rgba(3,16,11,.95) 45%)"></div>
<div style="position:absolute;left:70px;right:70px;bottom:150px">
<div style="font:600 20px I;color:#bfe;margin-bottom:6px">{H.escape(src)}</div>
<div style="font:800 {fs}px/0.95 B,sans-serif;text-transform:uppercase;white-space:nowrap">{H.escape(name)}</div></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:#D71920;clip-path:polygon(0 35%,100% 0,100% 100%,0 100%);display:flex;align-items:flex-end;justify-content:space-between;padding:0 70px 26px">
<b style="font:800 38px B;letter-spacing:2px">PROUD TO BE WCG</b><span style="font:600 22px I;background:rgba(0,0,0,.25);padding:8px 20px;border-radius:99px">wcgefootball.com</span></div>
</body></html>'''
    return k, h

rows = []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
    tmp = os.path.join(D, '_card.html')
    for i, p in enumerate(S['players']):
        k, h = card(p, i)
        open(tmp, 'w').write(h); pg.goto('file://' + tmp); pg.wait_for_timeout(500)
        png = os.path.join(D, '_card.png'); pg.screenshot(path=png)
        from PIL import Image
        Image.open(png).convert('RGB').save(os.path.join(outdir, k + '.jpg'), quality=93, progressive=True, subsampling=0)
        played, w, d, l, goals, mo = nums(p)
        rows.append([p['n'], week, i + 1, p['pts'], f'{played}P · {w}W {d}D {l}L · {goals} goals' + (f' · {mo} MOTM' if mo else ''), f'potw/cards/{date}/{k}.jpg'])
        print('card', i + 1, p['n'], k)
    b.close()
    for f in ('_card.html', '_card.png'):
        try: os.remove(os.path.join(D, f))
        except OSError: pass

if '--no-index' not in sys.argv:
    ix = os.path.join(R, 'index.html'); s = open(ix).read()
    a = s.find('/*POTWP-START*/'); z = s.find('/*POTWP-END*/')
    blk = s[a:z]; m = re.search(r'window\.POTWP=(\[.*\]);', blk, re.S)
    old = json.loads(m.group(1)) if m else []
    old = [r for r in old if r[1] != week]
    weeks = []
    for r in rows + old:
        if r[1] not in weeks: weeks.append(r[1])
    keep = [r for r in rows + old if r[1] in weeks[:8]]
    new = ('/*POTWP-START*/ /* individual Player of the Week cards, newest week first: [squad name, week, rank, points, line, image] */\nwindow.POTWP='
           + json.dumps(keep, ensure_ascii=False).replace('],[', '],\n[') + ';')
    s = s[:a] + new + s[z:]; open(ix, 'w').write(s); print('POTWP updated:', len(keep), 'cards,', len(weeks[:8]), 'weeks')
