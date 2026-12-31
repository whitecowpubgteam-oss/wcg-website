# News alerts to players' phones (Romel, 25 Dec 2026: "all players get notification about all news")

> **ON AGAIN since 31 Dec 2026 (Romel).** Every day 10:15 UK, one alert at most, after the posters. Runs in the main chat. Numbers come from live main (GitHub Actions); do not mirror to the old claude.ai copy.

Players turn alerts on themselves (card "Get WCG alerts", News > button, app > More > News alerts). Nobody can be signed up without their own tap.
Sending is free with Firebase Cloud Messaging: https://console.firebase.google.com/project/wcg-efootball/messaging (cloud browser, club Google account).

Once a day at 09:45 UK time (15:45 in Bangladesh), never in the Bangladesh night (after 22:00 or before 09:00 there):
1. Compare `const N` in index.html (first column = picture) with `last.json` ("sent"). New items = today's alert. Nothing new = no alert.
2. ONE alert a day, also with several new items. Title up to 45 characters, text up to 110, plain English, only facts from the News item, no emails or private data.
   Example: title "One club. Six stars. 🔥", text "Rafy won 9–1 on COBEG! See our star from every community."
3. Console: New campaign > Notifications > title, text > Next > target app = the WCG web app (all users) > Next > Now > Review > Publish. Check the status says Completed.
4. Add the pictures to `last.json`, with date, title and text, and commit. Never send the same news twice.

Small icon in the phone's top bar (27 Dec 2026): Android keeps only the see-through shape and paints it white. badge-w.png must be white on a TRANSPARENT background, never a filled picture (that shows a white box). The app file (.aab) has its own icon with the same fault: corrected ones are saved in the private app folder for the next app version.
