# New signing posters (Romel, 1 Jan 2027)
Design 1 "Stadium Night" (he chose it from 6). Text on the posters: WCG eFootball Club, never WhiteCow Gaming. Players keep their own clothes. Names in English.
- draw.py: one poster per player + the team poster (run inside this folder). prep.py / prep2.py / fx3.py: cut-outs, stadium, crest.
- add.py: News, home slider (SIGN-SLIDE, first) and, through pages.py, the story page news/new-signings-<date>.html with every player's own poster.
- Pictures: signings/<date>.jpg (team), signings/<player>.jpg and -640.webp. New signings later: new date, replace the SIGN-SLIDE, keep the old News item.
- Photo 3 (Inzamul Hassan) has "Parvez Mosharraf" as the phone watermark. Name used as Romel's list says; not confirmed separately.
- 1 Jan 2027, evening: Romel asked for better quality and cut-outs for Asif and Fahim. sr.py = Real-ESRGAN x4 (official GitHub weights, no torch needed), prep3.py = new cut-outs for 4 and 5. Inzamul's hair smoothed in prep2.py. Small phone photos: always run sr.py first, then cut out.
