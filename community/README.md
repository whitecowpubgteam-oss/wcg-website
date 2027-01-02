# READ FIRST (Romel, 2 Jan 2027, 01:18): "Efob we already posted than why again"
- NEVER post the same community again after one week. EFOB is NOT posted on 2 January, even if the job prompt says so.
- Already posted: eKickHub 25 Dec, EFOB 26 Dec, ECOB 27 Dec, COBEG 29 Dec, PESBD 2 Jan. Not yet: eFCOB (6 Jan), GKEC (7 Jan).
- PUBLISH = `python3 tools/group/publish_comm.py PESBD community/pesbd-<day>.jpg` right after group.py (News, COMM slide, NHOW EN+BN, snapshot). For eFCOB/COBEG add how to read their player list there first. Then light.py, pages.py, checks.
- PLAN told to him on 2 Jan 01:20 (stop if he says no in the chat): PESBD Sat 2 Jan 09:10, eFCOB Wed 6 Jan, GKEC Thu 7 Jan; then each community ONCE A MONTH (eKickHub 25 Jan, EFOB 26 Jan, ECOB 27 Jan, COBEG 29 Jan, ...). On all other days the 09:10 job posts nothing, only schedules the next one.
- DESIGN CHOSEN by Romel 2 Jan: GROUP PHOTO = `python3 tools/group/group.py community PESBD community/pesbd-2027-01-02.jpg`, then put it in News and the COMM slide like make.py --publish does, add window.NHOW (EN, BN), save the snapshot in snap/. (Not used: "Table" (table_design.py = EFOB sample, table_pesbd.py = PESBD with live data, output in /tmp).)

# WCG on <community>: one poster a day (Romel, 25 Dec 2026)

> **ON AGAIN since 31 Dec 2026 (Romel).** Tue, Wed, Thu, Sat, Sun 09:10 UK. Runs in the main chat. Numbers come from live main (GitHub Actions); do not mirror to the old claude.ai copy.

> **Style since 2 Jan 2027: Neon Esports Dark for every community** (make.py does it by itself; `--old` = the old red/white/dark looks, do not use). Also write window.NHOW (English and Bangla). No Facebook text.

| Dhaka day | Poster |
|---|---|
| Mon | Players of the Week (own job) |
| Tue | COBEG |
| Wed | eFCOB |
| Thu | GKEC |
| Fri | Big Wins (own job) |
| Sat | EFOB |
| Sun | ECOB and eKickHub in turns: 27 Dec ECOB, 3 Jan eKickHub, 10 Jan ECOB, ... |

PESBD and TTSBD have no player rankings, so no poster.

1. Refresh that community's player numbers in index.html first, for EVERY WCG player. If they were read less than 24 h ago that is enough
   (COBEG: CBALL, scraped on Mondays; eFCOB: EF season stats, see tools/cal/README.md; GKEC, ECOB, EFOB blocks; eKickHub: tools/ekickhub/README.md).
   If the source can't be read, say so and still publish only if the numbers are less than 8 days old; otherwise skip the day.
2. `python3 tools/community/make.py <COMMUNITY> --publish` (repo served on :8765). It puts the poster first in News (newest one of each
   community only) and in ONE home slider slide that is replaced every day.
   Arrows and "Climber of the week" compare with the snapshot at least 5 days old in snap/. No old snapshot = no arrows. Never invent any.
3. LOOK at the poster. "NOT SHOWN, no cut-out photo" = a top player is missing: make a cut-out (tools/potw/cut, add him to FACE in
   tools/bigwins/make.py) or tell Romel whose photo is needed.
4. `python3 tools/teaser/make.py community <out.png>`, look at it, write a Facebook text without names (English + Bangla).
5. `python3 tools/health.py`, commit, push, mirror index.html + the new image to the artifact, check the live site.

Md Raju: cut-out redone from his original photo on 25 Dec 2026 (stars/cut/mdraju.webp). Don't bring the old one back.
