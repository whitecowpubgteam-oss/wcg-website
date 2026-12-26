"""Refresh COBEG all-time stats (CBALL) in index.html and record new win milestones (CBMS).

1. Scrape every WCG player page on COBEG (public stats only, never UIDs/devices). The squad list is
   https://cobegbd.com/club/1163?tab=squad ; known player ids + site names are in tools/cobeg/players.json.
   With Composio: run_composio_tool('FIRECRAWL_SCRAPE', {'url': f'https://cobegbd.com/player/{id}/',
   'formats': ['markdown'], 'waitFor': 5000, 'onlyMainContent': True}) for each id, and parse
     name  = first line '# <name>'
     rank  = line '#<n>'
     stats = '<P> played | <W> wins | <X>% win rate | <G> goals for'
     town  = '[Wcg Efootball Club](https://cobegbd.com/club/1163/) | <Town> | Bangladesh'
   Save a JSON list: [{"id": "...", "n": name, "rk": "1681", "st": ["261","139","59.8","599"], "loc": "Khulna"}, ...]
2. python3 tools/cobeg/update.py scraped.json [YYYY-MM-DD]
   - Rows are matched to site names by COBEG id (players.json). A new id is added with its COBEG name
     (add it to players.json with the squad name if it differs).
   - A milestone is recorded when a player's wins pass a multiple of 50 (100, 150, 200, ...) since the
     last refresh: CBMS gets [site name, milestone, date, played, wins, goals, rank].
   - Players who left the club (WCG_LEFT in index.html) are skipped.
"""
import json, re, sys, os, datetime
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(R, 'index.html'); PJ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'players.json')
data = json.load(open(sys.argv[1]))
day = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
s = open(P).read()
old = json.loads(re.search(r'const CBALL=(?:window\.CBALL=)?(\[.*?\]);/\*CBALL-END', s, re.S).group(1))
ms = json.loads(re.search(r'window\.CBMS=(\[.*?\]);/\*CBMS-END', s, re.S).group(1))
left = json.loads(re.search(r'window\.WCG_LEFT=(\[[^\]]*\])', s).group(1))
key = lambda n: re.sub(r'[^a-z]', '', n.lower())
ids = {p['id']: p['name'] for p in json.load(open(PJ))}
byname = {r[0]: r for r in old}
new = []
for d in data:
    if not d.get('st'): continue
    n = ids.get(d['id']) or d['n']
    if any(key(n).startswith(l) or key(n) == l for l in left): continue
    P_, W, X, G = d['st']
    row = [n, d.get('loc') or (byname.get(n) or [0, ''])[1], int(P_), int(W), int(G), (X.rstrip('0').rstrip('.') if '.' in X else X) + '%', '#' + str(d.get('rk') or '')]
    o = byname.get(n)
    mv = d.get('motm') if d.get('motm') is not None else (o[7] if o and len(o) > 7 else None)   # MOTM: keep the old total if it wasn't scraped
    if mv is not None: row.append(max(int(mv), o[7] if o and len(o) > 7 else 0))
    if o:
        for t in range(50, 2001, 50):
            if o[3] < t <= row[3] and not any(m[0] == n and m[1] == t for m in ms):
                ms.append([n, t, day, row[2], row[3], row[4], row[6]]); print('MILESTONE', n, t)
    new.append(row)
seen = {r[0] for r in new}
new += [r for r in old if r[0] not in seen]          # keep players a scrape missed
new.sort(key=lambda r: -r[3])
ms.sort(key=lambda m: m[2], reverse=True)
s = re.sub(r'const CBALL=(?:window\.CBALL=)?\[.*?\];/\*CBALL-END', lambda m: 'const CBALL=window.CBALL=' + json.dumps(new, ensure_ascii=False) + ';/*CBALL-END', s, flags=re.S)
s = re.sub(r'window\.CBMS=\[.*?\];/\*CBMS-END', lambda m: 'window.CBMS=' + json.dumps(ms, ensure_ascii=False) + ';/*CBMS-END', s, flags=re.S)
s = re.sub(r'(/\* COBEG all-time per player \(public stats from cobegbd\.com WCG squad, )[^)]*\)', lambda m: m.group(1) + datetime.date.fromisoformat(day).strftime('%-d %b %Y') + ')', s)
open(P, 'w').write(s)
print('CBALL rows:', len(new), '· milestones total:', len(ms))

# new win milestone (50, 100, 150 ...) = new poster on the player's profile (tools/milestone, design K)
import subprocess,sys as _s
subprocess.run([_s.executable,'tools/milestone/make.py','--publish'],check=False)
print('LOOK at any new poster in milestones/ before pushing; put it in News, and in the home slider only for 200+ wins')
