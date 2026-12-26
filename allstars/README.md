# "One club. N stars" poster (every Friday; Romel, 25 Dec 2026)

One WCG player from each community with his score, the opponent and the opponent's club. Design A1 ("pop-out", heads come out of the cards; the design Romel confirmed). Goes in News AND the home slider.
1. Collect real played matches from the last 7 days (at most 10 if a community had none). Never use walkovers: skip "AUTO WIN", 0-0 auto results,
   "Home Player"/"Away Player", and 1-0 rows from a match the club won 12-0 or 36-0 style.
   | Community | Where |
   |---|---|
   | COBEG, PESBD, eKickHub | the scorecards Romel sends (mc/*.jpg, window.MC). Read the opponent's name from the picture. |
   | ECOB | https://ecob27.xyz/club/view.php?club_id=19 lists player ids; each player-profile.php?id=ECOB-… has "match-card" blocks, newest first (names, score, W/D/L; no date). The opponent's club: look for the name in club/view.php?club_id=1..130; the date: club/fixture.php?club_id=19. |
   | EFOB | https://www.efob.net/player-rankings?search=WCG&page=1,2 lists ids; player-profile/<id>/history has date, tournament, opponent, score. The opponent's club is on his own profile ("Current Club"). |
   | eFCOB | https://www.efcob.com/player/<id> (ids: tools/cal/efcob-players.json), "Detailed overview": home club, away club, opponent, home-away score. The match page has the date. Needs a real browser (Firecrawl scrape with waitFor 6000 works, about $0.001 each). |
   | GKEC | cloud browser only: https://gkecbd.com/player_profile.php?key=GKEC-PL-… (ids in window.GK), "Matches" tab: date, opponent, tournament, score. Opponent's club: match the date with the club's result in RS. |
   | TTSBD | cloud browser: club page > "Match Records". Failed to load on 25 Dec 2026 ("could not be loaded"); try once each week, else leave it out. |
2. Pick the biggest win per community (goal difference, then goals). Each player only once: when a player is best in two communities, choose the split
   with the biggest total and give the other place to the next best player. Players who left the club (WCG_LEFT) and "Test Player" never appear.
3. Write `spec-<YYYY-MM-DD>.json` (best win first, 4 to 8 players; fewer than 4 = no poster that week) and run
   `python3 tools/allstars/make.py tools/allstars/spec-<date>.json --publish` with the repo served on :8765. LOOK at the poster before pushing.
4. Send Romel the poster with a ready Facebook caption and hashtags. Name anybody without a cut-out, so he can send a photo.
