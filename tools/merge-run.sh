#!/bin/bash
# Merge audited patches one at a time, in the order of a list file (rules/running.md, S13, S14).
# Each line: NAME|NOTE [NOTE ...]   (NAME the patch's bare name in inbox/ or inbox/held/; the run's notes)
# For each: leaveouts.py on the notes (logged), patch-check (a patch with errors is skipped and logged),
# then, under the tree lock, merge --auto, settle the patch's own duplicate flags as distinct, commit.
# Usage: tools/merge-run.sh LIST [LOG]
cd "$(dirname "$0")/.."
LIST=$1; LOG=${2:-/dev/stdout}
export T='Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SkuBbnwkyA2qeGBVGj2LDx'
while IFS='|' read -r n notes; do
  [ -z "$n" ] && continue
  p=inbox/$n.yaml; [ -f "$p" ] || p=inbox/held/$n.yaml
  [ -f "$p" ] || { echo "== $n: no patch" >>"$LOG"; continue; }
  echo "== $n $(date -u +%H:%M)" >>"$LOG"
  for f in $notes; do [ -f "$f" ] && python3 tools/daybook/leaveouts.py "$f" 2>&1 | sed "s|^|  leaveouts $f: |" >>"$LOG"; done
  if ! ./bib patch-check "$p" >/tmp/pc.$$ 2>&1 || grep -qE ': [1-9][0-9]* errors' /tmp/pc.$$; then
    echo "  SKIPPED (patch-check): $(grep -E 'errors' /tmp/pc.$$ | tail -1)" >>"$LOG"; continue
  fi
  tools/withlock.sh bash -c "./bib merge --auto '$p' >/tmp/mg.$$ 2>&1; python3 tools/keepdups.py '$n'; git add -A -- lists sources works inbox/merged inbox/new-entries.tsv '$p'; git add -A -- inbox/deferred.yaml 2>/dev/null; git commit -qm 'Merge $n' -m \"\$T\"" >>"$LOG" 2>&1
  grep -E 'error|Error' /tmp/mg.$$ | head -3 | sed 's/^/  /' >>"$LOG"
  ./bib conflicts 2>/dev/null | tail -1 | sed 's/^/  /' >>"$LOG"
done < "$LIST"
rm -f /tmp/pc.$$ /tmp/mg.$$
