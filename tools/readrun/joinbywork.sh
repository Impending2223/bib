#!/bin/bash
# joinbywork.sh RUN: before `readers merge RUN`: if both trees (or a tree and the main one) hold a by-work file, put
# all the rows into the main tree's file and take it out of the trees.
S=${READRUN:?the scratchpad folder}; cd /home/user/bib
for t in $S/readers/$1-sonnet $S/readers/$1-haiku; do for f in $(git -C $t status --short -- sources/witnesses/by-work | awk '{print $2}'); do
 python3 - "$t/$f" "$f" <<'P'
import sys,os,yaml
a,b=sys.argv[1:]; A=yaml.safe_load(open(a)) or []; B=(yaml.safe_load(open(b)) or []) if os.path.exists(b) else []
have={(str(x['at']),x['of']) for x in B}; new=[x for x in A if (str(x['at']),x['of']) not in have]
head='' if B else ''.join(l for l in open(a) if l.startswith('#'))
with open(b,'a') as f: f.write(head+''.join(f"- at: {x['at']}\n"+''.join(f"  {k}: {v}\n" for k,v in x.items() if k!='at') for x in new))
yaml.safe_load(open(b)); print(os.path.basename(b),'+',len(new))
P
 git -C $t checkout -q -- $f 2>/dev/null || rm $t/$f; done; done
