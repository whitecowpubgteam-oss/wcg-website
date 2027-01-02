> 2 Jan 01:30: Romel said "Not good" to the crowd photo (group.py). NEW = front3.py: 3 big players with plates + cards below. Check his last answer in the chat before publishing.

# READ FIRST (Romel, 2 Jan 2027): Wins Club posters use the GROUP PHOTO design
1. `python3 tools/milestone/wins_club_data.py`  2. `python3 tools/group/front3.py wins 200` (writes /tmp/lg/c200.png; more than 7 players or no cut-out: wins_club.py as before)  3. look at it  4. wins_club_publish.py as before. The wins per community go in window.NHOW (English and Bangla). No Facebook text.

# Win milestone posters (design K, chosen by Romel on 25 Dec 2026)

> **ON AGAIN since 31 Dec 2026 (Romel).** Wins Club: 09:40 UK, 1 Jan 150, 2 Jan 200, 3 Jan 250, 4 Jan 300, 5 Jan 350, 6 Jan 450, 7 Jan Wins Wall; then Thursdays, only when somebody moved up. The alert is sent by the 10:15 job. Runs in the main chat. Numbers come from live main (GitHub Actions); do not mirror to the old claude.ai copy.

One poster per player for the highest COBEG win milestone he has reached: 50, 100, 150, 200, 250, 300 ...
- `python3 tools/milestone/make.py --publish` makes the missing ones (from CBALL) and puts them on the profiles (window.MILEP), website and app.
  tools/cobeg/update.py runs it by itself after every COBEG refresh (Mondays). Old milestone posters stay on the profile too.
- players.json = players with a good picture: key, cut-out, face (centre x, top, chin at 300 px width). One layout for everybody, like Raju (never a second layout). Options:
  flip (mirrored selfie), levels/col (faded photo), show (name on the poster), fs, s, dx, top.
- Players without a good photo have NO poster: wait for a clear photo in the WCG jersey, cut it out, add a line here, run the tool.
- Faces must look natural: the tool softens strong highlights and colour casts only. Never change a face or put a jersey on somebody.
- Always look at a new poster before publishing. Medal: 50 bronze, 100 silver, 150+ gold.
- (27 Dec 2026: Romel had this slide REMOVED from the home slider, the Wins Club slide replaces it. Do not add it back.)
- Home slider: <!--MILE-SLIDE--> shows the group picture (tools/milestone/wall.py). When a new player joins, make a new group picture with a NEW file name and
  change it in News and in this slide, with the number of players.
- Email: the admin page has "Win milestone posters" with an Email button. Only Romel presses it; each player gets it once per milestone.


## Wins Club series (Romel, 27 Dec 2026, every day 7pm Bangladesh time)
One club a day: 27 Dec 50, 100, 150, 200, 250, 300, 350, 3 Jan 450, 4 Jan the Wins Wall (everybody).
1. Numbers come from live main (GitHub Actions). Do not scrape.
2. Repo served on :8765, `mkdir -p /tmp/lg`. `python3 tools/milestone/wins_club_data.py` (writes /tmp/lg/club.json), then `python3 tools/milestone/wins_club.py 200` (style N, Neon Esports Dark, cut-outs from cut/ + HDS, any number of players; without a number it draws all clubs; "overlaps" must be 0; round photo for players without a cut-out).
3. Look at the poster, then `python3 tools/milestone/wins_club_publish.py <club>` (News after the event items + explanation in English and Bangla + ONE home slider slide, replaced every day), then `python3 tools/light.py` and `python3 tools/pages.py`.
4. `tools/health.py` takes over 2 minutes: run it in the background and wait. Commit, push, check the live site.
5. The 10:15 job sends the alert. No emails, no Facebook text, no poster file to Romel. Report in 1-2 short lines.


**2 Jan 2027:** the site totals (wcgTC) now include PESBD; wins_club_data.py and wins_wall_data.py take it out again, so the Wins Club series stays on SIX communities until the Wall on 7 Jan. The data step stops with an error if a total is not the sum of the six numbers.
