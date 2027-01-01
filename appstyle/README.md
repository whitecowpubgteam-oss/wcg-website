App style A "Stadium": LIVE since 31 Dec 2026 (Romel said yes). Look = `<style id="stad">` at the end of the app block in index.html (dark + light look, small phones <=350px).
Old look: commit 6361bf6 on main. To go back: take the app block of index.html from that commit, keep today's data and the CUT/PH photo lists.
Home top: the 3 newest Players of the Week that have a cut-out (`wcgCut` = CUT list), filled up with fixed names. New cut-out: cut/<name>.webp 760 px high with see-through background + a line in CUT; round photo p/<name>.webp 224 px + PH list.
proto.py = the one-time patch that made it (do not run again). look.py/st.py/cd.py = pictures of every section, match day/live/no match, cards.
Photos of 21 players came from their own public community profiles (COBEG, eFCOB, EFOB) on 31 Dec. No good photo yet: Leon, Al Easin, Jibon Minhaz, Inzamul, M. M. Hasan, Abir, Minhaj, Twfik, Shahadat, Rifat Chowdhury, Zihadul (other club's jersey), Ifte, Alamin, Ragib, Asif (close-ups, round photo only).

Milestones (Awards) = design B "Wins clubs", wins() in the app block, live 31 Dec 2026. All from CBALL, nothing to edit by hand. Opens on the logged-in player own club. miles_test.py = pictures of every club.

More = the player own page (more() in the app block, live 31 Dec 2026): photo on stage, score, COBEG wins to the next club, My collection (drawn small in CSS, a tap opens the real card; new cards appear by themselves from myCards()), all buttons, language and look switches. Admin only: Feedback inbox. morepage.py = the one-time patch, more_test.py = pictures.

Rankings (Awards), live 31 Dec 2026: Players = podium() + "The chase" (chase(): gap to the player above, points / places / wins by community), Our club = clubRace() from wcgAppClubs() (bar = share of clubs behind WCG; no club total = no bar; a tap opens that community in Players). All live data. rankpage.py = one-time patch, rank_test.py = pictures.
Style names already used elsewhere (do not reuse in the app): st, ch, mc, mcs.

## Home top (31 Dec 2026)
Name WCG eFOOTBALL CLUB; outlined words PLAYERS OF THE WEEK + date behind the 3 players (.wkt opens the potw poster, each player opens his page). hometop.py is a one-time patch, later small changes were made straight in index.html: do not run it again. Test: home_test.py. New photo cut = NEW file name in cut/ (nhrony2...) and change CUT, so phones do not keep the old picture.

Home players are sized by head (HDS + headFit in index.html). After adding or renaming a cut-out: python3 tools/appstyle/heads.py, check /tmp/heads.png, copy the first 3 numbers of the new player into HDS.

## News page (31 Dec 2026)
Front page A + own look per tab. newspage.py = one-time patch (later small fixes straight in index.html, do not run again). Everything comes from wcgNews: folder of the poster picks colour and group (NTH), names in the poster alt text pick the cut-outs (cutsIn), numbers come from the first text ('with N points', 'ranked #N', 'most wins (N)'). Keep that wording in new news items. A new poster folder = add it to NTH. Test: news_test.py -> /tmp/N.png


## WCG today (website home, Romel 2 Jan 2027)
Script `/* WCG today` in index.html: match, last result, next milestone (3 closest take turns), player of the day. Automatic, all communities incl. PESBD. Player order = order of CUT, so put new players at the END of CUT. HDS now lives in the WCG card script next to CUT (website and app share it). It replaced "Latest milestones" and the two fixed rows beside the slider.
