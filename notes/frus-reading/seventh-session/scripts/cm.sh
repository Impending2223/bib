# cm.sh PATCHBASE SEED N "commit subject": sample, quick checks, commit, push
cd /home/user/bib; S=/tmp/claude-0/s/530152238032/scratchpad
python3 $S/samplep.py $3 $2 inbox/merged/$1.yaml | cut -c1-600
python3 $S/main/badfollows.py & python3 tools/daybook/register_check.py | cut -c1-200 & ./bib rules | tail -1 & wait
git add lists sources notes inbox/merged inbox/new-entries.tsv inbox/witnesses
git ls-files -d inbox | xargs -r git rm -q --cached
for f in inbox/2026-12-2[34]-frus-196[67]-*.yaml; do [ -e "$f" ] && git add "$f"; done
git commit -qm "$4

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SkuBbjWuQSN7sYhxVHybzt"; git push -q origin HEAD:claude/readings-7-from-2026-12-22; git log --oneline -1
