# WCG Best XI (monthly, on the 28th; Romel chose the green pitch with 7 subs on 25 Dec 2026)

1. Make sure COBEG, eFCOB, GKEC, ECOB, EFOB and eKickHub numbers in index.html are fresh.
2. `python3 tools/bestxi/points.py` (adds up all communities; prints the ranking), then
   `python3 tools/bestxi/make.py "January 2027" bestxi/2027-01.jpg --publish` (News + one home slide, always replaced).
3. LOOK at the poster, run tools/health.py, commit, push, mirror.
Points out of 100: win rate 50 (smoothed with 60 average matches), wins 25, MOTM 15, number of communities 10 (5+ matches there). Never change the formula without Romel.
Top 11 = team, 12-18 = subs. Attack = most goals a game, goalkeeper and defence = fewest conceded a game (club list), the rest midfield. Captain = most points.
last.json = the ranking of the last published poster: say in the report who came in, who went to the bench, who moved up.
A player needs a cut-out in tools/milestone/players.json; if one is missing, tell Romel whose photo is needed (do not skip him silently).
Differences with Club Rank are normal: Club Rank is the PPD of one period, this is all communities together. ECOB shows no draws; PESBD and TTSBD have no player stats.

MOTM includes COBEG's own total since 26 Dec 2026 (before that it was missing, so the first December poster showed too few).
The numbers are career totals (COBEG, ECOB, EFOB, eKickHub all-time; eFCOB 2025/26 season; GKEC 2026), not one month. The poster says "up to <date>" (Romel asked, 26 Dec 2026).
Redo of a poster in the same month: new file name (2026-12b.jpg), take the old News row out, and add the new picture to tools/alerts/last.json so no second alert goes out.
The poster has an explanation panel (periods, points, questions and answers) since 26 Dec 2026: Romel wants no player to have to ask. Keep it.
