# WCG work files (branch `work`, not on the public website)

> **NO FACEBOOK (Romel, 31 Dec 2026).** Daily, weekly and monthly poster jobs: no Facebook text, caption or teaser, even if the job's own message still asks for it. Publish on website and app, then report in one or two short lines. Make Facebook material only when he asks for it.
Moved off `main` on 26 Dec 2026 so visitors can't open them. In the clone they still sit in `tools/` (a git worktree), so every command
`python3 tools/...` is unchanged. New clone: `bash <(git show origin/work:setup.sh)` from the repo root.
A commit on main also saves and pushes tools/ by itself (post-commit hook). By hand: `bash tools/save.sh`.
The branch is still public on GitHub: write nothing private here.
Google pages (stories, Bangla, sitemap): tools/pages.py, see tools/pages/README.md.

## Phone fixes in index.html (31 Dec 2026, style block `mfix`)
- Ticker: the label says LIVE only while the match on screen is being played (2 hours from kick-off), otherwise LATEST.
- tawk.to turns its green circle back on by itself. The class `tkoff` on `<html>` hides it until the visitor opens the chat. Website only, not the app.
- The December coins countdown ends at `2027-01-01T00:00:00+06:00` (midnight BD time). Always write the +06:00.

## Trophy Cabinet (31 Dec 2026)
- index.html: section `#trophies` (between TROPHY-START/END), style `tkcss`, script `tkjs` (between TKJS-START/END). Pictures in `trophies/`. App: Awards > Trophies uses the same HTML (`wcgTro.html()`).
- New title: draw a cup (tools/trophies/t3.c, go3.py, cut.py), add it to the section, a line to `C` in `tkjs`, the Bangla words to `B`, and change "4 times champions". Test: tools/trophies/test.py (needs the local server).
- Yasin Mahmud left the club. His name is allowed ONLY here, as leader of the DES 2025 title. Nowhere else.
- Flash on phones (31 Dec 2026): an animated full-screen pop-up needs `will-change` on every animated part, or the phone drops it for one frame when the animation ends. Test: tools/trophies/test_flash.py.

## Back button on the website (31 Dec 2026, script `backjs` in index.html)
The phone's Back closes the open window first (pictures .plb, .tkV, trophy .tkS, player .pcd, vote .fvo, dialogs). A new kind of window: add its selector to `Q`. Test: tools/test_back.py. The app has its own Back (`layer`). The profile page (#acct) too: Back does the same as its own arrow (Romel said yes, 31 Dec).
Founding years (Romel, 31 Dec 2026): WhiteCow Gaming est. 2020; WCG eFootball Club est. February 2022. Never mix them on posters or pages.

## PESBD and EFOB results (added 1 Jan 2027)
- PESBD = pesbdofficial.com, public, read by `.github/scripts/update_data.py` (`pesbd()`): club ranking (main + academy together first), players (`players.json` "pesbd": {PESBD player id: our name}), results and fixtures. Data block `PB` in index.html (same shape as EB; res has the PESBD match number as 7th value). A new WCG player there: the report asks for him, add his id.
- EFOB results: every match has a page https://www.efob.net/fixture/<number>. There is no list, so our match numbers are in `players.json` "efob_matches" {number: date} (season until 4 Apr 2027: all 85, found with one slow search). New cup or season: the report says "no match number yet"; look up the range (same cup = steps of 29 to 31 for the next match day), check `WCG` on the page, add the numbers.
- App score: same formula as before, PESBD counts in matches, wins, draws and MOTM; the "Communities" part is full at 6 communities.
- Wins Club posters still count six communities until the series is finished; the home page "Club wins" counts seven.
- Player by player check after an update: tools/playercheck/check.py

## Look of posters and app since 2 Jan 2027 (Romel said yes)
- NEW POSTERS: "Fire + Blue" (tools/firelook/pf.jpg, already built into tools/group/group.py for Wins Club and community posters). Players of the Week from 4 Jan, Stars, Big Wins, One Club and other new posters use the same background. Old posters stay as they are.
- APP Home and News cards: "Club Red" (trophies/red.webp).
- Player photos exactly as they are: no glow, no rim light, no brightness; only a soft dark shadow. He asked for this again on 2 Jan.
- Studio style (black/red glitch, brush writing): shown on 2 Jan 2027, Romel does NOT like it. Do not use or show it again. Posters stay Fire + Blue.
- 5 cut-outs with a colour cast were corrected (tools/firelook/fixcuts.py, files cut/*-n.webp). If another face looks red, pink, yellow or grey: same script, colour only.

## Cut-outs, 2 Jan 2027
Players complained about cut ears/hair. `tools/recut/recut.py` = hand-drawn outlines from originals with background (lead/*.jpg): tanin, ramim, sabid, rakin, nazmul, antu. `tools/recut/edge.py` = trims the edge fringe where there is no original. `tools/recut/install.py new.webp oldkey newkey` = puts it in cut/, CUT and HDS (never do a plain find/replace of a key: AL and EF tables use the same names). Every new photo: look at it on a blue background before installing.
Wins Club posters (Romel, 2 Jan 16:26): details compact at the bottom, players bigger. Built into `group.py wins` for 3+ players.
STANDING RULE (Romel, 2 Jan 16:29): "always make sure players are visible more". Every new poster (wins, community, Players of the Week, stars, rank): text small and low, players as big as possible, every face fully visible.

## Members only (Romel, 2 Jan 2027 17:53) - LIVE
Full player stats need a log-in with an APPROVED profile; a card can be taken only by its own player (website + app). One place decides: `wcgGate()` / `wcgOwn(name)` / `wcgLock()` in index.html, used by `open()` (player page), `showPeek()` (profile page), `pvx()` and search in the app, `.moshare`. Open for everyone: names, photos, role, MOTM count, rankings, posters, news, matches. Any NEW place that shows a player's full stats or a card download must ask wcgGate()/wcgOwn() first. Test: tools/appstyle/gate_test.py
Also locked with html.gst + .lkm: #aSl (achievements slideshow), #pcSl (player cards), #wtdG player of the day.

## Stars section (Romel, 2 Jan 2027, LIVE)
"Stars of the Season (PPD)" = the newest period in STARP, drawn by itself (one award per player; ", all-time" in the award text shows "All-time"). Below it "Community leaders" = automatic number 1 per community (starsDraw). Two different posters are fine: Stars (PPD, on the 1st) and Community Leaders (community sites, mid-month, Fire + Blue, players big). Community Leaders poster: date not confirmed by Romel yet.

STARS RULE CHANGED (Romel, 2 Jan 2027 19:50): Stars of the Season ONLY from the PPD, nothing from community sites (no MOTM King, no Clean Sheet King, no all-time). Community Leaders ONLY from the community sites. Monthly awards from January: Top scorer, Best win rate, Hardest to beat, Goal Machine, Most wins, Most improved. Nov-Dec: proposed to him to replace MOTM King (Wahidur) and Clean Sheet King (Raju) by Most wins = Antu (61; Protham has 69 but already Top scorer) and Best defence = Md Zihadul Islam Sohel (89 conceded in 66 = 1.35); WAIT for his OK, then poster, cards, STARP, News, NHOW, home slide, h2 section.

2 Jan 20:00 Romel: the 6 awards (Top scorer, Best win rate, Hardest to beat, Goal Machine, Most wins, Best defence) = rules for COMMUNITY LEADERS (community sites only). PPD Stars of the Season: he is STILL THINKING, change nothing there until he says.

COMMUNITY LEADERS: APPROVED by Romel (2 Jan 2027 20:16). Monthly poster, community sites only, that month's matches only (snapshot end minus snapshot start; tools/stars/snapshots/2027-01.json = start of January). 6 awards, one per player: Most wins, Top scorer, Best win rate, Goal Machine, Hardest to beat, Best defence. Say in the explanation (EN + BN) which sites give goals / losses / goals conceded. First poster early February 2027 (after the PPD poster), Fire + Blue, players big, text small.
PPD AWARDS: NOT decided, Romel tells the rules on 3 Jan 2027. Last idea: "WCG Players of the Month" = 4 best by PPD points per match + 2 most improved, min 10 matches. Change nothing on the site for the PPD until he says.
January start for Community Leaders = tools/stars/snapshots/2027-01-communities.json (made with tools/stars/comm_snapshot.py). On 31 Jan / 1 Feb run it again on HEAD for 2027-02-communities.json. COBEG and ECOB give no draws/losses; goals: COBEG, eFCOB, EFOB, PESBD; conceded: EFOB, PESBD.

COMMUNITY LEADERS LIST on the site (Romel, 2 Jan 20:31: 'Raju is everywhere', only most wins): top 5 by wins per community, each player once; tie = fewer matches first. The monthly 6-award poster stays as approved (one award per player).

COMMUNITY LEADERS MONTHLY POSTER: FINAL RULE (Romel OK, 2 Jan 2027 20:37). REPLACES the 6-award plan above.
- The WCG player with the MOST WINS that month on each of the 7 communities (eFCOB, COBEG, GKEC, ECOB, EFOB, PESBD, eKickHub). Month = end snapshot minus start snapshot (tools/stars/comm_snapshot.py; January start = snapshots/2027-01-communities.json; make the end one from the last update commit of the month). Real gains only; a player new in the end snapshot counts only if his matches are really from this month.
- One player, one community: number 1 in two = he stays where he has more wins, the next player takes the other. Same wins = fewer matches first. No WCG win there = community left out. Never invent.
- Poster: Fire + Blue, 7 players big, every face visible, name + community + wins, one small line: "Most wins in <month> on each community. One player, one community."
- Details EN + BN (NHOW): what it is, which matches count (say the real start: PESBD counts from 1-2 January), sources (no PPD), same wins, number 1 in two, who came close (second player with wins), when the next one is.
- News + home slide; the next month replaces the slide picture. First one early February 2027.

## POSTER PLAN AND STAR SCORE (Romel, 2 Jan 2027 20:47-20:53, "Do what will be the best"). Newest rule, REPLACES every older line above about Stars, "PPD only", "6 awards" and "not decided".
- PPD: Romel sends it on the LAST DAY of every month (not "about the 30th").
- Weekly (2): Players of the Week (Mon), Big Wins (Fri).
- Monthly (3): Club Rank (last day, when the PPD arrives; PPD points, Top 8), Stars of the Month (1st), Community Leaders (4th, final rule above).
- Only when something changes: Wins Club, Record Holders. Best XI every 3 months (28 March next).
- STOPPED: One Club (job switched off), single community posters after eFCOB 6 Jan and GKEC 7 Jan.
- STAR SCORE (100) = month's PPD points / best x 50 + community wins / best x 30 + MOTM / best x 20. Min 10 matches. 4 best overall + 2 most improved (places climbed in the PPD, not one of the 4). NEVER add PPD matches to community matches (the PPD holds the same matches). January start: snapshots/2027-01-communities.json (wins), 2027-01.json field mo (MOTM). Names to Romel first. He may still change details on 3 Jan.
- Names on the site: "WCG Stars · Nov–Dec 2026" now (old rules, so no claim about how they were picked), from 1 Feb "Stars of the Month · January 2027" with the line "Best overall: PPD + all communities + Man of the Match". "Player rankings" is now "WCG Club Rank (PPD)" (WCG in front because "Club rankings" = our club against other clubs).
- Each monthly poster its own look: Club Rank = ranking table, Stars = big gold star, Community Leaders = community names.
TITLE CHANGED (Romel, 2 Jan 2027 21:02, beats the lines above and the text in the 1 Feb job): "Stars of the Month (Nov–Dec 2026)" now, and always with the month in brackets: "Stars of the Month (January 2027)".
FADE-IN: website parts now start to show before they come on screen (rootMargin 60%, no delay): he saw a title with nothing under it. Keep it like this.
WEBSITE INSIDE THE APP (Romel, 2 Jan 2027 21:26, WCG today and Stars were empty there): never stop a website section with `if(window.wcgInApp)return`, because the app's "Website" button shows the same page. Use wcgWhenWeb(f). Check every new section with /?apptest > Website too (html class aweb).
