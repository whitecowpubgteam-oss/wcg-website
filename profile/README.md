# New profile form (27 Dec 2026) - ready, NOT live yet
Order matters: 1) publish rules-new.txt in Firebase (needs the owner's yes), 2) from the repo root run `python3 tools/profile/apply.py` on a clean main, 3) `python3 tools/profile/test.py` (local server on 8765), health.py, commit, push.
Never put the form live before the rules: a profile with a role could not be saved by its player under the old rules.
LIVE since 27 Dec 2026 04:08 (rules) - WCG is Mobile-only: no Console/Platform anywhere on the site.
Rules checked in the playground 27 Dec: own save allowed, role change denied, status change denied. Test Player has role Trial, IGN 'WCG Test'.
