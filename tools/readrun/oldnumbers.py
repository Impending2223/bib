"""oldnumbers.py OURS REF...: a branch's calendar ids that name another event here, since an earlier join gave its event a new
number (renumber.py's commits, "Ids given to two events ..."). Writes READRUN/ren-<REF>.json {its id: ours}, for joinas.py.
Without it a later commit of the branch lands its changes on the wrong event."""
import re,subprocess,sys,difflib,json
import os
D = os.environ.get('READRUN', '.cache')            # the session's scratchpad folder (README.md)
g=lambda *a:subprocess.run(['git',*a],capture_output=True,text=True).stdout
def load(r):
    out={}
    for f in g('ls-tree','-r','--name-only',r,'lists/cal').split():
        for b in re.split(r'(?m)^(?= *- id: cal\.)',g('show',f'{r}:{f}'))[1:]:
            i=re.match(r' *- id: (\S+)',b)[1]; m=re.search(r'(?m)^    c: ((?:.*\n)(?:      .*\n)*)',b); out[i]=(re.sub(r"\s+|\{[\d, ]+\}|''",' ',m[1]) if m else '',b)
    return out
main=sys.argv[1]; H=load(main)
sim=lambda a,b:difflib.SequenceMatcher(None,a[:400],b[:400],autojunk=False).ratio()
cs=[c for c in g('log','--format=%H','--grep=Ids given to two events',main).split()]
for ref in sys.argv[2:]:
    R=load(ref); pairs={}
    for c in cs:
        for a,b in re.findall(r'(?m)^(cal\.\S+) -> (cal\.\S+)$',g('log','-1','--format=%B',c)): pairs.setdefault(a,[]).append(b)
    ren={}
    for a,bs in pairs.items():
        if a not in R or a not in H: continue
        own=sim(R[a][0],H[a][0]); best=max(((sim(R[a][0],H[b][0]),b) for b in bs if b in H),default=(0,None))
        if best[0]>own+.15 and best[0]>.6: ren[a]=best[1]
    print(ref[:9],len(pairs),'pairs;',len(ren),'still under the old number'); json.dump(ren,open(f'{D}/ren-{ref[:9]}.json','w'),indent=0)
