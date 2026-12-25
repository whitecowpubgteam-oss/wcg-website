# WCG Club Rank cards
Top 8 of the club's Player Performance Database (PPD 3.0), design A "Crest", one card per player in `rank/<period>/<key>.jpg`,
listed in `window.RANKP` (current period only) and shown in the player pop-up + own profile with a Download button.

Monthly (Romel sends the new PPD around the 30th):
1. Replace the RAW block in index.html (`name|points|win%|P|W|D|L|GF|GA`) and the period text "Player Performance Database 3.0 · <period>".
2. Serve the repo on :8765 and run `python3 tools/rank/make_rank.py 8`.
3. Commit `index.html rank/`.
Photos: cut-outs in tools/potw/cut or tools/stars/cut by player key; else the site photo in a round frame.

## Top 8 group poster (Facebook + news)
After make_rank.py: `python3 tools/rank/poster_alt.py D rank/<slug>/poster.jpg 2` (line-up + table design, approved Dec 2026).
Then save a 1080x1350 copy as news-rank-<period>.jpg, add a home-slider slide (after the Stars slide) and a news item
(before the latest POTW news item), like news-rank-novdec.jpg.

## Home slider length (Romel's request, 24 Dec 2026)
Keep every slide in the home slider (#fCar); never remove one without his say. When it has 8 or more slides, say so in the
report to him, list the slides by title, and ask which to take out. publish.py prints "REPORT TO ROMEL" when that is the case.

## Facebook teaser (every time; Romel, 25 Dec 2026)
After publishing, also make the teaser and a Facebook text that does NOT give away the names: see `tools/teaser/README.md`.
