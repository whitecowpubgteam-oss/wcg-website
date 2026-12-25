# WCG on eKickHub (Romel, 25 Dec 2026)

Where it shows: Club rankings > eKickHub tab, every player's profile and card, the app (Awards > Rankings), and a podium poster
in News + home slider (own slide, replaced each time; Romel asked for it in the slider).

## Every month, on the 1st
1. Open https://www.ekickhub.com/leaderboard in the cloud browser (public, no login; WebFetch and Firecrawl cannot press its buttons).
   Tab Clubs, All time: read the WCG row (rank, MP, W, D, L, MOTM, PTS, members) and count the clubs.
   Click the WCG row: the pop-up also gives GF and GA. (The club page, members and fixtures need a login: not available.)
   Tab Players, All time: use the search box, one name at a time, for every player already in the EK block and the rest of the
   squad (batch: type + wait 3 s; don't press "Show more", its output is huge). The list only holds players with a finished match.
   Names there: Fa Him ("fa him", not "fahim"), Md wahidurzzaman, Md. Nipu Sheikh (Md. Mustahudur Rahaman), Mahbubur Rahmn.
   Count only rows that say "Wcg Efootball Club". The total number of players = 40 + the "N left" on the full list.
2. Rewrite the EK block in index.html (between EK-START and EK-END): upd, of, club, pl. Keep WCG spelling of names.
   Never add players who left the club. Players without a club on eKickHub are not ours unless Romel says so.
3. `python3 tools/ekickhub/make.py ekickhub/<YYYY-MM-DD>.jpg --publish` (repo served on :8765). LOOK at the poster.
4. Facebook teaser: `python3 tools/teaser/make.py ekickhub <out.png>` + text without names, see tools/teaser/README.md.
5. `python3 tools/health.py`, commit, push, mirror index.html + the new image to the artifact, check the live site.
The live update does not touch the EK block.
