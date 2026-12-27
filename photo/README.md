# Photo page: wcgefootball.com/photo
- Edit page.html, then `python3 build.py` (also runs in tools/health.py; makes the "Photo needed" list by itself). Test: test.py.
- Photos wait in Firestore `photos/p<number>-<1..3>` {name, ids, photo}; admin only. See them: wcgefootball.com/photo/?admin in the cloud browser with the club Gmail; one picture at full size: &id=<doc id>.
- Every morning: show new ones to Romel; only after his ok: cut out, profile photo, WCG card, posters; community names -> links (tools/cobeg etc.); then ask/delete the waiting photo.
