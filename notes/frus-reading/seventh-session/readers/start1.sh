#!/bin/sh
# start1.sh SHORT others
cd /home/user/bib; R=/tmp/claude-0/s/530152238032/scratchpad/readers
python3 tools/daybook/frus_start.py $1 --dir $R --day ${3:-2026-12-23} --others $2 --commit HEAD 2>&1 | tail -1; cp $R/texts/$1.txt $R/texts-keep/; echo "- $1 started" >> $R/../todo.md
echo "- The check from the page covers EVERY document: print each one again whole (footnotes too, uncut), not only those in doubt. The session compares your transcript with the text, document by document, before it takes the list in; a list with documents not printed again comes back." >> $R/assign/frus-$(case $1 in 196*) echo $1;; *) echo 1966-$1;; esac)-sonnet.md
echo "- What the act says (arguments, figures, answers, quotations) goes in \`c\`, split by C7 where a line grows long, never in \`n\`: no audit follows. The note keeps the source, drafting, who else was present, checks, leads. Before you hand in: python3 /tmp/claude-0/s/530152238032/scratchpad/longnotes.py YOUR-PATCH names the notes over 45 words; mend them." >> $R/assign/frus-$(case $1 in 196*) echo $1;; *) echo 1966-$1;; esac)-sonnet.md
echo "- No trial merge, and never tools/withlock.sh: it holds up the main tree's merge. patch-check is enough." >> $R/assign/frus-$(case $1 in 196*) echo $1;; *) echo 1966-$1;; esac)-sonnet.md
