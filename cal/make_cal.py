#!/usr/bin/env python3
"""Build the WCG match calendars (cal/*.ics) from the fixtures on the website.

Run from the repo root with the site served on port 8765:
  (python3 -m http.server 8765 >/dev/null 2>&1 &); sleep 1.5; python3 tools/cal/make_cal.py
It loads the page, calls window.wcgFixtures() (eFCOB UP, GKEC, ECOB, EFOB and FXM blocks),
and writes cal/all.ics plus one file per combination of communities (e.g. cal/efcob-gkec.ics).
"""
import hashlib, itertools, json, os, sys, datetime as dt
from playwright.sync_api import sync_playwright

COMMS = ['eFCOB', 'COBEG', 'PESBD', 'TTSBD', 'GKEC', 'ECOB', 'EFOB']
SLUG = {'eFCOB': 'efcob', 'COBEG': 'cobeg', 'PESBD': 'pesbd', 'TTSBD': 'ttsbd', 'GKEC': 'gkec', 'ECOB': 'ecob', 'EFOB': 'efob'}
URL = os.environ.get('WCG_URL', 'http://localhost:8765/index.html')
BLOCK = ('googleapis', 'gstatic', 'cloudinary', 'youtube', 'firebase', 'emailjs', 'facebook', 'konami')


def fixtures():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.route('**/*', lambda r: r.abort() if any(k in r.request.url for k in BLOCK) else r.continue_())
        pg.goto(URL, wait_until='domcontentloaded')
        pg.wait_for_function('typeof window.wcgFixtures==="function"', timeout=20000)
        fx = pg.evaluate('wcgFixtures().map(x=>({c:x.c,t:x.t,h:x.h,a:x.a,comp:x.comp,key:x.key,timed:x.timed,day:x.day}))')
        b.close()
    return fx


def esc(s):
    return str(s).replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,').replace('\n', '\\n')


def fold(line):
    out, b = [], line.encode('utf-8')
    while len(b) > 74:
        cut = 74
        while (b[cut] & 0xC0) == 0x80:
            cut -= 1
        out.append(b[:cut].decode('utf-8'))
        b = b' ' + b[cut:]
    out.append(b.decode('utf-8'))
    return '\r\n'.join(out)


def event(x, stamp):
    title = f"{x['h']} vs {x['a']} ({x['c']})"
    desc = f"{x['comp']}\nCommunity: {x['c']}\n" + ('' if x['timed'] else 'Kick-off time not announced yet.\n') + 'All WCG matches: https://wcgefootball.com/#allFx'
    L = ['BEGIN:VEVENT', 'UID:' + hashlib.sha1(x['key'].encode()).hexdigest()[:20] + '@wcgefootball.com', 'DTSTAMP:' + stamp]
    if x['timed']:
        start = dt.datetime.fromisoformat(x['t']).astimezone(dt.timezone.utc)
        L += ['DTSTART:' + start.strftime('%Y%m%dT%H%M%SZ'), 'DURATION:PT1H']
        alarm = 'TRIGGER:-PT1H'
    else:
        d = dt.date.fromisoformat(x['day'])
        L += ['DTSTART;VALUE=DATE:' + d.strftime('%Y%m%d'), 'DTEND;VALUE=DATE:' + (d + dt.timedelta(days=1)).strftime('%Y%m%d'), 'TRANSP:TRANSPARENT']
        alarm = 'TRIGGER:PT10H'
    L += ['SUMMARY:' + esc(title), 'DESCRIPTION:' + esc(desc), 'URL:https://wcgefootball.com/#allFx',
          'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + esc(title), alarm, 'END:VALARM', 'END:VEVENT']
    return L


def calendar(name, evs, stamp):
    L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//WCG eFootball Club//Match calendar//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
         'X-WR-CALNAME:' + esc(name), 'X-WR-TIMEZONE:Asia/Dhaka', 'X-WR-CALDESC:' + esc('WCG eFootball Club fixtures from wcgefootball.com'),
         'REFRESH-INTERVAL;VALUE=DURATION:PT6H', 'X-PUBLISHED-TTL:PT6H']
    for x in evs:
        L += event(x, stamp)
    L.append('END:VCALENDAR')
    return '\r\n'.join(fold(l) for l in L) + '\r\n'


def main():
    fx = [x for x in fixtures() if x['day']]
    stamp = dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    os.makedirs('cal', exist_ok=True)
    n = 0
    with open('cal/all.ics', 'w', encoding='utf-8', newline='') as f:
        f.write(calendar('WCG matches', fx, stamp)); n += 1
    for r in range(1, len(COMMS)):
        for combo in itertools.combinations(COMMS, r):
            evs = [x for x in fx if x['c'] in combo]
            fn = 'cal/' + '-'.join(SLUG[c] for c in combo) + '.ics'
            with open(fn, 'w', encoding='utf-8', newline='') as f:
                f.write(calendar('WCG matches · ' + ', '.join(combo), evs, stamp)); n += 1
    by = {}
    for x in fx:
        by[x['c']] = by.get(x['c'], 0) + 1
    print(f'{len(fx)} dated fixtures {json.dumps(by)} -> {n} calendar files in cal/')


if __name__ == '__main__':
    sys.exit(main())
