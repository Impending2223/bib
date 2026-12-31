"""scope.py: counts the calendar's entries of several sentences and several sources by how far their sources are tied to
sentences: A some tied and others `?` (the page misleads); B none tied; C no map; by year. Run from the repository."""
import os
WORK=os.environ.get('WORK','work/tmp')
import sys,re,collections,json
sys.path.insert(0,'.')
from tools.bib import store,claims
C=collections.Counter();Y=collections.defaultdict(collections.Counter);why=collections.Counter();rowsn=0;one=0;src1=0
g=json.load(open(WORK+'/grown.json')) if os.path.exists(WORK+'/grown.json') else {};ours={i for v in g.values() for i,_ in v};O=collections.Counter()
for _,e in store.Series().lists['cal'].entries():
    C['entries']+=1
    c=e.get('c')
    if not isinstance(c,str): continue
    us=claims.units(c)
    if len(us)<2: continue
    C['several sentences']+=1
    s=e.get('src');m=s or claims.mechanical(e)
    if not m: C['no source rows']+=1;continue
    rows=[r for r in m['rows'] if not r.startswith('via ')]
    if len({r.rsplit(': ',1)[0] for r in rows})<2: continue
    C['several sentences and sources']+=1
    q=[r for r in rows if r.endswith(': ?')];t=[r for r in rows if not r.endswith((': ?',': all')) and r.rsplit(': ',1)[1] not in('date','time','place')]
    y=str(e.get('date'))[:4]
    k=None
    if q and t: k='A mixed: some sources tied, others not'
    elif q: k='B none tied, some or all marked ?'
    elif not s: k='C no map: every source counted for the whole line'
    if k:
        C[k]+=1;Y[y][k[0]]+=1
        if e['id'] in ours: O[k[0]]+=1
        if k[0]=='A':
            rowsn+=len(q)
            src1+=len(q)==1
            cov=set()
            for r in t:
                u=claims.parse_target(r.rsplit(': ',1)[1],e) if re.search(r': a?\d',r[-12:]) and e.get('cuts') else claims.parse_units(r.rsplit(': ',1)[1],len(us))
                if u and u!='?': cov|=u
            bare=set(claims.letters(len(us)))-cov
            if bare: C['A with a sentence that shows no source']+=1
            if len(q)==1 and bare: C['A one untied source and a sentence with none']+=1
for k,v in C.items(): print(v,k)
print('untied rows in A',rowsn,'; ours',dict(O))
for y in sorted(Y): print(y,dict(Y[y]))
