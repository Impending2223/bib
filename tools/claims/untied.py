"""untied.py: the calendar entries of several sentences in which some sources are tied to their sentences and others are not (`?`), counted by year.
The build prints an untied source in the last footnote, as if it were for the last sentence.

    python3 -I tools/claims/untied.py        from the repository root
"""
import glob,re,yaml,collections
from concurrent.futures import ProcessPoolExecutor
def one(f):
    out=[]
    for e in yaml.load(open(f),Loader=yaml.CSafeLoader).get('entries') or ():
        c=e.get('c') or ''; ms=set(re.findall(r'\{(\d+)\}',c)); s=e.get('src')
        if len(ms)<2 or not s: continue
        r=[x for x in s.get('rows',()) if not x.startswith('via ')]
        q=[x for x in r if x.endswith(': ?')]; t=[x for x in r if x not in q and not re.search(r': [a-z]+$',x)]
        if q and t:
            got={y for x in t for y in x.rsplit(': ',1)[1].split(', ')}
            out.append((f[10:16],e['id'],len(q),len(ms-got)))
        elif q: out.append((f[10:16],e['id'],-len(q),0))
    return out
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p: R=[x for o in p.map(one,sorted(glob.glob('lists/cal/*.yaml')),chunksize=4) for x in o]
    A=[x for x in R if x[2]>0]; print('A',len(A),'rows',sum(x[2] for x in A),'with a bare sentence',sum(x[3]>0 for x in A),'B',len(R)-len(A)); print(sorted(collections.Counter(x[0][:4] for x in A).items()))
