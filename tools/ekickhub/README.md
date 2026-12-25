# WCG on eKickHub (Romel, 25 Dec 2026)

Where it shows: Club rankings > eKickHub tab, every player's profile and card, the app (Awards > Rankings), and a podium poster
in News + home slider (own slide, replaced each time; Romel asked for it in the slider).

## Every month, on the 1st
1. Open https://www.ekickhub.com/leaderboard in the cloud browser (public, no login; WebFetch and Firecrawl cannot press its buttons).
   Tab Clubs, All time: read the WCG row (rank, MP, W, D, L, MOTM, PTS, members) and count the clubs.
   Tab Players, All time: press "Show more" 3 times (top 160), then snapshot with find "Wcg Efootball Club" (it shows 10 players at
   most per call; use a player's name as find for the others). The page shows "N left": of = shown + left.
2. Rewrite the EK block in index.html (between EK-START and EK-END): upd, of, seen, club, pl. Keep WCG spelling of names.
   Never add players who left the club. Players without a club on eKickHub are not ours unless Romel says so.
3. `python3 tools/ekickhub/make.py ekickhub/<YYYY-MM-DD>.jpg --publish` (repo served on :8765). LOOK at the poster.
4. Facebook teaser: `python3 tools/teaser/make.py ekickhub <out.png>` + text without names, see tools/teaser/README.md.
5. `python3 tools/health.py`, commit, push, mirror index.html + the new image to the artifact, check the live site.
The live update does not touch the EK block.
