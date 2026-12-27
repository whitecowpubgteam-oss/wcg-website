# WCG app screens
app.html = the app's own screens; put.py installs them in index.html. phase1_test.py, phase2_test.py, t2.py, card_test.py = tests (need the local server on 8765, started from the repo root).
## WCG card (27 Dec 2026, Romel's choice: styles game, white, bd, side; game first. He removed ticket and board (tactics) on 27 Dec: don't bring them back)
- `window.wcgTC` in app.html. Shown in Awards > My cards and in My profile (app only); a player sees only his own card.
- Score = tools/bestxi/points.py formula, worked out live from the page's numbers, for everybody from the first match (Romel: "C all"). If that formula ever changes, change both.
- "#n in the club" only for the top 20; the others see COBEG goals on the game style.
- Photos: cut-outs from tools/milestone/players.json. After adding one: `python3 tools/app/cuts.py`, then `python3 /home/claude/appbuild/put.py`, and commit `cut/` with index.html. Everyone else gets the normal photo in a round frame.
- Match Check-In: preview shown, waiting for his yes on the database rule.
- Extra cut-outs only for the app card: tools/app/extra_cuts.json (added 27 Dec 2026: Romel, Ridoy, Bandhan, Rafy, Ruhul Amin, Fahim Moon). `wide` in pics() = half-body photos whose shoulders touch the picture edge. Without a cut-out: the player's own profile photo in an arch; the 112px club photos stay round. Romel did not like the round frame.
Home (27 Dec, Romel's choice): compact match box, Website button on every tab, search icon on every tab since Phase 3A, countdown only for a match with a real kick-off time.

## Phase 3A (27 Dec 2026): no database change
- Viewer: `img(path)` = full-screen picture with pinch, double-tap, drag, Save, Share. All pictures in the app use it.
- `wcgSend(blob,name,text,share)`: phone share window, or saves the picture when sharing is not possible.
- Countdown: `cdT(ms)`: "Kick-off in 2h 15m", "Starting soon" under 15 minutes. Home shows today's match with a known time first. Date-only matches have no countdown.
- Search `find()`: players, leagues, opponents, matches, results, news. `opp()` = record against one club, `league()` = one league, `past()` = results + scorecards.
- Player sheet: `pvx()` adds totals, public profile info (wcgPubOf: device, formation, style only), Compare, Share card. The WCG score is NOT shown for others (Phase 3B, Overall Rating).
- Vote bars after voting: public totals in votes/{match}, renewed every 15 s while the window is open.
- Test: tools/app/phase3_test.py.
- Phase 3B waits for Romel: Match Check-In (needs a database rule), Overall Rating.
