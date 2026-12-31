# App: Matches page (Romel approved 31 Dec 2026)
Upcoming (next match, 7-day strip, In form), Results (last 10, totals), Scorecards (MOTM hero, Match heroes) and one page per match (all player results, YOU, Share my result, original scorecard, fans' vote).
Everything is read by itself: fixtures (wcgFixtures), results (RS_ALL, CB_ALL, GK, EC, EB) and scorecards (window.MC with the score of every player). A new scorecard in window.MC with its 12 player scores (4th value 1 = MOTM) updates heroes, In form and the match page. No MOTM named = "BEST GAME" (biggest win).
In form = last 10 scorecards, at least 2 games, most wins, then goal difference; only players with a cut-out photo.
Code in index.html: "Matches (31 Dec 2026)" in the app block, CSS "/* Matches page */" in #stad. patch.py, mock.* = one-time, do not run again. Test: python3 tools/matchpage/test.py dlbs, look at /tmp/mt_*.png.
