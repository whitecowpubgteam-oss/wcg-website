# Win milestone posters (design K, chosen by Romel on 25 Dec 2026)

One poster per player for the highest COBEG win milestone he has reached: 50, 100, 150, 200, 250, 300 ...
- `python3 tools/milestone/make.py --publish` makes the missing ones (from CBALL) and puts them on the profiles (window.MILEP), website and app.
  tools/cobeg/update.py runs it by itself after every COBEG refresh (Mondays). Old milestone posters stay on the profile too.
- players.json = players with a good picture: key, cut-out, face (centre x, top, chin at 300 px width). One layout for everybody, like Raju (never a second layout). Options:
  flip (mirrored selfie), levels/col (faded photo), show (name on the poster), fs, s, dx, top.
- Players without a good photo have NO poster: wait for a clear photo in the WCG jersey, cut it out, add a line here, run the tool.
- Faces must look natural: the tool softens strong highlights and colour casts only. Never change a face or put a jersey on somebody.
- Always look at a new poster before publishing. Medal: 50 bronze, 100 silver, 150+ gold.
- Home slider: <!--MILE-SLIDE--> shows the group picture (tools/milestone/wall.py). When a new player joins, make a new group picture with a NEW file name and
  change it in News and in this slide, with the number of players.
- Email: the admin page has "Win milestone posters" with an Email button. Only Romel presses it; each player gets it once per milestone.
