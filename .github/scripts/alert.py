"""Opens one GitHub Issue when a number looks wrong, a site failed 3 runs in a row, or the run itself broke. Otherwise silent."""
import json, os, subprocess
R, S, U = '.run/report.json', '.run/skips.json', f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
load = lambda f, d: json.load(open(f, encoding='utf-8')) if os.path.exists(f) else d
rep = load(R, {'skipped': [], 'odd': [], 'summary': ''}); old = load(S, {}); now = {n: old.get(n, 0) + 1 for n, _ in rep['skipped']}
broken = os.environ.get('JOB') == 'failure'; why = []
if broken: why.append('The data update did not finish. The website was not changed.')
why += [f'{n}: {t} (old numbers kept)' for n, t in rep['odd']] + [f'{n} could not be read 3 runs in a row: {t}' for n, t in rep['skipped'] if now[n] == 3]
os.makedirs('.run', exist_ok=True); json.dump(now, open(S, 'w'))
if os.path.exists(R): os.remove(R)
if not why: print('Nothing to report.'); raise SystemExit
text = '\n'.join(f'- {w}' for w in why).replace('@', '@\u200b')
if os.environ.get('DRY'): print('Test run, no issue opened. It would say:\n' + text); raise SystemExit
gh = lambda *a: subprocess.run(['gh', 'api', *a], capture_output=True, text=True, check=True).stdout
title = 'WCG data update needs a look'; repo = os.environ['GITHUB_REPOSITORY']
same = [i for i in json.loads(gh(f'repos/{repo}/issues?state=open&per_page=100')) if i['title'] == title]
body = f'{text}\n\nRun: {U}'
if not same: gh('-X', 'POST', f'repos/{repo}/issues', '-f', f'title={title}', '-f', f'body={body}')
elif text not in (same[0]['body'] or ''): gh('-X', 'PATCH', f"repos/{repo}/issues/{same[0]['number']}", '-f', f"body={body}\n\n{same[0]['body']}"[:60000])
