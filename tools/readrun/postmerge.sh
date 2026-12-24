#!/bin/bash
# postmerge.sh REGEX : checks after a merger
cd /home/user/bib; S=${READRUN:?the scratchpad folder}
echo "-- long"; python3 tools/readrun/longchg.py; echo "-- conflicts"; ./bib conflicts | tail -1; grep -lE '^ +cuts:' lists/cal/*.yaml
grep -nE "^ +made:" sources/witnesses/*.yaml | grep -vE "contemporaneous|later$" | head
grep -nE "^    time: '?[0-9]{1,2}:" lists/cal/*.yaml; grep -nhE "^ +open:" sources/witnesses/*.yaml | grep -vE "closed archive|none known|not found|not held|not recorded"
echo "-- part_of other date"; python3 - <<'P'
import glob,yaml
L=getattr(yaml,'CSafeLoader',yaml.SafeLoader); D={}
for f in glob.glob('lists/cal/*.yaml'):
    for e in (yaml.load(open(f),Loader=L) or {}).get('entries',[]): D[e.get('id')]=e
for i,e in D.items():
    p=e.get('part_of')
    if p and p in D and str(D[p].get('date'))!=str(e.get('date')): print(i,p)
    for w in (e.get('follows') or []):
        if p and w in D and D[w].get('part_of')!=p: print('follows not sibling',i,w)
    if p and p in D and D[p].get('part_of'): print('two levels',i,p)
P
[ -n "$2" ] && python3 tools/readrun/holdedges.py --restore $2 | tail -1
echo "-- claims"; python3 tools/readrun/fixjoin.py | cut -c1-220
echo "-- vis"; timeout 500 python3 -I tools/vis/seed.py 2>&1 | tail -1
echo "-- rules"; ./bib rules | tail -1
echo "-- sample"; python3 tools/readrun/after.py "$1" 5 | cut -c1-700
git status --short | grep -v lists/cal
