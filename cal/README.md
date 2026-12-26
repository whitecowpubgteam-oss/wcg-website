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
Votes (since 26 Dec 2026): Firestore `votes/{card file name}` = {close, c:{player: votes}} (public totals) and
`ballots/{card}_{uid}` (private: voter + admin only). The database itself checks closing time, match and player.
**A new scorecard's vote only opens after the ADMIN's browser has loaded the site once**: after publishing a scorecard (or changing its
player list or date) open https://wcgefootball.com in the cloud browser (signed in as the club Gmail), wait ~15 s, then check
.../documents/votes?pageSize=300 has the new card. Totals are read from there too. `fanvotes` = old votes, admin only.

## Every live update also does this (Romel, 24 Dec 2026: keep the site up to date and free of errors, don't wait for him)
- MORNING RUN (08:50) ONLY: refresh every player's COBEG stats (CBALL), see tools/cobeg/README.md. Extra budget 5 US cents.
- eFCOB club numbers sit in SEVERAL places. Change them all together: the hero `.club4`, the hero side card ("N matches · N wins"),
  `#rkEf` (matches, wins/draws, points, market value + "Updated" date), the About paragraph (English and its copy in the BN
  dictionary) and the Bangla text. Read them from the eFCOB club page, "Ranking" tab.
- eFCOB walkovers go in RS as [comp, date, home, "W/O" on the winner's side, "" on the other, away].
- news/results-<month>-<year>.html: refresh results, next matches, Bangla text and dateModified when something changed.
- Refresh the "checked <date>" lines (eFCOB and COBEG) when those sources were read.
- After any change run `python3 tools/health.py` with the repo served on :8765: no JS errors, broken images, dead links, missing cards.

## eFCOB season stats for EVERY squad player (24 Dec 2026)
- index.html `const EF` = {key: [played, goals, wins, draws, losses, "win%", points]}, eFCOB 2025/26; key = squad name, lowercase, letters and digits only.
- Refresh all players when WCG has played a new eFCOB match: open https://www.efcob.com/compare-players?players=<id>,<id> in the cloud browser
  (two players a page; wait for "Appearances"). Ids are in tools/cal/efcob-players.json (Antu and Protham: find them with the search box there and add them).
- eFCOB names can differ: "Sabid Sultan" = Muhammad Sabid, "Dewan Mehetesham Dewan" = Dewan Mehetesham, "Md Rifat Hossain" = Rifat Hossain.
- Compare the squad list on the club page (Squad tab) with that file, so a new player is never missed. Skip players with 0 matches.
- A player added to EF for the first time also needs the same numbers as `ef` in the latest tools/potw and tools/stars snapshots,
  or the next weekly/monthly awards count the whole season as that week's gain.

## COBEG club record and dates (needed by the private /control/ dashboard)
Each COBEG scrape: also refresh the numbers in `/*CBC-START*/ ... /*CBC-END*/` (from the page's meta description: all-time club
rank, matches, W-D-L), and always write the date in a COBEG result's round text ("Matchday 9 · 26 Dec 2026"). If you rename a data
constant in index.html, read tools/control/README.md and run its test.
