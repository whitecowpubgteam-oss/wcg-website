# WCG match calendars, all-fixtures list and fans' MOTM vote

## Where fixtures come from (index.html)
- eFCOB: `const UP` (exposed as window.UP_ALL)
- GKEC `/*GK-START*/` fx, ECOB `/*EC-START*/` fx, EFOB `/*EB-START*/` fx
- COBEG, PESBD, TTSBD and anything else: `/*FXM-START*/ window.FXM.fx` rows
  `[community, "2026-12-27T21:30:00+06:00" or "2026-12-27" or "", home, away, competition]`
- Fixtures the admin adds on the site (Matches > "Admin: add a fixture") are stored in Firestore
  collection `fixtures` (public read). Copy them into FXM so they reach the calendars:
  https://firestore.googleapis.com/v1/projects/wcg-efootball/databases/(default)/documents/fixtures
  (fields c, t, h, a, comp).

`window.wcgFixtures()` merges and de-duplicates all of these (key = community + date + opponent),
drops past matches, and marks `live` (kick-off to +2 h) and `today`. The "All WCG matches" panel
in #matches, the live ticker and the calendars all use it.

## Calendars
    (python3 -m http.server 8765 >/dev/null 2>&1 &); sleep 1.5; python3 tools/cal/make_cal.py
writes cal/all.ics and one file per combination of communities (cal/cobeg-gkec.ics, ...),
127 files. Timed matches: alert 1 hour before. Date-only matches: all-day, alert 10:00.
Run it after every fixture change and commit cal/.

## Fans' MOTM vote
Each Match Centre scorecard (`/*MC-START*/`, kind "score") needs field 6, the WCG players read
from the scorecard image: `[[name, WCG goals, opponent goals, 1 if official MOTM], ...]`,
and field 7, the ISO match date. Voting is open until 3 days after that date (23:59 BD time).
Votes: Firestore collection `fanvotes`, doc id `<card file name>_<uid>`, one per approved member.
Public read: .../documents/fanvotes?pageSize=300 (fields m, u, p).
