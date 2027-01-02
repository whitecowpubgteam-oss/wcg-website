# WCG on eKickHub (Romel, 25 Dec 2026)

Where it shows: Club rankings > eKickHub tab, every player's profile and card, the app (Awards > Rankings), and a podium poster
in News + home slider (own slide, replaced each time; Romel asked for it in the slider).

## Before every eKickHub poster (every second Sunday)
1. Open https://www.ekickhub.com/leaderboard in the cloud browser (public, no login; WebFetch and Firecrawl cannot press its buttons).
   Tab Clubs, All time: read the WCG row (rank, MP, W, D, L, MOTM, PTS, members) and count the clubs.
   Click the WCG row: the pop-up also gives GF and GA. (The club page, members and fixtures need a login: not available.)
   Tab Players, All time: use the search box, one name at a time, for every player already in the EK block and the rest of the
   squad (batch: type + wait 3 s; don't press "Show more", its output is huge). The list only holds players with a finished match.
   Names there: Fa Him ("fa him", not "fahim"), Md wahidurzzaman, Md. Nipu Sheikh (Md. Mustahudur Rahaman), Mahbubur Rahmn.
   Count only rows that say "Wcg Efootball Club". The total number of players = 40 + the "N left" on the full list.
2. Rewrite the EK block in index.html (between EK-START and EK-END): upd, of, club, pl. Keep WCG spelling of names.
   Never add players who left the club. Players without a club on eKickHub are not ours unless Romel says so.
3. The poster and teaser are made by `tools/community/make.py eKickHub --publish` (see tools/community/README.md).

## Club matches (2 Jan 2027)
EK.res = finished club matches, EK.fx = matches being played (5th value = match page id). Shown in Fixtures and results (website) and Matches (app).
The automatic update reads them without a login: ek_matches() in update_data.py opens the live list on the eKickHub home page and the match pages
(public). Only the full tournament list (/competition/<id>) needs a login; Romel's own account (riSr) is signed in in the cloud browser when needed.
Never use another player's account. Check after each tournament round that res = the club row (played, W, D, L).
