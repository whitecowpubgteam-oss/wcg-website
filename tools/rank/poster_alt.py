"""Alternative Club Rank top-8 group posters. Usage: python3 tools/rank/poster_alt.py <B|C|D> [out.jpg] [scale=2]
B = stadium team photo (like the Stars poster), C = equal 2x4 card grid, D = one-row line-up with a scoreboard.
"""
import os, re, sys, html as H, unicodedata
from playwright.sync_api import sync_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, '..', '..'))
STY = sys.argv[1].upper()
s = open(os.path.join(R, 'index.html')).read()
per = re.search(r'Player Performance Database 3\.0 · ([^<]+)</p>', s).group(1).strip()
PER = re.sub(r'\b(JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER)\b', lambda m: m.group(1)[:3], per.upper().replace(' TO ', ' – '))
slug = re.sub(r'[^a-z0-9]+', '-', per.lower()).strip('-')
i = s.find('const RAW=`'); j = s.find('`', i + 11)
rows = [l.split('|') for l in s[i + 11:j].strip().split('\n') if l.strip()]
rows.sort(key=lambda r: -float(r[1])); total = len(rows); T = rows[:8]
key = lambda n: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower())
RED = '#e11b22'; MAR = '#7a0a0e'; GOLD = '#ffd23f'
def cut(n):
    for k in (key(n), key(n).replace('al', '', 1)):
        for c in (os.path.join(R, 'tools', 'potw', 'cut', k + '.png'), os.path.join(R, 'tools', 'stars', 'cut', k + '.webp')):
            if os.path.exists(c): return 'file://' + c
    return ''
def img(n, st):
    c = cut(n)
    return f'<img src="{c}" style="{st}">' if c else f'<div style="{st};display:grid;place-items:center;font:800 90px B;color:#fff">{H.escape(n[:1])}</div>'
nm = lambda r: H.escape(r[0].upper())
pts = lambda r: f'{float(r[1]):.2f}'
CSS = ('@font-face{font-family:B;src:url(barlowcondensed-800-normal.ttf.woff2)}@font-face{font-family:I;src:url(inter-wght-normal.ttf.woff2);font-weight:100 900}'
       '*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;font-family:I,sans-serif;position:relative}'
       '.mk{-webkit-mask:linear-gradient(#000 84%,transparent);filter:drop-shadow(0 10px 18px rgba(0,0,0,.55))}')
brand = '<div style="display:inline-flex;align-items:center;gap:12px"><img src="emblem.png" style="height:58px"><span style="font:800 22px/1.05 B;letter-spacing:3px;text-align:left;color:{c}">WCG<br>eFOOTBALL CLUB</span></div>'
foot = f'<div style="position:absolute;left:0;right:0;bottom:0;height:58px;background:{MAR};display:flex;justify-content:space-between;align-items:center;padding:0 46px;font:700 16px I;letter-spacing:3px;color:#fff;z-index:40"><span>PLAYER PERFORMANCE DATABASE 3.0 · {total} PLAYERS RANKED</span><span>wcgefootball.com</span></div>'

if STY == 'B':  # stadium team photo
    body = ('<div style="position:absolute;inset:0;background:radial-gradient(ellipse 80% 55% at 50% 52%,#c4141f 0%,#7a0a12 40%,#2a0507 75%,#120203)"></div>'
            '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 55%,rgba(255,255,255,.06) 0 3deg,transparent 3deg 10deg);-webkit-mask:radial-gradient(circle at 50% 55%,#000,transparent 65%)"></div>'
            f'<div style="position:absolute;top:36px;left:0;right:0;text-align:center;z-index:30">{brand.format(c="#fff")}'
            f'<div style="font:800 120px/.88 B;color:{GOLD};margin-top:10px;text-shadow:0 6px 0 #7a0a12,0 12px 30px rgba(0,0,0,.5)">CLUB RANK</div>'
            f'<div style="font:800 58px/1 B;color:#fff;letter-spacing:2px;text-shadow:0 5px 0 #4a060b">TOP 8 · {H.escape(PER)}</div></div>')
    back = [(4, 135), (5, 345), (6, 735), (7, 945)]  # index, centre x
    front = [(1, 225), (0, 540), (2, 855)]
    for k, cx in back:
        body += f'<div style="position:absolute;left:{cx-140}px;top:400px;width:280px;height:420px;display:flex;justify-content:center;align-items:flex-end;z-index:3">{img(T[k][0], "max-height:420px;max-width:290px;object-fit:contain").replace("<img ", "<img class=mk ")}</div>'
    body += f'<div style="position:absolute;left:340px;top:390px;width:400px;height:420px;display:flex;justify-content:center;align-items:flex-end;z-index:2">{img(T[3][0], "max-height:400px;object-fit:contain").replace("<img ", "<img class=mk ")}</div>'
    for k, cx in front:
        h = 560 if k == 0 else 500
        body += f'<div style="position:absolute;left:{cx-200}px;top:{1090-h}px;width:400px;height:{h}px;display:flex;justify-content:center;align-items:flex-end;z-index:{8 if k==0 else 6}">{img(T[k][0], f"max-height:{h}px;max-width:430px;object-fit:contain").replace("<img ", "<img class=mk ")}</div>'
    body += '<div style="position:absolute;left:0;right:0;top:960px;height:160px;background:linear-gradient(transparent,rgba(40,3,6,.95));z-index:9"></div>'
    tag = lambda r, k, x, y, big: (f'<div style="position:absolute;left:{x}px;top:{y}px;transform:translateX(-50%);text-align:center;white-space:nowrap;z-index:20">'
            f'<b style="display:block;font:800 {30 if big else 24}px/1 B;color:#fff;background:#111;padding:6px 12px 5px;border-radius:4px 4px 0 0;border-bottom:3px solid {GOLD}">#{k+1} {nm(r)}</b>'
            f'<span style="display:block;font:800 {16 if big else 14}px/1 B;letter-spacing:.12em;color:#1b1206;background:{GOLD};padding:5px 8px;border-radius:0 0 4px 4px">{pts(r)} PTS</span></div>')
    for k, cx in back: body += tag(T[k], k, cx, 338, False)
    body += tag(T[3], 3, 540, 318, False)
    for k, cx in front: body += tag(T[k], k, cx, 1040 if k else 1050, k == 0)
    body += (f'<div style="position:absolute;left:0;right:0;bottom:58px;height:170px;background:linear-gradient(180deg,#d71920,#8e0d14);clip-path:polygon(0 25%,50% 0,100% 25%,100% 100%,0 100%);z-index:30;text-align:center;padding-top:52px">'
             f'<div style="font:800 46px/1 B;color:{GOLD};text-shadow:0 3px 0 #5c070c">CONGRATULATIONS, TOP 8!</div><div style="font:800 24px/1 B;color:#fff;letter-spacing:.06em;margin-top:8px">DOWNLOAD YOUR CLUB RANK CARD ON WCGEFOOTBALL.COM</div></div>')
elif STY == 'C':  # equal grid
    body = (f'<div style="position:absolute;inset:0;background:#0d0d0f"></div><div style="position:absolute;left:0;right:0;top:0;height:300px;background:linear-gradient(160deg,{MAR},#2a0507)"></div>'
            '<img src="emblem.png" style="position:absolute;right:-60px;top:-40px;height:380px;opacity:.12">'
            f'<div style="position:absolute;left:50px;top:42px">{brand.format(c="#fff")}<div style="font:800 100px/.9 B;color:#fff;margin-top:14px">WCG <span style="color:{RED}">CLUB RANK</span></div>'
            f'<div style="font:800 34px/1 B;color:{GOLD};letter-spacing:4px;margin-top:8px">TOP 8 PLAYERS · {H.escape(PER)}</div></div>')
    g = ''
    for k, r in enumerate(T):
        fs = min(34, int(214 / (0.5 * max(len(r[0]), 1))))
        g += (f'<div style="position:relative;height:440px;border-radius:16px;overflow:hidden;background:radial-gradient(circle at 50% 35%,#5a0b10,#18181c 72%);border:2px solid {"#ffd23f" if k==0 else "#2b2b31"}">'
              + img(r[0], 'position:absolute;left:50%;bottom:112px;transform:translateX(-50%);height:330px;max-width:118%;object-fit:contain;-webkit-mask:linear-gradient(#000 85%,transparent)')
              + f'<div style="position:absolute;left:10px;top:10px;width:62px;height:62px;border-radius:50%;background:#111;border:5px solid {GOLD if k==0 else RED};display:grid;place-items:center;font:800 30px B;color:#fff">#{k+1}</div>'
              f'<div style="position:absolute;left:0;right:0;bottom:0;height:112px;background:#111;border-top:5px solid {GOLD if k==0 else RED};text-align:center;padding-top:12px">'
              f'<div style="font:800 {fs}px/34px B;color:#fff;white-space:nowrap">{nm(r)}</div><div style="font:800 25px/1.1 B;color:{RED}">{pts(r)} PTS</div>'
              f'<div style="font:600 12px I;color:#aab">{r[3]}P · {r[4]}W · {r[2]}% · {r[7]}G</div></div></div>')
    body += f'<div style="position:absolute;left:40px;right:40px;top:330px;display:grid;grid-template-columns:repeat(4,1fr);gap:14px">{g}</div>'
    body += f'<div style="position:absolute;left:0;right:0;bottom:70px;text-align:center;font:700 18px I;color:#dde">🎉 Congratulations! Download your Club Rank card on your profile at <b style="color:#fff">wcgefootball.com</b></div>'
else:  # D line-up + scoreboard
    body = ('<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 38%,#fff,#dfe0e3 70%)"></div>'
            f'<div style="position:absolute;left:0;right:0;top:330px;height:640px;background:linear-gradient(180deg,{MAR},#4a0609)"></div><img src="emblem.png" style="position:absolute;left:300px;top:300px;height:480px;opacity:.12">'
            f'<div style="position:absolute;top:36px;left:0;right:0;text-align:center">{brand.format(c="#111")}<div style="font:800 100px/.92 B;color:#111;margin-top:10px">WCG <span style="color:{RED}">CLUB RANK</span></div>'
            f'<div style="display:inline-block;margin-top:10px;background:#111;color:#fff;font:800 28px/1 B;letter-spacing:4px;padding:9px 24px;border-radius:99px;border:3px solid {RED}">TOP 8 · {H.escape(PER)}</div></div>')
    import numpy as np
    def head(n):
        c = cut(n)[7:]
        if not c: return None
        A = np.array(Image.open(c).convert('RGBA'))[:, :, 3] > 128; Hh, Ww = A.shape
        t = int(np.where(A.any(1))[0][0]); best = (0, 0, 0)
        for f_ in (0.04, 0.08, 0.12):
            xs = np.where(A[min(Hh - 1, int(t + f_ * Hh))])[0]
            if len(xs) and xs[-1] - xs[0] > best[0]: best = (xs[-1] - xs[0], xs[0], xs[-1])
        return c, Ww, Hh, t, best[0], (best[1] + best[2]) / 2
    ranks = [6, 4, 2, 0, 1, 3, 5, 7]          # slot -> index in T (rank-1)
    front = {0: True, 1: False, 2: False, 3: True, 4: True, 5: False, 6: False, 7: True}
    for slot, k in enumerate(ranks):
        x = 67.5 + 135 * slot; fr = front[k]
        hw = 150 if k == 0 else (140 if fr else 132); ty = 540 if fr else 345
        h = head(T[k][0]); z = 20 if fr else 10
        if h:
            c, Ww, Hh, t, w, cx = h; sc = hw / w * {'fazlerabby': 0.82, 'prothamsarker': 0.92}.get(key(T[k][0]), 1)
            body += (f'<img class=mk src="file://{c}" style="position:absolute;left:{x - cx * sc:.1f}px;top:{ty - t * sc:.1f}px;width:{Ww * sc:.1f}px;z-index:{z}">')
            fb = ty + hw * 1.45
        else:
            body += f'<div style="position:absolute;left:{x-60}px;top:{ty}px;width:120px;height:150px;border-radius:50%;background:#1b1b1f;z-index:{z}"></div>'; fb = ty + 170
        bs = 62 if k == 0 else 50
        body += (f'<div style="position:absolute;left:{x - bs / 2:.1f}px;top:{fb + (38 if fr else 16):.1f}px;width:{bs}px;height:{bs}px;border-radius:50%;background:#111;border:4px solid {GOLD if k==0 else RED};display:grid;place-items:center;'
                 f'font:800 {28 if k==0 else 23}px B;color:#fff;box-shadow:0 0 0 3px #fff,0 6px 14px rgba(0,0,0,.45);z-index:{z + 1}">#{k+1}</div>')
    sb = ''
    for k, r in enumerate(T):
        sb += (f'<div style="display:flex;align-items:center;gap:10px;height:58px;background:{"#1d1608" if k==0 else "#18181c"};border-left:5px solid {GOLD if k==0 else RED};border-radius:7px;padding:0 12px">'
               f'<span style="font:800 30px/1 B;color:{GOLD if k==0 else RED};width:44px">#{k+1}</span><span style="flex:1;min-width:0"><b style="display:block;font:800 {min(25, int(250 / (0.5 * max(len(r[0]), 1))))}px/1.05 B;color:#fff;white-space:nowrap">{nm(r)}</b>'
               f'<span style="display:block;font:600 11px I;color:#aab;margin-top:2px">{r[3]} played · {r[4]} wins · {r[7]} goals</span></span><span style="font:800 28px/1 B;color:#fff">{pts(r)}<small style="font:700 10px I;letter-spacing:1.5px;color:#aab;margin-left:4px">PTS</small></span></div>')
    body += ('<div style="position:absolute;left:0;right:0;top:950px;bottom:0;background:#0d0d0f;clip-path:polygon(0 26px,100% 0,100% 100%,0 100%);z-index:40;box-shadow:0 -10px 30px rgba(0,0,0,.5)"></div>'
             f'<div style="position:absolute;left:44px;right:44px;top:982px;display:grid;grid-template-columns:1fr 1fr;gap:8px 14px;z-index:41">{sb}</div>'
             f'<div style="position:absolute;left:0;right:0;top:1256px;text-align:center;font:700 17px I;color:#dde;z-index:41">🎉 Congratulations! Download your Club Rank card at <b style="color:#fff">wcgefootball.com</b></div>')
doc = f'<!doctype html><html><head><meta charset="utf-8"><base href="file://{D}/"><style>{CSS}</style></head><body>{body}{foot}</body></html>'
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(R, 'rank', slug, f'poster-{STY.lower()}.jpg')
sc = int(sys.argv[3]) if len(sys.argv) > 3 else 2
tmp = os.path.join(D, f'_alt{STY}.html'); png = tmp[:-5] + '.png'; open(tmp, 'w').write(doc)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=sc)
    pg.goto('file://' + tmp); pg.wait_for_timeout(1000); pg.screenshot(path=png); b.close()
Image.open(png).convert('RGB').save(out, quality=90, progressive=True, subsampling=0)
os.remove(tmp); os.remove(png); print('saved', out)
