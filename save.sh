#!/bin/bash
# saves and pushes the work files (branch work)
cd "$(dirname "$0")" && git add -A && { git diff --cached --quiet || git -c user.name="WCG Website Bot" -c user.email="bot@wcg.local" commit -q -m "Work files"; }
git fetch -q origin work:refs/remotes/origin/work && git rebase -q origin/work && git push -q origin HEAD:work && echo "tools saved"
