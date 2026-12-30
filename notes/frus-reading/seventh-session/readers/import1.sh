#!/bin/sh
# import1.sh SHORT : bring one reader's work into the tree, drop its tree in the background
cd /home/user/bib; S=/tmp/claude-0/s/530152238032/scratchpad; O=$S/rm-$1.txt
tools/withlock.sh ./bib readers merge frus-$1 --dir $S/readers > $O 2>&1; grep -v ' -> ' $O | tail -4 | cut -c1-200; grep -c ' -> ' $O
echo "- The ids the import renamed: $O." >> $S/readers/extra-$1.md
nohup ./bib readers drop frus-$1 --dir $S/readers > $S/drop-$1.txt 2>&1 &
# a witness row for each document of the list that has none
L=$(case $1 in 1966*|1967*|1968*|1969*) echo $1;; *) echo 1966-$1;; esac)
python3 -I /home/user/bib/tools/daybook/frus_witness.py $L /tmp/claude-0/s/530152238032/scratchpad/readers/texts-keep/$L.txt $(ls /home/user/bib/inbox/witnesses/*frus-$L-sonnet.yaml)
# witness ids claimed twice among the waiting files
grep -h '^- id: ' /home/user/bib/inbox/witnesses/*.yaml | sort | uniq -d | sed 's/^/REPEATED WITNESS /'
python3 /tmp/claude-0/s/530152238032/scratchpad/longnotes.py /home/user/bib/inbox/2026-12-2*-frus-$L-sonnet.yaml | cut -c1-600
