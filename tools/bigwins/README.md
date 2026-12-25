# WCG Big Wins (weekly, Mondays, in News)

The five biggest individual wins of the week, read from the Match Centre scorecards (`window.MC`). Our own idea and look; never copy
COBEG's "Top Performance" name or design. Romel approved design D (line-up) with B (tiles) as the backup, 25 Dec 2026.

1. Make sure all scorecards of the week are in `window.MC` with field 6 (players' scores) and field 7 (date).
2. With a local server on port 8765, after the Players of the Week poster is published (week = last Monday to yesterday, Dhaka):
   `python3 tools/bigwins/make.py <Mon> <Sun> bigwins/<today>.jpg --publish`
   It prints the ranking, picks the style by itself and adds the News item (second, after POTW; newest 4 kept). Not a home slide.
   "NO POSTER" = fewer than 3 players won by 2 or more: skip it this week.
3. Open the image: faces visible, names and scores match the scorecards. Then commit index.html + bigwins/, push, mirror to the artifact.
4. Report to Romel: the five players and scores, send him the poster file, and an English + Bangla Facebook text
   (hashtags #WCG #WCGBigWins #eFootball). If the poster fell back to style B, name the players who need a good photo
   (clear, WCG jersey, head to waist).

Rules: goal difference, then goals scored, then newest; one win per player. Show only the opponent CLUB, never the losing player's name.
New cut-out photo: save it in `tools/potw/cut/<key>.png` and add its face position to `FACE` in make.py.

Note for Monday 28 Dec 2026: an early poster (21 to 24 Dec, `bigwins/2026-12-25.jpg`) is already in News (Romel asked, 25 Dec). When the
full-week poster (21 to 27 Dec) is published, take that early item out of `const N` so the week isn't shown twice.
