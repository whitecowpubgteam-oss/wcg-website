"""Paste into COMPOSIO_REMOTE_WORKBENCH. Set IDS = ids from tools/cobeg/players.json (space separated).
Prints one line per player: id|rank|played wins win% goals|MOTM (COBEG's own Man of the Match total, only in the page's HTML). Save the lines, turn them into
[{"id":..,"n":"","rk":..,"st":[played,wins,win%,goals],"motm":N}] and run tools/cobeg/update.py <json> <YYYY-MM-DD>."""
import re, time, io, contextlib
from concurrent.futures import ThreadPoolExecutor
IDS = "".split()
def md(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'markdown' and isinstance(v, str): return v
            x = md(v)
            if x: return x
def htm(o):
    if isinstance(o, dict):
        if isinstance(o.get('html'), str): return o['html']
        for v in o.values():
            x = htm(v)
            if x: return x
MO = {}
def one(i):
    try:
        r, e = run_composio_tool('FIRECRAWL_SCRAPE', {'url': f'https://cobegbd.com/player/{i}/?v={int(time.time())}', 'formats': ['markdown', 'html'], 'waitFor': 5000, 'onlyMainContent': True})
        m = re.search(r'(?i)<small>Man of the match</small></dt><dd[^>]*><strong>([\d,]+)', htm(r) or '')
        if m: MO[i] = m.group(1).replace(',', '')
        return i, md(r) or ''
    except Exception: return i, ''
with contextlib.redirect_stdout(io.StringIO()):
    with ThreadPoolExecutor(12) as ex: MD = dict(ex.map(one, IDS))
bad = []
for i, t in MD.items():
    rk = re.search(r'^#(\d+)\s*$', t, re.M)
    st = re.search(r'([\d,]+) played \| ([\d,]+) wins \| ([\d.]+)% win rate \| ([\d,]+) goals', t.replace('\\', ''))
    if st: print(f"{i}|{rk.group(1) if rk else ''}|{' '.join(x.replace(',', '') for x in st.groups())}|{MO.get(i, '')}")
    else: bad.append(i)
print('failed:', bad)
print('no MOTM read (old total stays):', [i for i in IDS if i not in MO])
