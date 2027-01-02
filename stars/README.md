# NEWEST RULE: see "POSTER PLAN AND STAR SCORE" in tools/README.md (2 Jan 2027). It replaces the "PPD only" and "six awards" parts below.

# Monthly "Stars of the month" poster

- `snapshot.py YYYY-MM` saves every player's stats (from index.html) to `snapshots/YYYY-MM.json`.
- `make_poster.py spec.json` renders the Stadium-night poster (4 players) to `spec.out` (+ `-full.jpg`).
- `cut/<key>.webp` = cut-out, stadium-graded player photos. key = name lowercased, letters/digits only
  (fahim, shojibhossain, abdullahalrafi, mdraju). New photos are cut out by hand (cutgen.py + proc.py), not by the scheduled task.
- No cut-out: pass `"photo"` (site photo path from the snapshot) and the player shows in a gold frame.
- `make_single.py singles.json` renders one personal "Star of the month" poster per player (list of specs, see single-2026-11-12.json) into stars/<YYYY-MM>/<key>.jpg; add each to the STARP list in index.html (between /*STARP-START*/ and /*STARP-END*/) so it shows in the player pop-up and on their profile with a download button.

## Home slider length (Romel's request, 24 Dec 2026)
Keep every slide in the home slider (#fCar); never remove one without his say. When it has 8 or more slides, say so in the
report to him, list the slides by title, and ask which to take out. publish.py prints "REPORT TO ROMEL" when that is the case.

## Facebook teaser (every time; Romel, 25 Dec 2026)
After publishing, also make the teaser and a Facebook text that does NOT give away the names: see `tools/teaser/README.md`.

## COBEG MOTM (26 Dec 2026)
`mt` now includes COBEG's own total (`mo.cb`). The 2026-12 snapshot was given the matching COBEG baseline, so January's difference counts only new awards, not all old ones.

## NEW from 2 Jan 2027 (Romel): "Stars of the Season", 6 stars, one award each
Design in season/poster.py (big gold star, 3 large players, 3 cards) and season/cards.py (personal card: big photo, little text). Output goes to /tmp; numbers are typed in the two files.
- NOT a ranking: the Club Rank poster (Top 8 by PPD points) already does that and stays as it is, every month when Romel sends the PPD (about the 30th).
- From February: Top scorer, Best win rate (wins / matches), Hardest to beat (losses / matches), Goal Machine (goals / match), Most improved (places climbed in the PPD), Most wins. ALL SIX FROM THE PPD ONLY (Romel, 2 Jan 2027): no MOTM, no clean sheets, nothing from community sites, no all-time numbers.
- Minimum 10 matches a month (20 for two months). One player, one award: if he is best at two, he takes the bigger one and the next player gets the other; say so in the explanation.
- Send Romel the 6 names with numbers FIRST; he says OK or changes one. Then poster, cards (STARP), News and window.NHOW (English and Bangla, exact numbers and who came close).
- Nov-Dec 2026 only: MOTM King and Clean Sheet King were all-time records (blue).
