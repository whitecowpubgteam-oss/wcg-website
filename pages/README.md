# Google pages (Step 3, 26 Dec 2026)
`tools/pages.py` makes every page for Google by itself. It runs before each commit that changes index.html (pre-commit hook, set by setup.sh) and in tools/health.py.
- News list item (`const N`) -> its own page `news/<slug>.html` with the poster, a table of the numbers, a short Bangla part and a share picture. A new design of the same poster (…b.jpg, …c.jpg) updates the same page. Pages stay online when the item leaves the News list (texts are in stories.json; do not delete it).
- `news/results-<month>.html` from the results on the home page, "Next matches" only shows matches that are still to come. A new month gets a new page.
- `bn/index.html` (Bangla), `news/index.html` (all stories), next 16 matches as Event data in index.html, `sitemap.xml`.
- `python3 tools/pages.py --check` must end with "all OK". `--force` writes all stories again from today's numbers (normally not needed: a story keeps the numbers of its own date).
Rules: ONE <h1> on the home page (the club name in the top bar); slides use <h2>. The home page keeps the hreflang links en / bn / x-default. Never list players who left. New kind of poster: add a branch in story(), otherwise it gets a simple page.
Mirror to the claude.ai artifact: also send the new files of news/, news/img/ and bn/.
IndexNow (Bing, also used by Yahoo and DuckDuckGo): public key file 1e87867c59811bcfa1e3da4888485192.txt in the site root, keep it. After new pages go live, POST the new addresses to https://api.indexnow.org/indexnow (Composio workbench): {"host":"wcgefootball.com","key":"1e87867c59811bcfa1e3da4888485192","keyLocation":"https://wcgefootball.com/1e87867c59811bcfa1e3da4888485192.txt","urlList":[...]}. 200 or 202 = accepted.
