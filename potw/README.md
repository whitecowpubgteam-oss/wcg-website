# READ FIRST: new since 2 Jan 2027 (Romel)
- **10 players, not 12.** Poster = `python3 tools/potw/make_week.py tools/potw/last-spec.json` (design 1 "Squad photo", 1620x2025; changes to design 3 "Player cards" by itself when somebody has no cut-out). make_potw.py and styles A-D are OLD, do not use them, even if a job prompt says so.
- First used for the poster of Monday 4 January 2027. Last week's poster (22-27 Dec, 12 players) stays as it was.
- Look at the picture before publishing (every face visible). In window.NHOW write "10 players" and the exact days, communities and points, English and Bangla.
- No Facebook text.
- Romel, 2 Jan 01:25 about the group posters: "too much colour, not clear enough, players look hidden, we should highlight players". Before Monday give make_week.py the same look as tools/group/group.py: neutral dark background, no coloured glow on the players, bigger and brighter cut-outs with the thin light edge, two clean rows, nobody covered, smaller list.

# Weekly "Players of the Week" poster


Runs every Monday (Asia/Dhaka) after the live-update task has refreshed all community stats.

1. `python3 tools/potw/week.py snap YYYY-MM-DD` — saves every player's current stats (club performance sheet, eFCOB, GKEC, ECOB, EFOB, total MOTM) to `snapshots/YYYY-MM-DD.json`.
2. `python3 tools/potw/week.py pick snapshots/<last week>.json snapshots/<today>.json "<Mon> – <Sun> <Mon YYYY>" <STYLE> potw/<YYYY-MM-DD>.jpg`
   picks up to 12 players by real gains that week: 3 per win, 1 per draw, 5 per MOTM, 0.5 per goal.
   The club sheet and the community stats are never added together (the bigger counts). Writes `last-spec.json`.
   No gains anywhere = no poster that week.
3. `python3 tools/potw/make_potw.py tools/potw/last-spec.json` — renders the poster (1–12 players). Styles: A Night grid, B Podium, C Matchday white, D Pitch. The chosen style is in `config.json`.
4. `python3 tools/potw/publish.py potw/<YYYY-MM-DD>.jpg "<week>" tools/potw/last-spec.json` — first slide of the hero carousel (#fCar, between `<!--POTW-SLIDE-->` markers) + first News item (keeps the latest 4 POTW news items).

## Scorecards (extra source)
Match Centre scorecards (mc/*.jpg, COBEG/PESBD) show every WCG player's result and goals per match. For the week's scorecards,
write `extra-<YYYY-MM-DD>.json` (one item per player per match: {"n": site name, "w","d","l","g","motm","src"}) and pass it as the
last argument to `week.py pick`. Names must be the site squad names (check with wcgSqName); e.g. "Tanvir Ahmed Tanin" = "Tanvir Ahmed".
Use `"srcs"` in the spec for the badge text when not all communities are covered.

## Individual cards (from 21 Dec 2026)
`publish.py` also runs `make_card.py <spec>`: one 1080x1350 "Player of the Week" card per player on the poster
(Pitch-night style: points, played, W–D–L, goals, MOTM, matches) in `potw/cards/<YYYY-MM-DD>/<key>.jpg`, and puts them at the
top of `window.POTWP` in index.html (newest 8 weeks). The player pop-up and the member's own profile show them with a Download button.
Photos: cut-out from `tools/potw/cut/<key>.png` or `tools/stars/cut/<key>.webp` if one exists (made by hand), else the site photo in a round frame.
Commit `potw/cards` with the poster.

## Home slider length (Romel's request, 24 Dec 2026)
Keep every slide in the home slider (#fCar); never remove one without his say. When it has 8 or more slides, say so in the
report to him, list the slides by title, and ask which to take out. publish.py prints "REPORT TO ROMEL" when that is the case.

## Facebook teaser (every time; Romel, 25 Dec 2026)
After publishing, also make the teaser and a Facebook text that does NOT give away the names: see `tools/teaser/README.md`.

## COBEG MOTM (26 Dec 2026)
The site total `mt` now includes COBEG's own all-time MOTM (`mo.cb`). week.py takes it out again: a week's COBEG MOTMs come only from the scorecards (extra file), so nothing is counted twice.

## MOTM sources (28 Dec 2026)
week.py compares only ef+gk+ec+eb MOTM between snapshots. eKickHub (`ek`), COBEG (`cb`) and scorecard (`sc`) MOTMs are left out of the snapshot difference; give them as `motm` in the extra file.
Match results known only as text with player scores (tools/scorecard/*.json) also go in the extra file.
