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
