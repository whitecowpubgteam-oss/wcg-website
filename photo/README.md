# PAUSED 27 Dec 2026: Romel said "Leave it for now maybe will do later". Page is NOT online, rule NOT published.
To start again (only when he asks): add "photo" to the git add line of the pre-commit hook + tools/setup.sh -> his clear yes for the rule -> publish rules-with-photos-NOT-published.txt (compare with the live rules first) -> `python3 tools/photo/build.py` -> add it to tools/health.py again (run build.py after pages.py, page photo/index.html in the list) -> commit photo/ -> one test photo -> group message with the names.

# Photo page: wcgefootball.com/photo
- Edit page.html, then `python3 build.py` (also runs in tools/health.py; makes the "Photo needed" list by itself). Test: test.py.
- Photos wait in Firestore `photos/p<number>-<1..3>` {name, ids, photo}; admin only. See them: wcgefootball.com/photo/?admin in the cloud browser with the club Gmail; one picture at full size: &id=<doc id>.
- Every morning: show new ones to Romel; only after his ok: cut out, profile photo, WCG card, posters; community names -> links (tools/cobeg etc.); then ask/delete the waiting photo.
