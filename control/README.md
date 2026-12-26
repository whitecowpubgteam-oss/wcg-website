# WCG Control (/control/): Romel's private admin dashboard (25 Dec 2026)
- `control/index.html` reads the numbers from the live `index.html` itself (same constants and data blocks), so it needs no separate
  data step. If a constant or block it reads is renamed (RAW, R, SQ, PH, CBALL, k, PAL, AL, findR, CP, R2SQ, RAL, wcgSqName, RS, UP, CB,
  GK, EC, EB, FXM, MC, CBC, #rkEf, #rkPTt), update `site()` there and run `python3 tools/control/test.py` with a local server.
- Members, feedback, contacts, clips come from Firestore; the rules let only the admin read them. Never write names of waiting or
  doubtful members, emails or feedback into this repo.
- Every COBEG scrape also refreshes `/*CBC-START*/ window.CBCLUB` (all-time club rank, played, W, D, L: in the page's meta
  description), and every COBEG result keeps its date in the round text ("Matchday 9 · 26 Dec 2026"), because the weekly chart uses it.
- `/#admin` on the website opens the approval page directly for the admin.
