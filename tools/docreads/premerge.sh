# premerge.sh NAME [BYWORK.yaml ...]: save the reader's by-work edges, drop double witness rows, readers merge (waits for the lock), add the edges
cd /home/user/bib; S=${READS:?the working folder}; H=/home/user/bib/tools/docreads; n=$1; shift; T=$S/readers/$n-sonnet
for b in "$@"; do cp $T/sources/witnesses/by-work/$b $S/bywork/$n-sonnet--$b; (cd $T; git checkout -q -- sources/witnesses/by-work/$b); done
for w in $T/inbox/witnesses/2026-12-*-$n-sonnet.yaml; do [ -f $w ] && python3 $H/dedupwit.py $w; done
(cd $T; git status --short; git diff sources/people.yaml | grep "^+[a-z]"); python3 $H/people.py $n | grep -v "^ONLY"
tools/withlock.sh ./bib readers merge $n --dir $S/readers 2>&1 | tail -5
for b in "$@"; do python3 $H/edges.py $b $S/bywork/$n-sonnet--$b; python3 $H/deadedges.py $b; done; echo premerged
