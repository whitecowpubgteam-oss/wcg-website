#!/usr/bin/env python3
"""WCG website: automatic data update (GitHub Actions, see .github/workflows/data-update.yml).

Reads the 7 community sites (public pages only, no login, no key), compares them with the numbers in index.html and
writes only what changed. DATA ONLY: it replaces the values inside the marked data blocks, never design, app or login code.

  python3 .github/scripts/update_data.py            write the changes to index.html
  python3 .github/scripts/update_data.py --dry-run  only say what would change

Safety: every community is its own step. If a site is down, or a number looks wrong (wins or matches went down, more than
doubled, the same player twice), nothing of that section is written and the old numbers stay.
"""
import concurrent.futures as cf, datetime as dt, gzip, html, json, os, re, sys, time, unicodedata, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PAGE = os.path.join(ROOT, 'index.html')
IDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'players.json'), encoding='utf-8'))
DRY = '--dry-run' in sys.argv
BD = dt.timezone(dt.timedelta(hours=6))
NOW = dt.datetime.now(BD)
TODAY = NOW.date().isoformat()
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
EFCOB_CLUB = 'zofox49hx7drt6eeyanurbk8'
TTSBD_CLUB = 'a26ea437-578d-453a-9102-eda06021d901'
BACK = 21                       # new results are taken from this many days before the newest one we already have
UNDATED = 4                     # GKEC lists 90 matches without a date: show only the next few

class Skip(Exception): """the site cannot be read now"""
class Odd(Exception): """a number looks wrong: this section is not written"""

rep = {'changes': [], 'skipped': [], 'odd': [], 'milestones': [], 'review': [], 'same': [], 'ok': []}

# ---------- small helpers ----------
def get(url, js=False, tries=3):
    err = ''
    for n in range(tries):
        try:
            q = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; club-stats-updater)', 'Accept': 'application/json' if js else 'text/html,*/*', 'Accept-Encoding': 'gzip'})
            with urllib.request.urlopen(q, timeout=60) as r:
                b = r.read()
                if r.headers.get('Content-Encoding') == 'gzip': b = gzip.decompress(b)
            t = b.decode('utf-8', 'replace')
            return json.loads(t) if js else t
        except Exception as e:
            err = f'{type(e).__name__} {e}'[:120]
            time.sleep(3 * (n + 1))
    raise Skip(f'{url.split("/")[2]} did not answer ({err})')

key = lambda n: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', str(n)).lower()) or str(n).strip()
long = lambda iso: '{0.day} {0:%B} {0.year}'.format(dt.date.fromisoformat(iso))
short = lambda iso: '{} {} {}'.format(int(iso[8:]), MON[int(iso[5:7]) - 1], iso[:4])
clean = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
def unshort(t):
    m = re.search(r'(\d{1,2}) ([A-Z][a-z]{2})[a-z]*,? (\d{4})', t)
    return f'{m[3]}-{MON.index(m[2]) + 1:02}-{int(m[1]):02}' if m else ''
pct = lambda x: f'{x:.1f}'.rstrip('0').rstrip('.') + '%'
BN = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')

def rows_of(page):  # table rows of a page as lists of plain text
    return [[clean(c) for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', r, re.S)] for r in re.findall(r'<tr[^>]*>(.*?)</tr>', page, re.S)]

def safe(v):  # text from other sites must never carry code into our page
    if isinstance(v, str): return re.sub(r'\s+', ' ', re.sub(r'[<>`\\\x00-\x1f]', '', v).replace('"', "'")).strip()
    if isinstance(v, (list, tuple)): return [safe(x) for x in v]
    return {k: safe(x) for k, x in v.items()} if isinstance(v, dict) else v

# ---------- the data blocks inside index.html ----------
class Page:
    def __init__(s, t): s.t = t
    def block(s, n):
        a, b = s.t.find(f'/*{n}-START*/'), s.t.find(f'/*{n}-END*/')
        if a < 0 or b < a: raise Odd(f'data block {n} not found in index.html')
        return a, b
    def _span(s, a, b, opener):                   # [ ... ] after the opener, text in quotes is respected
        m = re.compile(opener).search(s.t, a, b)
        if not m: raise Odd(f'{opener} not found')
        i = j = m.end() - 1; d = 0; q = False
        while j < b:
            c = s.t[j]
            if q:
                if c == '\\': j += 1
                elif c == '"': q = False
            elif c == '"': q = True
            elif c == '[': d += 1
            elif c == ']':
                d -= 1
                if not d: return i, j + 1
            j += 1
        raise Odd(f'{opener} has no end')
    def _at(s, where, n):
        return s._span(*s.block(where), rf'\b{n}:\s*\[(?=\s*[\[{{\]])') if where else s._span(0, len(s.t), rf'(?<!\w){n}=(?:window\.\w+=)?\[(?=\s*[\[{{\]])')
    def read(s, where, n):
        i, j = s._at(where, n); t = re.sub(r'([{,])(\w+):', r'\1"\2":', s.t[i:j]) if n in('club', 'MO') else s.t[i:j]
        return json.loads(re.sub(r',\s*\]$', ']', t))
    def write(s, where, n, rows, js=False):
        rows = safe(rows); i, j = s._at(where, n); f = lambda r: json.dumps(r, ensure_ascii=False, separators=(',', ':'))
        if js: f = lambda r: '{' + ','.join(f'{k}:' + json.dumps(v, ensure_ascii=False) for k, v in r.items()) + '}'
        a, z = ('[\n', '\n]') if '\n' in s.t[i:j] else ('[', ']')            # WCG Control reads some lists as one line: keep the layout
        s.t = s.t[:i] + a + (',\n' if '\n' in a else ',').join(map(f, rows)) + z + s.t[j:]
    def stamp(s, n):
        a, b = s.block(n); s.t = s.t[:a] + re.sub(r'upd:"[^"]*"', f'upd:"{long(TODAY)}"', s.t[a:b], count=1) + s.t[b:]
    def swap(s, old, new, what):
        if old == new: return
        if old not in s.t: raise Odd(f'text for {what} not found in index.html')
        s.t = s.t.replace(old, new)

P = Page(open(PAGE, encoding='utf-8').read())
LEFT = json.loads(re.search(r'WCG_LEFT=(\[[^\]]*\])', P.t)[1])
has_left = lambda n: any(re.sub(r'\d', '', key(n)).startswith(l) for l in LEFT)

# ---------- safety checks ----------
def check(old, new, what, wins, played):
    """old and new: {id: row}. Career totals can only grow, and never double in a few days."""
    bad = []
    for k, r in new.items():
        o = old.get(k)
        if not o: continue
        for i, w in ((wins, 'wins'), (played, 'matches')):
            if i is None: continue
            if r[i] < o[i]: bad.append(f'{r[0]}: {w} went down from {o[i]} to {r[i]}')
            elif o[i] >= 10 and r[i] >= 2 * o[i]: bad.append(f'{r[0]}: {w} doubled from {o[i]} to {r[i]}')
    if bad: raise Odd(f'{what}: ' + '; '.join(bad[:6]))
def once(rows, what, k=0):
    seen = {}
    for r in rows:
        if key(r[k]) in seen: raise Odd(f'{what}: {r[k]} is listed twice')
        seen[key(r[k])] = r
    return seen
def diff(old, new, cols):  # short list of player changes for the summary
    o = {key(r[0]): r for r in old}; L = []
    for r in new:
        a = o.get(key(r[0]))
        if a is None: L.append(f'{r[0]} (new)')
        elif [a[i] for i in cols] != [r[i] for i in cols]: L.append(f'{r[0]} ' + ', '.join(f'{n} {a[i]}→{r[i]}' for i, n in cols.items() if a[i] != r[i]))
    return L
def say(c, t, L=None): rep['changes'].append(f'**{c}** {t}' + (': ' + '; '.join(L[:12]) + (f' and {len(L) - 12} more' if len(L) > 12 else '') if L else ''))

def put_players(c, where, new, wins, played, cols, order, n='pl', keep=True):
    old = P.read(where, n); once(new, f'{c} players')
    new = [r for r in new if not has_left(r[0]) or key(r[0]) in {key(o[0]) for o in old}]
    check({key(r[0]): r for r in old}, {key(r[0]): r for r in new}, f'{c} players', wins, played)
    have = {key(r[0]) for r in new}
    if keep: new += [r for r in old if key(r[0]) not in have]       # a player the site did not show keeps the old numbers
    if len(new) < len(old) * .8: raise Odd(f'{c} players: only {len(new)} of {len(old)} found')
    new.sort(key=order)
    if sorted(map(str, new)) == sorted(map(str, old)): return False
    P.write(where, n, new); say(c, 'player totals', diff(old, new, cols)); return True

def put_free(c, where, new, wins, played, cols):
    """our players whom the site lists as free agents: their own list in index.html, outside the data block. Trouble here never stops the rest."""
    try:
        m = re.search(r'^(\[\[.*\]\])(?=\.forEach\(x=>\{if\(!' + where + r'\.pl\.some)', P.t, re.M)
        old = json.loads(m[1]); by = once(new, f'{c} free agents'); out = [by.get(key(r[0]), r) for r in old]
        check({key(r[0]): r for r in old}, {key(r[0]): r for r in out if r[played] >= 10}, f'{c} free agents', wins, played)
        if any(a[played] > b[played] or a[wins] > b[wins] for a, b in zip(old, out)): raise Odd(f'{c} free agents: matches or wins went down')
        if out == old: return False
        P.t = P.t[:m.start()] + json.dumps(safe(out), ensure_ascii=False, separators=(',', ':')) + P.t[m.end():]
        say(c, 'players listed as free agents', diff(old, out, cols)); return True
    except Exception as e:
        rep['review'].append(f'{c} free agents not updated, old numbers kept ({str(e)[:140]})'); return False

def put_club(c, where, new):
    old = P.read(where, 'club'); o = {x['t']: x for x in old}; out = []
    for x in new:
        a = o.get(x['t'], {})
        if a and (x['p'] < a['p'] or x['w'] < a['w']): raise Odd(f'{c} club {x["t"]}: matches or wins went down ({a["p"]}/{a["w"]} to {x["p"]}/{x["w"]})')
        if a and a['p'] >= 10 and x['p'] >= 2 * a['p']: raise Odd(f'{c} club {x["t"]}: matches doubled')
        out.append({**a, **x})
    out += [x for x in old if x['t'] not in {y['t'] for y in new}]
    if out == old: return False
    P.write(where, 'club', out, js=True)
    say(c, 'club record', [f'{x["t"]}: #{x["rk"]} of {x.get("of", "?")}, {x["p"]} played, {x["w"]}W {x["d"]}D {x["l"]}L' for x in out if x != o.get(x['t'])]); return True

# names as the site already writes them; new ones are tidied (no ALL CAPS, no "(ABC)" at the end)
KNOWN = {}
def learn(names):
    for n in names: KNOWN.setdefault(key(n), n)
COMP = {'zihadulislamsohelpresentshexagonheros': 'Hexagon Heroes', 'cr7legacycupbyeob': 'CR7 Legacy Cup', 'ecob2ndanniversarycup': '2nd Anniversary Cup', 'battlehelpzone': 'Battle of Help Zone'}
def nice(n, comp=False):
    n = re.sub(r'\s+', ' ', str(n)).strip()
    if comp and key(n) in COMP: return COMP[key(n)]
    if key(n) in KNOWN: return KNOWN[key(n)]
    m = n if comp else re.sub(r'\s*\(\w{2,6}\)$', '', n)
    if key(m) in KNOWN: return KNOWN[key(m)]
    if len(m) > 5 and m.upper() == m and re.search('[A-Z]', m):
        small = {'of', 'the', 'and', 'by'}; keep = {'FC', 'CF', 'EFC', 'WCG', 'ECOB', 'EFOB', 'GKEC', 'COBEG', 'PES', 'II', 'III', 'BD', 'S2', 'S3', 'PBOC', 'NG'}
        m = ' '.join(w if w.strip('()') in keep else w.lower() if i and w.lower() in small else w.capitalize() for i, w in enumerate(m.split()))
    return m
is_wcg = lambda n: bool(re.match(r'wcg\b|whitecow', n, re.I))

def put_results(c, where, n, new, date, teams, score):
    """match = community + date (1 day tolerance) + both teams + tournament. Score changed: update in place. New: add on top."""
    old = P.read(where, n); newest = max((date(r) for r in old if date(r)), default=TODAY)
    cut = (dt.date.fromisoformat(newest) - dt.timedelta(days=BACK)).isoformat(); out = [list(r) for r in old]; add, fix = [], []
    near = lambda a, b: a and b and abs((dt.date.fromisoformat(a) - dt.date.fromisoformat(b)).days) <= 1
    def base(x): return re.sub(r'^(the)|(fc|cf|efc|esports?|academy|efootballclub|club)$', '', key(re.sub(r'\s*\(\w{2,6}\)$', '', str(x))))
    def view(r):                                    # the match from our side, whoever is written first
        (h, w), (a, b) = teams(r), score(r); us = is_wcg(h); return (h, w, a, b) if us else (w, h, b, a)
    tour = lambda r: key(' '.join(str(x) for i, x in enumerate(r) if i not in score.pos and x not in teams(r) and x != date(r)).replace(short(date(r)), '') if date(r) else '')
    for r in new:
        u, v, a, b = view(r); hit = None
        for o in out:
            U, V, A, B = view(o)
            if key(U) != key(u): continue
            opp = base(V) == base(v); day = near(date(o), date(r))
            if (opp and tour(o) == tour(r) and len(tour(r)) > 12 and any(q.isdigit() for q in tour(r)) and c == 'COBEG') or (day and (A, B) == (a, b)) or (opp and date(o) == date(r)): hit = o; break
        if hit is None:
            if cut <= date(r) <= TODAY: add.append(r); out.append(r)
        elif view(hit)[2:] != (a, b) and date(r) >= cut:
            if list(hit) in add: add.append(r); out.append(r); continue     # two different matches against the same club on one day
            i = out.index(hit); k = list(hit); k[score.pos[0]], k[score.pos[1]] = (a, b) if is_wcg(teams(hit)[0]) else (b, a); out[i] = k
            fix.append(f'{teams(hit)[0]} v {teams(hit)[1]} {"–".join(map(str, score(hit)))} → {"–".join(map(str, score(k)))}')
    if not add and not fix: return False
    out.sort(key=lambda r: date(r) or '0', reverse=True)
    P.write(where, n, out)
    if add: say(c, 'new results', [f'{date(r)[8:]}/{date(r)[5:7]} {teams(r)[0]} {score(r)[0]}–{score(r)[1]} {teams(r)[1]}' for r in add])
    if fix: say(c, 'corrected scores', fix)
    for r in add:
        a, b = score(r)
        if isinstance(a, int) and isinstance(b, int):
            us, them = (a, b) if is_wcg(teams(r)[0]) else (b, a)
            if us - them >= 15 and us + them >= 15: rep['review'].append(f'Big win on {c}: {teams(r)[0]} {a}–{b} {teams(r)[1]} ({short(date(r))}). A News item is possible.')
    return True
class Score:
    def __init__(s, a, b): s.pos = (a, b)
    def __call__(s, r): return (r[s.pos[0]], r[s.pos[1]])

def put_fixtures(c, where, new, n='fx', keep=lambda r: False):
    old = P.read(where, n); new = new + [r for r in old if keep(r)]
    if [list(r) for r in old] == new: return False
    a, b = {json.dumps(r, ensure_ascii=False) for r in old}, {json.dumps(r, ensure_ascii=False) for r in new}
    P.write(where, n, new); add = [json.loads(x) for x in b - a]
    say(c, f'fixtures: {len(new)} upcoming, {len(b - a)} new or changed, {len(a - b)} finished or removed'); return bool(add) or len(new) != len(old)

# ---------- 1. eFCOB ----------
def efcob():
    d = get(f'https://www.efcob.com/api/clubs/{EFCOB_CLUB}', True); clubs = get('https://www.efcob.com/api/stats', True)['clubs']
    up, rs = P.read('', 'UP'), P.read('', 'RS'); learn([x for r in up for x in (r[0], r[3], r[4])] + [x for r in rs for x in (r[0], r[2], r[5]) if x])
    when = lambda m: dt.datetime.fromisoformat(m['date'].replace('Z', '+00:00')).astimezone(BD)
    team = lambda t: 'WCG' if t['clubId'] == EFCOB_CLUB else nice(t['name'])
    def tag(m):
        g = m.get('groupName'); r = re.sub(r'\D', '', m.get('roundName') or '')
        return ' · '.join(x for x in (f'Round {r}' if g and r else '', f'Matchday {m["matchDay"]}' if m.get('matchDay') else '', f'Group {g}' if g else '') if x)
    new = [[nice(m['tournament']['name'], 1), tag(m), when(m).isoformat(timespec='seconds') if m.get('date') and when(m).year <= NOW.year + 1 else '', team(m['homeTeam']), team(m['awayTeam'])] for m in d['fixtures'] if m['status'] == 'SCHEDULED']
    new = [r for r in new if not r[2] or r[2][:10] >= TODAY]; new.sort(key=lambda r: (r[2] or '9', r[0], int((re.findall(r'Matchday (\d+)', r[1]) or [0])[0])))   # the site writes the year 2099 for "no date yet"
    pair = lambda r: (key(r[0]), key(r[3]), key(r[4]))
    done = {(key(nice(m['tournament']['name'], 1)), key(team(m['homeTeam'])), key(team(m['awayTeam']))) for m in d['matches']}; seen = {pair(r) for r in new}
    put_fixtures('eFCOB', '', new, 'UP', keep=lambda r: not r[2] and pair(r) not in seen | done)
    # results and official Man of the Match, from the match page itself
    mo = P.read('', 'MO'); ids = {x['id'] for x in mo}; newest = max(unshort(r[1]) for r in rs)
    cut = (dt.date.fromisoformat(newest) - dt.timedelta(days=BACK)).isoformat(); res, cards = [], []
    for m in d['matches']:
        day = when(m).date().isoformat()
        if m['status'] != 'COMPLETED' or day < cut or day > TODAY: continue
        x = get(f'https://www.efcob.com/api/matches/{m["id"]}/public-details?tournamentId={m["tournament"]["id"]}', True)['data']; H, A = x['homeTeam'], x['awayTeam']
        walk = H['score'] is None or A['score'] is None
        if walk and not x.get('winnerId'): continue
        a, b = (('W/O', '') if x['winnerId'] == m['homeTeam']['clubId'] else ('', 'W/O')) if walk else (H['score'], A['score'])
        comp = nice(m['tournament']['name'], 1); res.append([comp, short(day), team(m['homeTeam']), a, b, team(m['awayTeam'])])
        if walk or 'efcob:' + m['id'] in ids: continue
        us, them = (H, A) if m['homeTeam']['clubId'] == EFCOB_CLUB else (A, H)
        for p in us['lineup']:
            if not p.get('motm'): continue
            v = next((q for q in them['lineup'] if q['serialNumber'] == p['serialNumber']), {}); star = (x.get('motmPlayer') or {}).get('starRating') or p.get('starRating')
            n = IDS['efcob'].get(p['playerHandle'], p['playerFullName']); ph = next((o['img'] for o in mo if key(o['n']) == key(n)), '')
            if not star: rep['review'].append(f'eFCOB MOTM {n} ({short(day)}): the site gave no star rating, 3 of 5 was used.')
            cards.append({'id': 'efcob:' + m['id'], 'n': n, 'img': ph, 'd': short(day), 't': f'{comp} · Match {m["matchNumber"]}', 'sc': f'{team(m["homeTeam"])} {a}–{b} {team(m["awayTeam"])}',
                          'g': p['score'], 'r': f'{p["score"]}–{v.get("score", 0)}', 'v': v.get('playerFullName', ''), 'rt': min(5, int(star or 3)), 'cs': bool(p.get('cleanSheet'))})
    put_results('eFCOB', '', 'RS', res, lambda r: unshort(r[1]), lambda r: (r[2], r[5]), Score(3, 4))
    if cards:
        full = cards + mo
        if len({x['id'] for x in full}) != len(full): raise Odd('eFCOB MOTM: the same match twice')
        P.write('', 'MO', sorted(full, key=lambda x: unshort(x['d']), reverse=True), js=True)
        P.t = re.sub(r'(<span id="moUpd">Updated )[^<]*?(?=[.,])', lambda m: m[1] + long(TODAY) + ' (BD time)', P.t)
        say('eFCOB', f'official MOTM cards (now {len(full)}, {sum(x["g"] for x in full)} goals, {sum(x["cs"] for x in full)} clean sheets)', [f'{x["n"]} {x["r"]} ({x["d"]})' for x in cards])
    twice = {}
    for x in mo: twice.setdefault((x['d'], key(x['n']), x['v']), []).append(x['id'])
    for k, v in twice.items():
        if len(v) > 1: rep['review'].append(f'Possible double MOTM card already on the site (not removed): {k[1]} {k[0]}')
    # season 2025/26 player totals
    old = json.loads(re.search(r'const EF=(\{.*?\});', P.t, re.S)[1]); hs = {v: k for k, v in IDS['efcob'].items()}; pl = []
    todo = [p['handle'] for p in d['players'] if p['handle'] in IDS['efcob']]; todo += [h for h in IDS['efcob'] if h not in todo]
    for i in range(0, len(todo), 2): pl += get('https://www.efcob.com/api/players/compare?players=' + ','.join(todo[i:i + 2]), True).get('players', [])
    new, motm = dict(old), {}
    for p in pl:
        n = IDS['efcob'].get(p['handle']); k = key(n or p['fullName'])
        if p['totalMatches'] < 1: continue
        motm[k] = p['motm']
        if k not in old:
            rep['review'].append(f'eFCOB: {n or p["fullName"]} now has {p["totalMatches"]} match(es) this season and is not in the season table yet. Add by hand (the weekly awards need the same start numbers).'); continue
        new[k] = [p['totalMatches'], p['goalsScored'], p['wins'], p['draws'], p['losses'], pct(p['winRate']), p['points']]
    for p in d['players']:
        if p['handle'] not in IDS['efcob'] and p['stats']['matchesPlayed']: rep['review'].append(f'eFCOB: {p["name"]} is in the club squad but not in .github/scripts/players.json ({p["handle"]}).')
    O, W = ([[k, *v] for k, v in x.items()] for x in (old, new)); check({r[0]: r for r in O}, {r[0]: r for r in W}, 'eFCOB players', 3, 1)
    if new != old:
        P.t = re.sub(r'const EF=\{.*?\};', lambda _: 'const EF=' + json.dumps(new, ensure_ascii=False, separators=(',', ':')) + ';', P.t, count=1, flags=re.S)
        say('eFCOB', 'player season totals', diff(O, W, {1: 'played', 3: 'wins', 2: 'goals'}))
    em = P.read('EFM', 'pl'); en = [[n, max(v, motm.get(key(n), v))] for n, v in em]
    if en != em: P.write('EFM', 'pl', en); P.stamp('EFM'); say('eFCOB', 'MOTM totals', diff(em, en, {1: 'MOTM'}))
    # club numbers: they stand in five places, English and Bangla
    r, st = d['rankings'], d['rankings']['statsMainAcademy']['main']; box = re.search(r'id="rkEf">(.*?)</div>\s*<p', P.t, re.S)[1]; f = lambda x: f'{x:,}'
    ork, oof, om, ow, od, opt = (re.search(q, box)[1] for q in (r'<b>#(\d+)</b>', r'of (\d+) clubs', r'<b>([\d,]+)</b> <span>Matches', r'<b>([\d,]+)</b> <span>Wins', r'Wins · ([\d,]+) draws', r'<b>([\d,.]+)</b> <span>Ranking points'))
    nrk, nof, nm, nw, nd, npt = str(int(r['rankMain'])), str(int(clubs)), f(st['matches']), f(st['wins']), f(st['draws']), f'{r["rankingPoints"]:,.2f}'
    num = lambda x: int(x.replace(',', ''))
    if num(nm) < num(om) or num(nw) < num(ow): raise Odd(f'eFCOB club: matches or wins went down ({om}/{ow} to {nm}/{nw})')
    if (ork, oof, om, ow, od, opt) != (nrk, nof, nm, nw, nd, npt):
        b = lambda x: x.translate(BN)
        for a, z in ((f'#{ork} of {oof} clubs', f'#{nrk} of {nof} clubs'), (f'{ow} wins from {om} matches', f'{nw} wins from {nm} matches'), (f'{om} matches · {ow} wins', f'{nm} matches · {nw} wins'),
                     (f'<b>#{ork}</b> <span>eFCOB club ranking', f'<b>#{nrk}</b> <span>eFCOB club ranking'),
                     (f'<b>#{ork}</b> <span>Overall eFCOB club ranking, of {oof} clubs', f'<b>#{nrk}</b> <span>Overall eFCOB club ranking, of {nof} clubs'), (f'<b>{om}</b> <span>Matches played', f'<b>{nm}</b> <span>Matches played'),
                     (f'<b>{ow}</b> <span>Wins · {od} draws', f'<b>{nw}</b> <span>Wins · {nd} draws'), (f'<b>{opt}</b> <span>Ranking points', f'<b>{npt}</b> <span>Ranking points'),
                     (f'{b(oof)} ক্লাবের মধ্যে WCG #{b(ork)}', f'{b(nof)} ক্লাবের মধ্যে WCG #{b(nrk)}'), (f'{b(om)} ম্যাচে {b(ow)} জয়', f'{b(nm)} ম্যাচে {b(nw)} জয়')):
            P.swap(a, z, 'eFCOB club numbers') if a in P.t else rep['review'].append(f'eFCOB club text not found, please check: "{a}"')
        P.t = re.sub(b(oof) + r' ক্লাবের মধ্যে এর র(.{0,2})্যাঙ্ক #' + b(ork), lambda m: b(nof) + ' ক্লাবের মধ্যে এর র' + m[1] + '্যাঙ্ক #' + b(nrk), P.t)
        P.t = re.sub(r'(eFCOB</a> club page\. Updated )[^<]*?(?=[.,])', lambda m: m[1] + long(TODAY) + ' (BD time)', P.t)
        say('eFCOB', f'club record: #{nrk} of {nof}, {nm} matches, {nw} wins, {npt} points')

# ---------- 2. COBEG ----------
def newer(x, s):
    """COBEG's squad list counts a match some time before the player page does, but has no draws. Use the newer numbers when the result is certain:
    only wins came on top, or one single match without a win (COBEG gives plus points for a draw and takes points for a loss)."""
    p, w, q = s['played'] - x['p'], s['wins'] - x['w'], (s.get('points') or 0) - (x.get('pts') or 0)
    if p < 1 or not 0 <= w <= p or s['goalsFor'] < x['g'] or not (w == p or (p == 1 and x.get('pts') and s.get('points') and q)): return x
    return {**x, 'p': s['played'], 'w': s['wins'], 'd': x['d'] + (w < p and q > 0), 'g': s['goalsFor'], 'rk': s['rank'] or x['rk']}

def cobeg():
    d = get('https://cobegbd.com/api/club/mirror?id=1163&matches=1', True); seo = get('https://cobegbd.com/club/1163/')
    old = P.read('', 'CBALL'); o = {key(r[0]): r for r in old}; ids = IDS['cobeg']; todo = {}
    once([[p['id']] for p in d['squad']], 'COBEG squad')
    for p in d['squad']:
        n = ids.get(p['id'], p['name']); a = o.get(key(n)); s = p['stats']
        if has_left(n) or not s.get('played'): continue
        if not a or a[2] != s['played'] or a[3] != s['wins'] or a[4] != s['goalsFor'] or a[6] != f'#{s["rank"]}': todo[p['id']] = (n, a, s)
    def one(i):
        t = clean(re.sub(r'(?s)<(script|style).*?</\1>', ' ', get(f'https://cobegbd.com/player/{i}/')))
        m = re.search(r'Ranked #([\d,]+) All-Time.*?across ([\d,]+) official matches \(([\d,]+) wins, ([\d,]+) draws', t); k = re.search(r'All-Time with ([\d,]+) points', t); g = re.search(r'scoring ([\d,]+) goals', t); q = re.search(r'([\d,]+) MOTM', t); c = re.search(r'from ([A-Z][\w\' ]+?), Bangladesh', t)
        if not m or not g: return i, None
        z = lambda x: int(x.replace(',', '')); return i, dict(rk=z(m[1]), p=z(m[2]), w=z(m[3]), d=z(m[4]), g=z(g[1]), pts=z(k[1]) if k else None, mo=z(q[1]) if q else None, c=c[1].strip() if c else '')
    fails, new = [], []
    with cf.ThreadPoolExecutor(4) as ex:
        for i, x in ex.map(one, todo):
            n, a, s = todo[i]
            if not x: fails.append(n); continue
            x = newer(x, s)
            r = [a[0] if a else n, (a[1] if a else '') or x['c'], x['p'], x['w'], x['g'], pct((x['w'] + x['d'] / 2) / x['p'] * 100), f'#{x["rk"]}']
            mo = x['mo'] if x['mo'] is not None else (a[7] if a and len(a) > 7 else 0); r.append(max(mo, a[7] if a and len(a) > 7 else 0)); new.append(r)
    if len(fails) > 5: raise Odd(f'COBEG: {len(fails)} player pages could not be read')
    if fails: rep['review'].append('COBEG player pages not readable, old numbers kept: ' + ', '.join(fails))
    if new:
        check(o, {key(r[0]): r for r in new}, 'COBEG players', 3, 2); once(new, 'COBEG players'); have = {key(r[0]) for r in new}
        full = new + [r for r in old if key(r[0]) not in have]; full.sort(key=lambda r: -r[3]); ms = P.read('', 'CBMS'); news = re.search(r'^const N=(\[.*?\]);$', P.t, re.M)[1]
        for r in new:
            a = o.get(key(r[0]))
            for t in range(50, 2001, 50):
                if not (a and a[3] < t <= r[3]): continue
                told = any(m[0] == r[0] and m[1] == t for m in ms) or re.search(re.escape(r[0]) + rf'[^"]{{0,40}}(?:passes|reaches|reached) {t} ', news)
                if told: continue
                ms.insert(0, [r[0], t, TODAY, r[2], r[3], r[4], r[6]]); rep['milestones'].append((r[0], t, r[3], r[2]))
        P.write('', 'CBALL', full); say('COBEG', 'player totals', diff(old, full, {2: 'played', 3: 'wins', 7: 'MOTM'}))
        if rep['milestones']:
            i, j = P._at('', 'CBMS'); P.t = P.t[:i] + json.dumps(ms, ensure_ascii=False) + P.t[j:]
        P.t = re.sub(r'(/\* COBEG all-time per player \(public stats from cobegbd\.com WCG squad, )[^)]*\)', lambda m: m[1] + short(TODAY) + ')', P.t)
    # club record
    m = re.search(r'Ranked #([\d,]+) All-Time.*?across ([\d,]+) official matches \(([\d,]+) wins, ([\d,]+) draws, ([\d,]+) losses', clean(seo))
    if m:
        n = dict(zip(('rk', 'p', 'w', 'd', 'l'), (int(x.replace(',', '')) for x in m.groups()))); a, b = P.block('CBC'); c = {k: int(v) for k, v in re.findall(r'(\w+):(\d+)', P.t[a:b])}
        if n['w'] < c['w'] or n['p'] < c['p']: raise Odd(f'COBEG club: matches or wins went down ({c} to {n})')
        if n != c:
            P.t = P.t[:a] + f'/*CBC-START*/window.CBCLUB={{upd:"{long(TODAY)}",' + ','.join(f'{k}:{v}' for k, v in n.items()) + '};' + P.t[b:]
            say('COBEG', f'club record: #{n["rk"]}, {n["p"]} matches, {n["w"]}W {n["d"]}D {n["l"]}L')
    # results and dated fixtures
    cb = P.read('', 'CB'); fx = P.read('FXM', 'fx'); learn([r[0] for r in cb] + [r[5] for r in cb if not is_wcg(r[5])] + [r[2] for r in cb if not is_wcg(r[2])] + [x for r in fx for x in r[2:4] if not is_wcg(x)])
    def side(f, s):
        t = (f[s + 'Team'] or '').strip(); own = f[s + 'Id'] == '1163'; n = 'WCG' if own else nice(d['clubs'].get(f[s + 'Id'], ['Unknown'])[0])
        return n + ('' if t.lower() in ('main', '') else ' ' + (t if len(t) == 1 else t.capitalize()) if own or t.lower() in ('academy', 'youth') else '')
    comp = lambda f: nice(f['tourName'], 1); res = []; up = []
    for f in d['fixtures']:
        if not f['rawDate']: continue
        if not f['isUnfinished'] and f['homeWins'] + f['awayWins'] > 0: res.append([comp(f), f'{f["round"]} · {short(f["rawDate"])}', side(f, 'home'), f['homeWins'], f['awayWins'], side(f, 'away')])
        elif f['isUnfinished'] and f['rawDate'] >= TODAY: up.append(['COBEG', f['rawDate'], side(f, 'home'), side(f, 'away'), f'{comp(f)} · {f["round"]}'])
    put_results('COBEG', '', 'CB', res, lambda r: unshort(r[1]), lambda r: (r[2], r[5]), Score(3, 4))
    if put_fixtures('COBEG', 'FXM', sorted(up, key=lambda r: r[1]), keep=lambda r: r[0] != 'COBEG' and (not r[1] or r[1][:10] >= TODAY)): P.stamp('FXM')

# ---------- 3. TTSBD, 7. eKickHub: these two pages only fill in inside a real browser ----------
class Tab:
    def __enter__(s):
        from playwright.sync_api import sync_playwright
        s.pw = sync_playwright().start(); s.b = s.pw.chromium.launch(**({'executable_path': os.environ['CHROMIUM']} if os.environ.get('CHROMIUM') else {})); s.g = s.b.new_page(viewport={'width': 1400, 'height': 900}); s.g.set_default_timeout(8000)
        s.g.route('**/*', lambda r: r.abort() if r.request.resource_type in ('image', 'font', 'media') else r.continue_()); return s.g
    def __exit__(s, *a): s.b.close(); s.pw.stop()

def ttsbd():
    with Tab() as g:
        try: g.goto(f'https://www.ttsbd.xyz/club-ranking?clubId={TTSBD_CLUB}', wait_until='domcontentloaded', timeout=40000)
        except Exception: raise Skip('www.ttsbd.xyz did not answer')
        got = {}
        for _ in range(12):
            g.wait_for_timeout(1500); t = re.sub(r'\s*\n\s*', '|', g.inner_text('body'))
            got = {k: m[1] for k in ('OVERALL', 'MAIN', 'ACADEMY', 'YOUTH') if (m := re.search(rf'{k} RANK\|#?(\d+)', t))}
            if len(got) == 4: break
    if 'OVERALL' not in got: raise Skip('the TTSBD page opened but its numbers did not load')
    a = P.t.find('id="rkPTt"'); b = P.t.find('id="rkPGk"', a); h = P.t[a:b]; w = h
    rk = dict(zip(('OVERALL', 'MAIN', 'ACADEMY', 'YOUTH'), re.findall(r'#(\d+)<', h)))
    if len(rk) != 4: raise Odd('TTSBD ranks not found in index.html')
    if any(got.get(k, v) != v for k, v in rk.items()):
        w = w.replace(f'<b>#{rk["OVERALL"]}</b>', f'<b>#{got["OVERALL"]}</b>', 1)
        for k in ('MAIN', 'ACADEMY', 'YOUTH'):
            if k in got: w = re.sub(rf'(<div class="n">{k.capitalize()}</div>\s*<div class="r">#)\d+', lambda m: m[1] + got[k], w)
        w = re.sub(r'(club page\. Updated )[^<]*?(?=[.,])', lambda m: m[1] + long(TODAY) + ' (BD time)', w); P.t = P.t[:a] + w + P.t[b:]
        say('TTSBD', 'club ranks', [f'{k.lower()} #{rk[k]}→#{got[k]}' for k in rk if got.get(k, rk[k]) != rk[k]])
        rep['review'].append('TTSBD ranks changed: please check the points and win/draw/loss numbers there (send a screenshot), only the ranks are read automatically.')

# ---------- 4. GKEC (season 2026) ----------
def gkec():
    g = get('https://gkecbd.com/api_ranking.php', True); clubs = g['clubsRanking']; T = {'WCG eFootball Club': 'C', 'WCG Titans': 'T'}
    if not g.get('playersRanking'): raise Skip('the GKEC player ranking came back empty')
    mine = {c['name']: c for c in clubs if c['name'] in T}
    if 'WCG eFootball Club' not in mine: raise Odd('GKEC: WCG not found in the club ranking')
    new = [dict(t=n, id=(c['customId'] if T[n] == 'C' else ''), rk=c['rank'], of=len(clubs), pts=c['points'], win=c['winPct'], p=c['played'], w=c['win'], d=c['draw'], l=c['loss'], gf=c['gf'], ga=c['ga'], **({'sq': c['squadCount'], 'cap': c['captain'] or ''} if c['squadCount'] else {})) for n, c in mine.items()]
    did = put_club('GKEC', 'GK', new); old = P.read('GK', 'pl'); byid = {r[12]: r for r in old if r[12]}; byname = {}
    for p in g['playersRanking']: byname.setdefault(key(p['name']), []).append(p)
    row = lambda p, n, t: [n, t, p['rank'], p['points'], p['winRate'], p['played'], p['win'], p['draw'], p['loss'], p['goalDifference'], p['motm'], p['position'] or 'CF', p['customId']]
    out, used = [], set()
    for p in g['playersRanking']:
        o = byid.get(p['customId']); t = T.get(p.get('club') or '')
        if o or (t and p['played']): out.append(row(p, o[0] if o else p['name'], o[1] if o else t)); used.add(key(out[-1][0]))
    for o in old:                                       # Titans players without an id: only when the name is unique there
        c = byname.get(key(o[0]), [])
        if not o[12] and key(o[0]) not in used and len(c) == 1 and c[0]['played'] >= o[5] and c[0]['win'] >= o[6]: out.append(row(c[0], o[0], o[1])[:12] + [''])
    did |= put_players('GKEC', 'GK', out, 6, 5, {5: 'played', 6: 'wins', 2: 'rank'}, lambda r: r[2])
    did |= put_free('GKEC', 'GK', [row(p, IDS['gkec_free'][p['customId']], 'F')[:12] + [''] for p in g['playersRanking'] if p['customId'] in IDS['gkec_free']], 6, 5, {5: 'played', 6: 'wins', 2: 'rank'})
    M = [m for m in get('https://gkecbd.com/api_home_data.php', True)['matches'] if m['a'] in T or m['b'] in T]; res, fx = [], []; r0 = P.read('GK', 'res'); f0 = P.read('GK', 'fx')
    learn([x for r in r0 for x in (r[1], r[4])] + [x for r in f0 for x in r[1:3]] + ['GKEC Clubs Clash'])
    lab = lambda m: ' · '.join(x for x in (nice(m['event'], 1), m['round']) if x)
    for m in M:
        s = re.match(r'(\d+)\s*:\s*(\d+)$', m['score'].strip())
        if m['status'] == 'Completed' and s and m['dateIso'] and int(s[1]) + int(s[2]): res.append([m['dateIso'], nice(m['a']), int(s[1]), int(s[2]), nice(m['b']), lab(m)])
        elif m['status'] == 'Upcoming' and (not m['dateIso'] or m['dateIso'] >= TODAY): fx.append((m['dateIso'] or '', int(re.sub(r'\D', '', m['round'].split('(')[0]) or 0), [m['dateIso'] or '', nice(m['a']), nice(m['b']), lab(m)]))
    did |= put_results('GKEC', 'GK', 'res', res, lambda r: r[0], lambda r: (r[1], r[4]), Score(2, 3))
    live = {m['event'] for m in M if m['dateIso'] and m['dateIso'] >= (NOW.date() - dt.timedelta(days=45)).isoformat()}; soon = [x for x in fx if x[0] or any(nice(e, 1) in x[2][3] for e in live)]
    fx = sorted(soon, key=lambda x: (x[0] or '9', x[1])); did |= put_fixtures('GKEC', 'GK', [x[2] for x in fx if x[0]] + [x[2] for x in fx if not x[0] and 'WCG eFootball Club' in x[2]][:UNDATED])
    if did: P.stamp('GK')

# ---------- 5. ECOB ----------
def ecob():
    rk = rows_of(get('https://ecob27.xyz/club-ranking.php')); v = get('https://ecob27.xyz/club/view.php?club_id=19'); f = get('https://ecob27.xyz/club/fixture.php?club_id=19'); T = {'wcgefootballclub': 'WCG eFootball Club', 'wcgtitans': 'WCG Titans'}
    tab = [r for r in rk if len(r) == 6 and r[0].isdigit()]; sq = re.search(r'Total Players:\s*(\d+)', clean(v)); new = []
    for r in tab:
        n = T.get(key(r[1]))
        if n: p, w, d, pts = map(int, r[2:6]); new.append(dict(t=n, rk=int(r[0]), of=len(tab), pts=pts, p=p, w=w, d=d, l=p - w - d, **({'sq': int(sq[1])} if sq and n == 'WCG eFootball Club' else {})))
    if not new: raise Odd('ECOB: WCG not found in the club ranking')
    did = put_club('ECOB', 'EC', new); t = clean(re.sub(r'(?s)<(script|style).*?</\1>', ' ', v)); pl = []
    for m in re.finditer(r'(?:\d+D(?: - Renew)?|FREE|EXPIRED)\s+(?:👑\s*)?([^|]{2,60}?)\s+UID\b.*?\bPL\s+(\d+)\s+W\s+(\d+)\s+MOTM\s+(\d+)', t): pl.append([m[1].strip(), int(m[2]), int(m[3]), int(m[4])])
    if not pl: raise Odd('ECOB: no players found on the squad page')
    did |= put_players('ECOB', 'EC', pl, 2, 1, {1: 'played', 2: 'wins', 3: 'MOTM'}, lambda r: (-r[1], -r[2]))
    r0 = P.read('EC', 'res'); learn([x for r in r0 for x in (r[1], r[4])] + [r[5] for r in r0]); res, fx = [], []
    KO = {'R32': 'Round of 32', 'R16': 'Round of 16', 'R8': 'Quarter-final', 'QF': 'Quarter-final', 'SF': 'Semi-final', 'SEMI-FINAL': 'Semi-final', 'FINAL': 'Final'}
    def comp(x):
        p = [q.strip() for q in re.split(r'\s*\|\s*|-(?=R\d+|\s*(?:SEMI|QF|FINAL))', x.lstrip('? ')) if q.strip() and q.strip() != 'KO']; r = KO.get(re.sub(r'-KO$', '', p[1].upper()), p[1]) if len(p) > 1 else ''
        c = COMP.get(key(p[0])) or nice(re.sub(r'^ECOB\s+(?!Elite)', '', p[0], flags=re.I), 1); return ' · '.join(q for q in (c, r) if q)
    for b in re.split(r"<div class='fixture-match-box", f)[1:]:
        n = [clean(x) for x in re.findall(r"class='team-name'>(.*?)</span>", b, re.S)]; day = unshort(clean(re.search(r"match-date-badge'>(.*?)</span>\s*</div>", b, re.S)[1])); c = clean(re.search(r"match-tour-name'>(.*?)</span>", b, re.S)[1]); s = re.search(r"match-score[^>]*>\s*<span>\s*(\d+)\s*-\s*(\d+)", b)
        if len(n) < 2 or not day: continue
        if s: res.append([day, nice(n[0]), int(s[1]), int(s[2]), nice(n[1]), comp(c)])
        elif day >= TODAY: fx.append([day, nice(n[0]), nice(n[1]), comp(c)])
    did |= put_results('ECOB', 'EC', 'res', res, lambda r: r[0], lambda r: (r[1], r[4]), Score(2, 3)); did |= put_fixtures('ECOB', 'EC', sorted(fx))
    if did: P.stamp('EC')

# ---------- 6. EFOB ----------
def efob():
    ck = [r for r in rows_of(get('https://www.efob.net/club-rankings')) if len(r) >= 12 and r[0].isdigit()]; w = next((r for r in ck if r[1].startswith('WCG eFootball Club')), None)
    if not w: raise Odd('EFOB: WCG not found in the club ranking')
    z = [int(x) for x in w[2:12]]; oc = P.read('EB', 'club')[0]; did = put_club('EFOB', 'EB', [dict(t=oc['t'], rk=int(w[0]), of=max(oc['of'], len(ck)), pts=z[9], p=z[0], w=z[1], d=z[2], l=z[3], gf=z[5], ga=z[6])]); pl = []
    for n in range(1, 9):
        R = [r for r in rows_of(get(f'https://www.efob.net/player-rankings?search=WCG&page={n}')) if len(r) >= 12 and r[0].isdigit()]
        pl += [[re.sub(r'\s*WCG eFootball Club.*$', '', r[1]), int(r[0]), *map(int, r[2:8]), int(r[8]), int(r[10]), int(r[11])] for r in R if 'WCG eFootball Club' in r[1]]
        if len(R) < 20: break
    pl = [list(x) for x in dict.fromkeys(map(tuple, pl))]
    if not pl: raise Odd('EFOB: no WCG players found')
    fr = []                                             # Rifat Hossain (EFOB ID 1013) is a free agent there: the namesakes have far fewer matches
    try: fr = [['Rifat Hossain', int(r[0]), *map(int, r[2:8]), int(r[8]), int(r[10]), int(r[11])] for r in rows_of(get('https://www.efob.net/player-rankings?search=Rifat+Hossain')) if len(r) >= 12 and r[0].isdigit() and r[1].startswith('Rifat Hossain Free Agent') and int(r[2]) >= 60]
    except Exception: pass
    did |= bool(len(fr) == 1 and put_free('EFOB', 'EB', fr, 3, 2, {2: 'played', 3: 'wins', 1: 'rank'}))
    did |= put_players('EFOB', 'EB', pl, 3, 2, {2: 'played', 3: 'wins', 1: 'rank'}, lambda r: r[1]); fx = []; learn([x for r in P.read('EB', 'fx') for x in r[1:3]])
    for n in range(1, 21):
        C = re.split(r'<div class="match-card">', get(f'https://www.efob.net/match_schedule?search=WCG&page={n}'))[1:]
        for c in C:
            c = c.split('</html>')[0]; h = clean(re.search(r'match-header">(.*?)</div>', c, re.S)[1]).split(' | '); t = [clean(x) for x in re.findall(r'<div class="club">.*?<div>(.*?)</div>', c, re.S)]; day = unshort(clean(c))
            if len(t) == 2 and day >= TODAY and any(is_wcg(x) for x in t): fx.append([day, nice(t[0]), nice(t[1]), ' · '.join(h), ''])
        if len(C) < 8: break
    fx = [list(x) for x in dict.fromkeys(map(tuple, sorted(fx, key=lambda r: r[0])))]; old = P.read('EB', 'fx')
    if len([r for r in old if r[0] >= TODAY]) > 10 and len(fx) < 5: raise Odd('EFOB: the fixture list is suddenly almost empty')
    did |= put_fixtures('EFOB', 'EB', fx)
    # results: every match has its own page on EFOB. players.json "efob_matches" holds the numbers of our matches: {number: date}
    res = P.read('EB', 'res'); have = {(r[0], key(r[1]), key(r[4])) for r in res}; new, waits = [], []
    for i, day in IDS.get('efob_matches', {}).items():
        if day > (NOW.date() + dt.timedelta(days=7)).isoformat() or (len(res) > 5 and day < (NOW.date() - dt.timedelta(days=BACK)).isoformat()): continue     # a match can be played some days early
        try: x = clean(re.sub(r'(?s)<(script|style).*?</\1>', ' ', get(f'https://www.efob.net/fixture/{i}', tries=2)))
        except Skip: waits.append(i); continue
        m = re.search(r'Login\s+(.*?) \d\d \w{3} \d{4} (.*?) Home Club MATCH SCORE (\d+)-(\d+) (\d\d \w{3}, \d{4}) (.*?) Away Club', x); y = lambda n: 'WCG eFootball Club' if is_wcg(n) else nice(re.sub(r'\s*\(walkover\)', '', n, flags=re.I).strip()) or 'Walkover'
        if not m: continue
        d, s = unshort(m[5].replace(',', '')), (int(m[3]), int(m[4]))
        if d <= TODAY and s != (0, 0): new.append([d, y(m[2].split(' 202')[-1]), *s, y(m[6]), m[1].split(' Login ')[-1].strip()])
    if waits: rep['review'].append(f'EFOB: {len(waits)} match pages did not open, they are tried again next time.')
    add = [r for r in new if (r[0], key(r[1]), key(r[4])) not in have]; fix = [r for r in new if r not in res and r not in add]
    if add or fix:
        k3 = lambda r: (r[0], key(r[1]), key(r[4])); by = {k3(r): r for r in res}; by.update({k3(r): r for r in new}); P.write('EB', 'res', sorted(by.values(), key=lambda r: r[0], reverse=True)[:60]); did = True
        if add: say('EFOB', 'new results', [f'{r[0][8:]}/{r[0][5:7]} {r[1]} {r[2]}–{r[3]} {r[4]}' for r in sorted(add, reverse=True)])
        if fix: say('EFOB', 'corrected scores', [f'{r[0][8:]}/{r[0][5:7]} {r[1]} {r[2]}–{r[3]} {r[4]}' for r in fix])
    lost = [r for r in fx if r[0] <= (NOW.date() + dt.timedelta(days=7)).isoformat() and r[0] not in IDS.get('efob_matches', {}).values()]
    if lost: rep['review'].append(f'EFOB: no match number yet for {", ".join(r[0] + " " + r[1] + " v " + r[2] for r in lost[:5])} (players.json efob_matches, see tools/README.md).')
    if did: P.stamp('EB')

# ---------- 7. eKickHub ----------
def ek_match(text, link, year):
    """one club match page -> (row, finished). row: [date, home, score, score, away, cup]. None = the page could not be read"""
    L = [x.strip() for x in text.split('\n') if x.strip()]; i = next((n for n, x in enumerate(L) if re.search(r' · [A-Za-z]{3} \d{1,2}$', x)), 0); j = next((n for n, x in enumerate(L) if re.search(r'^\d+/\d+ played$', x, re.I)), 0)
    if not 0 < i < j: return None
    m = re.match(r'(.*) · ([A-Za-z]{3}) (\d{1,2})$', L[i]); part = re.findall(r'\n(\d+)(?=\n)', '\n' + '\n\n'.join(re.sub(r'^(\d+)\s*[:–-]\s*(\d+)$', r'\1\n\n\2', x) for x in L[i + 1:j]) + '\n')
    who = [x for x in L[i + 1:j] if not re.match(r'[\d\s:–-]+$', x) and not re.search(r'\bvs\b|^(live|full.?time|ft|finished|completed|ended?|final)\b', x, re.I)]
    if len(part) != 2 or len(who) != 2 or sum(is_wcg(w) for w in who) != 1: return None
    a, b = map(int, L[j].split()[0].split('/')); day = dt.datetime.strptime(f'{m[2].title()} {m[3]} {year}', '%b %d %Y').date()
    if day > NOW.date() + dt.timedelta(days=60): day = day.replace(year=year - 1)
    nm = [('WCG' if is_wcg(w) else w.title()) for w in who]; cap = lambda s: re.sub(r'\bOf\b', 'of', s.title())
    return [day.isoformat(), nm[0], int(part[0]), int(part[1]), nm[1], f'{cap(L[i - 1])} · {cap(m[1])}'], a == b > 0

def ek_matches(g):
    """WCG club matches. Their match pages and the live list on their home page are public (no login)"""
    old = P.read('EK', 'fx'); links = [r[4] for r in old if r[4]]
    g.goto('https://www.ekickhub.com/', wait_until='domcontentloaded', timeout=40000); g.wait_for_timeout(6000)
    for h in g.evaluate("[...document.querySelectorAll('a[href*=\"/match/\"]')].filter(a=>/wcg e?football/i.test(a.textContent)).map(a=>a.getAttribute('href'))"):
        h = h.split('/competition/')[-1]
        if h not in links: links.append(h)
    res, fx = [], []
    for h in links:
        keep = next((list(r) for r in old if r[4] == h), None); r = None
        try: g.goto('https://www.ekickhub.com/competition/' + h, wait_until='domcontentloaded', timeout=40000); g.wait_for_function("/\\d+\\/\\d+ played/i.test(document.body.innerText)", timeout=20000); r = ek_match(g.evaluate("document.querySelector('main').innerText"), h, NOW.year)
        except Exception: pass
        if not r:
            rep['review'].append(f'eKickHub: match page {h} could not be read, kept as it was.')
            if keep: fx.append(keep)
        elif r[1]: res.append(r[0])
        else: fx.append([max(r[0][0], TODAY), r[0][1], r[0][4], r[0][5], h])
    did = bool(res) and put_results('eKickHub', 'EK', 'res', res, lambda r: r[0], lambda r: (r[1], r[4]), Score(2, 3))
    return put_fixtures('eKickHub', 'EK', sorted(fx)) or did

def ekickhub():
    ROW = r"[...document.querySelectorAll('main button')].map(e=>e.innerText.replace(/\s+/g,' ').trim()).filter(t=>/^\d+ /.test(t))"; old = P.read('EK', 'pl'); got = {}; me = 'Wcg Efootball Club'
    same = lambda a, b: re.sub('^(md|muhammad)', '', key(a)) == re.sub('^(md|muhammad)', '', key(b))
    more = [n for n in dict.fromkeys([*IDS['efcob'].values(), *IDS['cobeg'].values()]) if not has_left(n)]; d = NOW.toordinal() * 7 % len(more)
    names = [r[0] for r in old] + more[d:] + more[:d]                        # our known players first, then look for new ones (other names each day)
    with Tab() as g:
        try: g.goto('https://www.ekickhub.com/leaderboard', wait_until='domcontentloaded', timeout=40000); g.wait_for_function(ROW + '.length>5', timeout=25000)
        except Exception: raise Skip('www.ekickhub.com did not show its leaderboard')
        def take():
            for t in g.evaluate(ROW):
                m = re.match(rf'(\d+) (.+?) {me} (\d+) (\d+) (\d+) (\d+) [+-]?\d+ \d+ \d+ (\d+) [+-]?\d+ .*?(\d+)$', t)
                if m: got[key(m[2])] = [m[2].title(), int(m[1]), int(m[3]), int(m[4]), int(m[5]), int(m[6]), int(m[7]), int(m[8])]
        take(); box = g.locator('main input').first; end = time.time() + 75      # the list shows 40 players: look up ours by name
        for n in names:
            if any(same(n, k) for k in got) or time.time() > end: continue
            box.fill(n); w = json.dumps(n.split()[0].upper())
            try: g.wait_for_function(f"(()=>{{const r={ROW};return r.length&&r.length<30&&r.some(t=>t.toUpperCase().includes({w}))}})()", timeout=3500)
            except Exception: continue
            g.wait_for_timeout(150); take()
        box.fill(''); g.wait_for_timeout(500); club = None; total = 0
        try:
            g.evaluate("[...document.querySelectorAll('main button')].find(e=>/^\\s*clubs/i.test(e.innerText)&&e.innerText.length<20).click()"); g.wait_for_timeout(3000); L = g.evaluate(ROW); club = next((t for t in L if me.lower() in t.lower()), None); total = len(L)
        except Exception: pass
        try: mt = ek_matches(g)
        except Exception as x: mt = False; rep['review'].append(f'eKickHub: club matches not read ({type(x).__name__}).')
    new = []; ranks = set()
    for k, r in got.items():
        k = key(re.sub(r'\(.*', '', r[0])); r[0] = next((o[0] for o in old if same(o[0], k)), None) or next((n for n in names if same(n, k)), r[0])
        if r[1] not in ranks: new.append(r); ranks.add(r[1])         # one leaderboard place = one player, even with two spellings
    if len(new) < len(old) / 2: raise Skip(f'eKickHub showed only {len(new)} of our {len(old)} players')
    did = put_players('eKickHub', 'EK', new, 3, 2, {2: 'played', 3: 'wins', 1: 'rank'}, lambda r: r[1])
    m = club and re.match(rf'(\d+) {me} WCG · (\d+) members (\d+) (\d+) (\d+) (\d+) (\d+):(\d+) \S+ \S+ (\d+) .*?(\d+)$', club, re.I)
    if m and int(m[3]) == int(m[4]) + int(m[5]) + int(m[6]):
        v = list(map(int, m.groups())); c = P.read('EK', 'club')[0]
        did |= put_club('eKickHub', 'EK', [dict(t=c['t'], rk=v[0], of=max(total, c['of']), pts=v[9], p=v[2], w=v[3], d=v[4], l=v[5], gf=v[6], ga=v[7], motm=v[8], sq=v[1])])
    else: rep['review'].append('eKickHub: the club row could not be read, old club numbers kept.')
    if did or mt: P.stamp('EK')

# ---------- 8. PESBD (pesbdofficial.com) ----------
def pesbd():
    B = 'https://pesbdofficial.com/'; cells = lambda q: [clean(x) for x in re.findall(r'<t[dh].*?</t[dh]>', q, re.S)]; n0 = lambda x: int(re.sub(r'[^\d-]', '', x) or 0)
    table = lambda u: [(r, cells(r)) for r in re.findall(r'<tr.*?</tr>', get(B + u), re.S)]
    # club ranking: both teams together, then each on its own
    clubs = []
    for v, name in (('combined', 'WCG, main and academy together'), ('main', 'WCG main team'), ('academy', 'WCG Academy')):
        T = [c for _, c in table(f'point_table.php?type=Club&filter=overall&view={v}') if len(c) >= 11 and c[0].startswith('#')]; w = next((c for c in T if 'WCG Efootball Club' in c[1]), None)
        if w: clubs.append(dict(t=name, rk=n0(w[0]), of=len(T), pts=n0(w[2]), p=n0(w[3]), w=n0(w[4]), d=n0(w[5]), l=n0(w[6]), gf=n0(w[8]), ga=n0(w[9])))
    if not clubs or clubs[0]['t'] != 'WCG, main and academy together': raise Skip('the PESBD club ranking did not show WCG')
    if any(c['p'] != c['w'] + c['d'] + c['l'] for c in clubs): raise Odd('PESBD club: wins, draws and losses do not add up')
    did = put_club('PESBD', 'PB', clubs)
    # players
    pl = []
    for r, c in table('player_ranking.php?filter=overall&search=WCG'):
        i = re.search(r'player\.php\?id=(\d+)', r)
        if not i or len(c) < 12 or not re.search(r'\bWCG\b', c[1]): continue
        n = IDS['pesbd'].get(i[1]); mp, w, d, l = map(n0, c[2:6])
        if not n:
            if mp: rep['review'].append(f'PESBD: {c[1].split(" WCG ")[0]} plays for WCG there but is not in .github/scripts/players.json (pesbd {i[1]}).')
            continue
        if abs(mp - w - d - l) == 1: mp = w + d + l                      # PESBD's own match count is one off for a player: his results are counted
        if mp != w + d + l: rep['review'].append(f'PESBD: {n}: {w}W {d}D {l}L is not {mp} matches, old numbers kept'); continue
        if mp: pl.append([n, n0(c[0]), mp, w, d, l, n0(c[7]), n0(c[8]), n0(c[9]), 0, n0(c[11])])
    if len(pl) < 20: raise Skip(f'PESBD showed only {len(pl)} of our players')
    did |= put_players('PESBD', 'PB', pl, 3, 2, {2: 'played', 3: 'wins', 1: 'rank'}, lambda r: r[1])
    # matches
    def cup(x):
        x = re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', clean(x))); return ' '.join(w if w in ('PESBD', 'FA') or not w.isupper() else w.capitalize() for w in x.split())
    def rnd(x):
        x = re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', clean(x))); x = re.sub(r'^GW\s*(\d+)', r'Game week \1', x); x = re.sub(r'^R\s*(\d+)', r'Round \1', x); x = re.sub(r'\(L(\d)\)', r'(Leg \1)', x); return x.capitalize() if x.isupper() else x
    def cards(status, pages):
        out = []
        for n in range(1, pages + 1):
            C = re.split(r'<div role="link"', get(B + f'fixtures.php?status={status}&search_club=WCG&page={n}'))[1:]
            for c in C:
                i = re.search(r'match_details\.php\?id=(\d+)', c); g = re.search(r'tournament_details[^>]*>(.*?)</a>\s*<span[^>]*>(.*?)</span>', c, re.S); d = re.search(r'fa-calendar[^>]*></i>\s*(\d{1,2}) ([A-Z][a-z]{2}), (\d\d)', c); t = re.findall(r'<h3[^>]*title="([^"]*)"', c)
                if not (i and g and d and len(t) >= 2): continue
                t = ['WCG' if is_wcg(html.unescape(x)) else nice(html.unescape(x)) for x in t[:2]]; s = re.search(r'gfix-score-plate.*?<span[^>]*>\s*(\d+)\s*</span>.*?<span[^>]*>\s*(\d+)\s*</span>', c, re.S)
                if t.count('WCG') != 1: continue
                out.append((i[1], f'20{d[3]}-{MON.index(d[2]) + 1:02}-{int(d[1]):02}', *t, ' · '.join(x for x in (cup(g[1]), rnd(g[2])) if x), (int(s[1]), int(s[2])) if s else None))
            if len(C) < 30: break
        return out
    old = P.read('PB', 'res'); by = {r[6]: r for r in old}; learn([x for r in old for x in (r[1], r[4]) if x != 'WCG'])
    done = cards('completed', 1 if old else 4); add, fix = [], []
    for i, d, h, a, c, s in done:
        if not s or s == (0, 0) or d > TODAY or 'friendly' in c.lower(): continue
        r = [d, h, s[0], s[1], a, c, i]
        if i not in by: add.append(r)
        elif by[i][2:4] != r[2:4]: fix.append(f'{h} {by[i][2]}–{by[i][3]} → {s[0]}–{s[1]} {a}')
        by[i] = r if i not in by or by[i][2:4] != r[2:4] else by[i]
    res = sorted(by.values(), key=lambda r: (r[0], int(r[6])), reverse=True)[:60]
    if res != old:
        P.write('PB', 'res', res); did = True
        if add: say('PESBD', 'new results', [f'{r[0][8:]}/{r[0][5:7]} {r[1]} {r[2]}–{r[3]} {r[4]}' for r in add])
        if fix: say('PESBD', 'corrected scores', fix)
    did |= put_fixtures('PESBD', 'PB', sorted([[d, h, a, c, ''] for i, d, h, a, c, s in cards('upcoming', 3) if d >= TODAY and 'friendly' not in c.lower()]))

# ---------- run ----------
JOBS = [('eFCOB', efcob), ('COBEG', cobeg), ('TTSBD', ttsbd), ('GKEC', gkec), ('ECOB', ecob), ('EFOB', efob), ('eKickHub', ekickhub), ('PESBD', pesbd)]
def checked(name):
    """this community was read today: its "Updated" date says so, also when nothing was new (players took an old date for old numbers)"""
    d = long(TODAY) + ' (BD time)'
    for b in {'eFCOB': ['EFM'], 'COBEG': ['CBC'], 'GKEC': ['GK'], 'ECOB': ['EC'], 'EFOB': ['EB'], 'eKickHub': ['EK'], 'PESBD': ['PB']}.get(name, []): P.stamp(b)
    if name == 'eFCOB':
        P.t = re.sub(r'(eFCOB</a> club page\. Updated )[^<]*?(?=[.,])', lambda m: m[1] + d, P.t)
        P.t = re.sub(r'(<span id="moUpd">Updated )[^<]*?(?=[.,])', lambda m: m[1] + d, P.t)

def main():
    start = P.t
    for name, job in JOBS:
        before, n = P.t, len(rep['changes']); ms = len(rep['milestones'])
        try:
            job(); checked(name); rep['ok'].append(f'{name}: read'); None if len(rep['changes']) > n else rep['same'].append(name)
        except Exception as e:                      # one community in trouble: put back its old numbers, go on with the next
            P.t = before; del rep['changes'][n:]; del rep['milestones'][ms:]; KNOWN.clear()
            (rep['skipped'] if isinstance(e, Skip) else rep['odd']).append((name, str(e) if isinstance(e, (Skip, Odd)) else f'the page looks different now ({type(e).__name__}: {str(e)[:120]})'))
        KNOWN.clear()
    close = NOW.month % 2 == 0 and (NOW + dt.timedelta(days=1)).month != NOW.month        # last day of a two-month cycle
    fresh = NOW.month % 2 == 1 and NOW.day <= 3
    if close: rep['review'].append(f'Last day of the {MON[NOW.month - 2]}–{MON[NOW.month - 1]} cycle: Stars, Club Rank and Best XI stay open until today\'s matches are finished. Ready to roll over on the next run.')
    if fresh: rep['review'].append(f'The {MON[NOW.month - 3]}–{MON[NOW.month - 2]} cycle is closed: Stars, WCG Club Rank and Best XI can be rolled over now (they need the owner\'s monthly performance sheet).')
    if NOW.weekday() in (6, 0) and NOW.hour < 12 or NOW.weekday() == 6: rep['review'].append('Sunday run: the Players of the Week recap can be made from the numbers above.')
    changed = P.t != start
    if changed and not DRY: open(PAGE, 'w', encoding='utf-8').write(P.t)
    if os.environ.get('OUT_PAGE'): open(os.environ['OUT_PAGE'], 'w', encoding='utf-8').write(P.t)
    o = [f'# WCG data update: {NOW:%A} {long(TODAY)}, {NOW:%H:%M} BD time', '', '**Test run, nothing was saved.**' if DRY else ('Changes saved to the website.' if changed else 'No new data, so nothing was saved.'), '']
    sec = lambda t, L: o.extend([f'## {t}', *[f'- {x}' for x in L], '']) if L else None
    sec('What changed' if not DRY else 'What would change', rep['changes'])
    sec('New milestones', [f'{n} reached **{t} wins** on COBEG ({w} wins in {p} matches). Shown under Achievements automatically.' for n, t, w, p in rep['milestones']])
    sec('News drafts to approve (English and Bangla)', [x for n, t, w, p in rep['milestones'] for x in (f'EN: {n} reaches {t} wins. {n} now has {w} wins in {p} COBEG matches for WCG.', f'BN: {n} {str(t).translate(BN)} জয় পূর্ণ করলেন। COBEG-এ {str(p).translate(BN)} ম্যাচে তাঁর জয় এখন {str(w).translate(BN)}।')])
    sec('Skipped sites (old numbers kept)', [f'**{a}**: {b}' for a, b in rep['skipped']]); sec('Looks wrong (old numbers kept)', [f'**{a}**: {b}' for a, b in rep['odd']])
    sec('No new data', [', '.join(rep['same'])] if rep['same'] else []); sec('For you to look at', rep['review'])
    txt = '\n'.join(o).replace('@', '@\u200b').replace('<', '&lt;'); print(txt)
    if os.environ.get('GITHUB_STEP_SUMMARY'): open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8').write(txt + '\n')
    if os.environ.get('RUN_REPORT'): json.dump({'changed': changed, 'skipped': rep['skipped'], 'odd': rep['odd'], 'summary': txt}, open(os.environ['RUN_REPORT'], 'w', encoding='utf-8'), ensure_ascii=False)

if __name__ == '__main__': main()
