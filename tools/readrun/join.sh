# join.sh BRANCH...: joins reading sessions' branches (origin's, or local ones) into the tree it is run in, one after
# another: merge, settle by script (settle_merge.py, settle_fields.py, srcunion.py), commit, then what a session wrote and
# the tree has lost (lost.py). It stops where anything is left for the session. The log: $OUT (or /tmp)/join-BRANCH.txt.
cd "$(git rev-parse --show-toplevel)" || exit 1
exec 9>"$(git rev-parse --git-dir)/join.lock"; flock -n 9 || { echo "another join is running"; exit 1; }
one() {
  local t=$1; git rev-parse -q --verify "origin/$1" >/dev/null && t=origin/$1
  local o; o=$(git rev-parse HEAD); echo "=== $1"
  [ -n "$(git diff --name-only --diff-filter=U)" ] && { echo "unmerged left"; return 1; }
  git diff --quiet && git diff --cached --quiet || { echo "changes not committed"; return 1; }
  git merge --no-edit "$t" 2>&1 | grep -E "CONFLICT|Merge made|Already" | tail -12 | cut -c1-250
  if [ -f "$(git rev-parse --git-path MERGE_HEAD)" ]; then
    python3 tools/settle_merge.py 2>&1 | grep -vE "^ +(inbox|notes)" | tail -12 | cut -c1-250
    git diff --name-only --diff-filter=U | grep . && { echo STOPPED: unmerged; return 1; }
    git commit -qa --no-edit || return 1
  fi
  git grep -lE '^(<<<<<<<|>>>>>>>) ' -- lists sources notes rules work inbox && { echo "STOPPED: marks left"; return 1; }
  python3 tools/settle_fields.py | tail -12 | cut -c1-250; python3 tools/readrun/srcunion.py
  git diff --quiet || git commit -qam "Fields both sides added to, joined"
  git merge-base --is-ancestor "$t" HEAD || { echo "not joined $t"; return 1; }
  ./bib conflicts | tail -1 | grep -q "^0 conflicts" || { echo "STOPPED: conflicts (tools/readrun/bothlines.py prints them)"; return 1; }
  python3 tools/readrun/lost.py "$o" "$t" | cut -c1-320
}
for b in "$@"; do one "$b" 2>&1 | tee "${OUT:-/tmp}/join-${b//\//-}.txt"; [ "${PIPESTATUS[0]}" = 0 ] || exit 1; done
