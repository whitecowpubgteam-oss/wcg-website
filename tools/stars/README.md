# Monthly "Stars of the month" poster

- `snapshot.py YYYY-MM` saves every player's stats (from index.html) to `snapshots/YYYY-MM.json`.
- `make_poster.py spec.json` renders the Stadium-night poster (4 players) to `spec.out` (+ `-full.jpg`).
- `cut/<key>.webp` = cut-out, stadium-graded player photos. key = name lowercased, letters/digits only
  (fahim, shojibhossain, abdullahalrafi, mdraju). New photos are cut out by hand (cutgen.py + proc.py), not by the scheduled task.
- No cut-out: pass `"photo"` (site photo path from the snapshot) and the player shows in a gold frame.
