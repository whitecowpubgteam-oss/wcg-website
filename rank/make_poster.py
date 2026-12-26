"""WCG Club Rank group poster (top 8 of the PPD) for Facebook, in the Crest card theme.
Usage (repo root): python3 tools/rank/make_poster.py [out.jpg]
Reads RAW + the period from index.html, cut-outs from tools/potw/cut or tools/stars/cut (else site photo).
Default output: rank/<slug>/poster.jpg (1080x1350) and poster-full.jpg (2160x2700).
"""
import os, re, sys, html as H, unicodedata
from playwright.sync_api import sync_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, '..', '..'))
s = open(os.path.join(R, 'index.html')).read()
per = re.search(r'Player Performance Database 3\.0 · ([^<]+)</p>', s).group(1).strip()
PER = re.sub(r'\b(JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER)\b', lambda m: m.group(1)[:3], per.upper().replace(' TO ', ' – '))
slug = re.sub(r'[^a-z0-9]+', '-', per.lower()).strip('-')
i = s.find('const RAW=`'); j = s.find('`', i + 11)
rows = [l.split('|') for l in s[i + 11:j].strip().split('\n') if l.strip()]
rows.sort(key=lambda r: -float(r[1])); total = len(rows); top = rows[:8]
key = lambda n: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower())
RED = '#e11b22'; MAR = '#7a0a0e'

def cut_for(n):
    for k in (key(n), key(n).replace('al', '', 1)):
        for c in (os.path.join(R, 'tools', 'potw', 'cut', k + '.png'), os.path.join(R, 'tools', 'stars', 'cut', k + '.webp')):
            if os.path.exists(c): return c
    return None

def pic(n, style):
    c = cut_for(n)
    if c: return f'<img src="file://{c}" style="{style}">'
    return f'<div style="{style};display:grid;place-items:end center"><div style="width:70%;aspect-ratio:1;border-radius:50%;background:#1b1b1f;border:8px solid {RED};display:grid;place-items:center;font:800 120px B;color:#fff">{H.escape(n[:1])}</div></div>'

def plate(r, rk, w, big):
    fs = 44 if big else 34
    nm = H.escape(r[0].upper())
    return (f'<div style="width:{w}px;background:#0d0d0f;border-top:6px solid {RED};border-radius:12px;padding:{14 if big else 10}px 10px;text-align:center;box-shadow:0 14px 30px rgba(0,0,0,.35)">'
            f'<div style="font:800 {fs}px/1 B;color:#fff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{nm}</div>'
            f'<div style="font:800 {30 if big else 24}px/1.1 B;color:{RED};margin-top:4px">{float(r[1]):.2f} PTS</div>'
            f'<div style="font:600 {15 if big else 13}px I;color:#aab;margin-top:3px">{r[3]} played · {r[4]} wins · {r[7]} goals</div></div>')

def badge(rk, size):
    return (f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:#111;border:{size//12}px solid {RED};box-shadow:0 0 0 4px #fff,0 8px 20px rgba(0,0,0,.4);'
            f'display:grid;place-items:center;font:800 {int(size*0.5)}px/1 B;color:#fff">#{rk}</div>')

# podium: #2 left, #1 centre, #3 right
pod = ''
for rk, cx, ph, w in ((2, 210, 420, 320), (3, 870, 420, 320), (1, 540, 470, 380)):
    r = top[rk - 1]; big = rk == 1; bot = 840
    pod += (f'<div style="position:absolute;left:{cx - w // 2}px;top:{bot - ph - 60}px;width:{w}px;height:{ph}px;z-index:{5 if big else 3}">'
            + pic(r[0], f'position:absolute;left:50%;bottom:0;transform:translateX(-50%);height:{ph}px;max-width:{w + 60}px;object-fit:contain;-webkit-mask:linear-gradient(#000 85%,transparent)')
            + f'<div style="position:absolute;left:{-10 if not big else -20}px;top:{30 if big else 40}px">{badge(rk, 110 if big else 84)}</div></div>'
            + f'<div style="position:absolute;left:{cx - w // 2}px;top:{bot - 70}px;z-index:{6 if big else 4}">{plate(r, rk, w, big)}</div>')

# row #4-#8
tiles = ''
for k in range(3, 8):
    r = top[k]
    c = cut_for(r[0])
    face = (f'<img src="file://{c}" style="position:absolute;left:50%;top:6px;transform:translateX(-50%);height:300px">' if c else
            f'<div style="position:absolute;inset:0;display:grid;place-items:center;font:800 90px B;color:#fff">{H.escape(r[0][:1])}</div>')
    tiles += (f'<div style="width:182px">'
              f'<div style="position:relative;height:170px;border-radius:14px 14px 0 0;overflow:hidden;background:radial-gradient(circle at 50% 40%,#3a0a0d,#141416 75%);border:2px solid #2a2a30;border-bottom:0">{face}'
              f'<div style="position:absolute;left:8px;top:8px">{badge(k + 1, 54)}</div></div>'
              f'<div style="background:#1b1b1f;border-top:5px solid {RED};border-radius:0 0 14px 14px;padding:9px 6px;text-align:center">'
              f'<div style="font:800 {min(27, int(168 / (0.5 * max(len(r[0]), 1))))}px/27px B;color:#fff;white-space:nowrap">{H.escape(r[0].upper())}</div>'
              f'<div style="font:800 21px/1.15 B;color:{RED};margin-top:3px">{float(r[1]):.2f} PTS</div>'
              f'<div style="font:600 12px I;color:#aab;margin-top:2px">{r[3]}P · {r[4]}W · {r[7]}G</div></div></div>')

doc = f'''<!doctype html><html><head><meta charset="utf-8"><base href="file://{D}/"><style>
@font-face{{font-family:B;src:url(barlowcondensed-800-normal.ttf.woff2)}}
@font-face{{font-family:I;src:url(inter-wght-normal.ttf.woff2);font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;font-family:I,sans-serif;position:relative;background:#f2f2f3}}</style></head><body>
<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#fff,#e2e3e6 72%)"></div>
<div style="position:absolute;left:0;right:0;top:470px;height:200px;background:{MAR}"></div>
<img src="emblem.png" style="position:absolute;left:290px;top:230px;height:560px;opacity:.12">
<div style="position:absolute;left:0;right:0;top:44px;text-align:center;z-index:10">
 <div style="display:inline-flex;align-items:center;gap:14px"><img src="emblem.png" style="height:70px"><div style="font:800 24px/1.05 B;letter-spacing:3px;color:#111;text-align:left">WCG<br>eFOOTBALL CLUB</div></div>
 <div style="font:800 104px/0.95 B;color:#111;margin-top:14px">WCG <span style="color:{RED}">CLUB RANK</span></div>
 <div style="display:inline-block;margin-top:12px;background:#111;color:#fff;font:800 30px/1 B;letter-spacing:4px;padding:10px 26px;border-radius:99px;border:3px solid {RED}">TOP 8 · {H.escape(PER)}</div>
</div>
{pod}
<div style="position:absolute;left:0;right:0;top:880px;bottom:0;background:#0d0d0f;clip-path:polygon(0 36px,100% 0,100% 100%,0 100%)"></div>
<div style="position:absolute;left:40px;right:40px;top:935px;display:flex;justify-content:space-between">{tiles}</div>
<div style="position:absolute;left:0;right:0;top:1222px;text-align:center;font:700 19px I;color:#dde;letter-spacing:.5px">🎉 Congratulations! Download your personal Club Rank card on your profile at <b style="color:#fff">wcgefootball.com</b></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:62px;background:{MAR};display:flex;justify-content:space-between;align-items:center;padding:0 50px;font:700 17px I;letter-spacing:3px;color:#fff"><span>PLAYER PERFORMANCE DATABASE 3.0 · {total} PLAYERS RANKED</span><span>wcgefootball.com</span></div>
</body></html>'''
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, 'rank', slug, 'poster.jpg')
tmp = os.path.join(D, '_poster.html'); png = os.path.join(D, '_poster.png')
open(tmp, 'w').write(doc)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
    pg.goto('file://' + tmp); pg.wait_for_timeout(1200); pg.screenshot(path=png); b.close()
im = Image.open(png).convert('RGB')
im.save(os.path.splitext(out)[0] + '-full.jpg', quality=93, progressive=True, subsampling=0)
im.resize((1080, 1350), Image.LANCZOS).save(out, quality=88, progressive=True)
for f in (tmp, png): os.remove(f)
print('saved', out)
