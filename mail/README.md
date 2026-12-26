# Card emails (since 26 Dec 2026: no EmailJS on the site)
Romel writes "send card emails" in the WCG chat -> send them from the club Gmail (Composio, account wcg-gmail). Never send without his ask.
1. Who: the Admin panel on wcgefootball.com (cloud browser, club Gmail) shows per list (Stars, Milestones, Players of the Week, Club Rank)
   "Ready to email", "Email sent" or "No saved email yet". Emails are in Firestore `contacts/{uid}` (admin only). Never write an email address in this repo.
2. One email per player (never several players in To/Cc): congratulations, which card, direct link https://wcgefootball.com/<card file>, link to #members.
3. After sending add the card file (without ?v=) to `window.MAILED` in index.html, push. The admin panel then shows "Email sent".
4. Approval of a new profile no longer sends an email: he uses "Tell player".
5. Check the address before sending: a saved address can hold a typing mistake (for example ".con"). Never guess another address: ask Romel for the right one.
