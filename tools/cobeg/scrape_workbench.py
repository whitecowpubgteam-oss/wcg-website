"""Paste into COMPOSIO_REMOTE_WORKBENCH. Set IDS = ids from tools/cobeg/players.json (space separated).
Prints one line per player: id|rank|played wins win% goals. Save the lines, turn them into
[{"id":..,"n":"","rk":..,"st":[played,wins,win%,goals]}] and run tools/cobeg/update.py <json> <YYYY-MM-DD>."""
import re, time, io, contextlib
from concurrent.futures import ThreadPoolExecutor
IDS = "".split()
def md(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'markdown' and isinstance(v, str): return v
            x = md(v)
            if x: return x
def one(i):
    try:
        r, e = run_composio_tool('FIRECRAWL_SCRAPE', {'url': f'https://cobegbd.com/player/{i}/?v={int(time.time())}', 'formats': ['markdown'], 'waitFor': 5000, 'onlyMainContent': True})
        return i, md(r) or ''
    except Exception: return i, ''
with contextlib.redirect_stdout(io.StringIO()):
    with ThreadPoolExecutor(12) as ex: MD = dict(ex.map(one, IDS))
bad = []
for i, t in MD.items():
    rk = re.search(r'^#(\d+)\s*$', t, re.M)
    st = re.search(r'([\d,]+) played \| ([\d,]+) wins \| ([\d.]+)% win rate \| ([\d,]+) goals', t.replace('\\', ''))
    if st: print(f"{i}|{rk.group(1) if rk else ''}|{' '.join(x.replace(',', '') for x in st.groups())}")
    else: bad.append(i)
print('failed:', bad)
