# WCG Big Wins (every FRIDAY, in News and the home slider; Romel, 25 Dec 2026)

> Since 1 Jan 2027: style N (Neon Esports Dark) is the default, 7 players (5, 4 or 3 on quiet weeks), all cut-outs from cut/ + HDS. After --publish run `python3 tools/light.py` and `python3 tools/pages.py`. No Facebook text or teaser.

The five biggest individual wins of the week, read from the Match Centre scorecards (`window.MC`). Our own idea and look; never copy
COBEG's "Top Performance" name or design. Romel approved design D (line-up) with B (tiles) as the backup, 25 Dec 2026.

1. Make sure all scorecards of the week are in `window.MC` with field 6 (players' scores) and field 7 (date).
2. With a local server on port 8765, every Friday (week = last Friday to yesterday, Thursday, Dhaka dates):
   `python3 tools/bigwins/make.py <last Fri> <Thu> bigwins/<today Fri>.jpg --publish`
   It prints the ranking, picks the style by itself and adds the News item (newest 4 kept) and replaces the one
   Big Wins slide in the home slider (between the `BIGWINS-SLIDE` markers).
   "NO POSTER" = fewer than 3 players won by 2 or more: skip it this week.
3. Open the image: faces visible, names and scores match the scorecards. Then commit index.html + bigwins/, push, mirror to the artifact.
4. Report to Romel: the five players and scores, send him the poster file, and an English + Bangla Facebook text
   (hashtags #WCG #WCGBigWins #eFootball). If the poster fell back to style B, name the players who need a good photo
   (clear, WCG jersey, head to waist).

Rules: goal difference, then goals scored, then newest; one win per player. Show only the opponent CLUB, never the losing player's name.
New cut-out photo: save it in `tools/potw/cut/<key>.png` and add its face position to `FACE` in make.py.

The first poster (`bigwins/2026-12-25.jpg`) covers 21 to 24 Dec. The next one is Friday 1 Jan 2027 for 25 to 31 Dec.

## Facebook teaser (every time; Romel, 25 Dec 2026)
After publishing, also make the teaser and a Facebook text that does NOT give away the names: see `tools/teaser/README.md`.
