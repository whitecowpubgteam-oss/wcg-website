# Speed rules (Step 2, 26 Dec 2026). Please keep.
- Main picture under 2.5 s on a slow phone, jump score (CLS) under 0.1. Check: `python3 tools/perf.py` (starts its own server).
- `tools/light.py` (runs in health.py) writes the slider pictures by itself: first slide = small copy + preload, others in data-src, `--r` = shape.
  A tool may still write a plain `<img src="poster.jpg" alt="...">` slide: light.py turns it into the fast form.
- Small copies: sm/ (stat cards, leader photos, scorecards), thumb/ (News), light/ (slider). A tap opens the big one: `data-full`, `data-poster`, `data-mc`.
- New styles for the website go in <head> (before </head>), not between the sections. App styles stay in tools/app/app.html.
- Fonts are our own small files in fonts/ (Latin letters). No text under 11 px; tap areas 24 px or more.
- Commit light/ sm/ thumb/ fonts/ together with index.html.
