# COBEG all-time stats + automatic win milestones

- index.html `CBALL` (between `const CBALL=` and `/*CBALL-END*/`): every WCG player's public COBEG all-time stats
  [site name, district, played, wins, goals, win %, all-time rank, MOTM]. MOTM = COBEG's own Man of the Match total (added 26 Dec 2026 after a captain asked why it was so low). Shown on player profiles ("COBEG all-time").
- index.html `window.CBMS` (between `/*CBMS-START*/` and `/*CBMS-END*/`): win milestones detected automatically.
- The page then shows, in Players' achievements → Milestones:
  - new milestones from CBMS (e.g. "Shojib Hossain reaches 200 wins"),
  - live "Road to N wins" bars from CBALL on each player's latest milestone,
  - "Next up on COBEG": the 3 players closest (10 wins or fewer) to their next 50-win milestone (50, 100, 150, ...).

**Refresh EVERY MORNING in the 08:50 live update** (Romel said yes on 25 Dec 2026; about 57 pages, 5 US cents a day, on top of
the normal live update cost; not in the 20:00 run). If CBALL already has today's or yesterday evening's numbers, the Players of the Week
task doesn't scrape again. Ready code for the Composio workbench: scrape_workbench.py (all pages in about 35 seconds).
A missing player keeps the old row. If wins drop or more than 5 pages fail, don't publish those rows.
How: scrape the pages in players.json (see update.py docstring),
save the results as JSON, run `python3 tools/cobeg/update.py <scraped.json> <YYYY-MM-DD>`, commit index.html.
Public stats only: never copy UIDs, devices or emails.

## Win clubs (24 Dec 2026)
`#wclub` in Players achievements lists every player at 50/100/150/200+ wins straight from CBALL, so players who passed a mark before
automatic tracking began (like Muhammad Sabid) are shown too. It updates itself; nothing to edit by hand.

The top slideshow (#aSl) shows an automatic WCG card for every player with 100+ wins in CBALL, most wins first, auto-sliding every 3.5 s.
