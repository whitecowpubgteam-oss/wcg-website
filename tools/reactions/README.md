# Reactions on News (Romel, 26 Dec 2026)
Small like pill on each News card; all 6 reactions, "who reacted" and Share inside the opened poster. Website only (not the app, not the Match Centre: he wanted it clean).
Code: between REACT-START and REACT-END at the end of index.html. New News items get it by themselves; the key is the picture path without ?v=, so a poster that gets a NEW file name starts again from 0.
Data: Firestore `reactions/{uid}` {n: player name, m: {picture path: l|h|a|w|f|c}, at}. Only approved players can write their own. The total shows from 3 reactions. Never add or invent reactions.
Turn off: delete the REACT block.
