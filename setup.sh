#!/bin/bash
# run from the root of a fresh clone of wcg-website: puts the work files into tools/ and switches on auto-saving
set -e
git config --get-all remote.origin.fetch | grep -q work || git config --add remote.origin.fetch '+refs/heads/work:refs/remotes/origin/work'; git fetch -q origin work:refs/remotes/origin/work; [ -e tools/.git ] || git worktree add -q -B work tools origin/work
grep -qx 'tools/' .git/info/exclude || echo 'tools/' >> .git/info/exclude
cat > .git/hooks/post-commit <<'H'
#!/bin/bash
[ "$(git symbolic-ref --short HEAD 2>/dev/null)" = main ] || exit 0
unset GIT_DIR GIT_INDEX_FILE GIT_WORK_TREE GIT_PREFIX; [ -f tools/save.sh ] && bash tools/save.sh || true
H
cat > .git/hooks/pre-commit <<'H'
#!/bin/bash
# home page changed -> story pages, Bangla page, match data and sitemap are made again (tools/pages.py)
[ "$(git symbolic-ref --short HEAD 2>/dev/null)" = main ] || exit 0
git diff --cached --name-only | grep -qx index.html || exit 0
( unset GIT_DIR GIT_INDEX_FILE GIT_WORK_TREE GIT_PREFIX; [ -f tools/pages.py ] && timeout 150 python3 tools/pages.py ) || echo "!! tools/pages.py failed: run it by hand"
git add index.html news bn sitemap.xml feed light sm thumb photo 2>/dev/null; exit 0
H
chmod +x .git/hooks/post-commit .git/hooks/pre-commit; echo "tools ready"
