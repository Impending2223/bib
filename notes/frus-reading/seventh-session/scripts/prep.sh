# prep.sh AGENT SHORT [extra note lines on stdin]: verify, import, commit, make the merger's assignment
cd /home/user/bib; S=/tmp/claude-0/s/530152238032/scratchpad; R=$S/readers
ROWS=$(cd $R/frus-$2-sonnet && git diff HEAD -- sources/people.yaml | grep '^+[a-z]' | cut -d: -f1 | tr -d + | tr '\n' ' ')
V=$(python3 $S/reread2.py $1 $2); echo "$V"; echo "$V" | grep -q "not printed again: 0 " || { echo "NOT ACCEPTED: send the reader back; nothing imported"; exit 1; }
sh $S/done.sh $1 $2 2>&1 | grep -vE '^[0-9]+$' | tail -8
{ echo "- The ids the import renamed: $S/rm-$2.txt."; echo "- People rows to compare with FRUS keys (sources/frus-names/persons.json) and people.yaml before the merge: $ROWS."; cat; } > $R/extra-$2.md
cp $R/texts-keep/$2.txt $R/texts/ 2>/dev/null; sh $R/mk1.sh $2 2026-12-23 $R/extra-$2.md | tail -1; cat $R/prep1.md >> $R/assign/merge-$2.md
python3 -c "t=open('inbox/2026-12-23-frus-$2-sonnet.yaml').read(); print('curled', sum(t.count(chr(c)) for c in (0x2019,0x2bc,0x201c,0x201d)))"; echo "- $2 READ+imported; merger to prepare." >> $S/todo.md
python3 /tmp/claude-0/s/530152238032/scratchpad/main/sqpatch.py /home/user/bib/inbox/2026-12-23-frus-$2-sonnet.yaml
