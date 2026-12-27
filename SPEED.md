# Speed rules (Step 2, 26 Dec 2026). Please keep.
- Main picture under 2.5 s on a slow phone, jump score (CLS) under 0.1. Check: `python3 tools/perf.py` (starts its own server).
- `tools/light.py` (runs in health.py) writes the slider pictures by itself: first slide = small copy + preload, others in data-src, `--r` = shape.
  A tool may still write a plain `<img src="poster.jpg" alt="...">` slide: light.py turns it into the fast form.
- Small copies: sm/ (stat cards, leader photos, scorecards), thumb/ (News), light/ (slider). A tap opens the big one: `data-full`, `data-poster`, `data-mc`.
- New styles for the website go in <head> (before </head>), not between the sections. App styles stay in tools/app/app.html.
- Fonts are our own small files in fonts/ (Latin letters). No text under 11 px; tap areas 24 px or more.
- Commit light/ sm/ thumb/ fonts/ together with index.html.

# App speed (27 Dec 2026). Please keep.
- `feed/` = list copies (720 px, cards 480 px) made by tools/light.py; `window.FD` holds each picture's shape and mark. In the app use `FI(path,alt,now)` for big pictures, `TH(path)` for small ones, `wcgFeed(path)` elsewhere. Tap and Download use the original. Commit `feed/` with index.html (the pre-commit hook adds it).
- Service worker (firebase-messaging-sw.js): saved app page first, new one in the background; pictures and fonts kept, checked again after 1 day. GitHub Pages headers are fixed at 10 minutes, so this is our own caching.
- `wcgSoft()` = quiet change to a newer version, same tab and same place. Tests: `tools/app/speed_test.py`, measure: `tools/app/speed_measure.py --sw` (test server must cut `importScripts` out of the worker).
