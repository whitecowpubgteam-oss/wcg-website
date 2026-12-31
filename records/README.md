# WCG Record Holders (monthly, 5th, 09:25 UK; Romel, 26 Dec 2026)
1. Refresh the community data first (COBEG official + MOTM, tools/cobeg), then `python3 tools/bestxi/points.py`.
2. `python3 tools/records/make.py "<date>" records/<yyyy-mm>.jpg` prints the holders. Read the COBEG "Career Statistics" box of the Most wins and Best win rate holders and put [played, wins, MOTM] in career.json (remove players without the box).
3. Run it again, LOOK at the poster, check the sums it prints, then run with `--publish`. It replaces the REC-SLIDE and adds News + the explanation.
4. Delete tools/bestxi/now.json (points.py makes a new one; last.json belongs to Best XI).
Rules: big numbers = official matches only. COBEG Career box = All-Time PLUS unofficial matches, so never add the two. Win rate needs 100+ matches. Every record shows its dates.
"How we calculated this": window.NHOW in index.html, key = News picture path, {en:[[heading,text]],bn:[...]}. The site pop-up, the slider pop-up and the app's News page show it by themselves (window.howHTML). Any other poster can use it too.
Design C (black and gold line-up) is Romel's choice, 26 Dec 2026. Text on the website calls the unofficial totals "the small line on the poster".
Facebook teaser: `python3 tools/records/make.py "<date>" /tmp/teaser.jpg --teaser` (black shapes, names hidden; keep it out of the repo).
One player with two or more records gets one wide box with all the numbers, never the same photo twice (Romel, 31 Dec 2026). make.py does this by itself.
