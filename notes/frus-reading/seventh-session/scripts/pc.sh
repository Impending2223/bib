# pc.sh AGENT LIST "counts": verify a page check and commit its files
cd /home/user/bib; S=/tmp/claude-0/s/530152238032/scratchpad
python3 $S/printed.py $1 $2 | tail -1
F="inbox/2026-12-23-frus-check-$2.yaml notes/book-checks/frus-check-$2.md inbox/new-entries.tsv"
git add $F; git commit -qm "FRUS $2: checked from the page ($3), its patch waiting

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SkuBbjWuQSN7sYhxVHybzt" -- $F; git push -q origin HEAD:claude/readings-7-from-2026-12-22; git log --oneline -1
echo "- PAGE CHECK $2 DONE ($3), patch waiting." >> $S/todo.md
