#!/bin/sh
# mk.sh SHORT DAY [EXTRA-FILE]
R=/tmp/claude-0/s/530152238032/scratchpad/readers
sed -e "s/frus-SHORT/frus-$1/g;s/LIST/frus-$1/g;s/SHORT/$1/g;s/DAY/$2/g;s#R/texts#$R/texts#g;/^EXTRA$/d" $R/assign/merge-template.md > $R/assign/merge-$1.md
[ -n "$3" ] && cat "$3" >> $R/assign/merge-$1.md; echo $R/assign/merge-$1.md
