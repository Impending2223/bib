import sys,re,collections; sys.path.insert(0,'tools')
from bib import store
S=store.Series(); D=collections.defaultdict(list)
for s,e in S.lists['cal'].entries():
    d=str(e.get('date') or '')
    if len(d)==10 and '1960'<=d[:4]<='1963': D[d].append(e)
def src(n):
    n=n.split('Made public')[0]; h=n.split('Check')[0].split('To check')[0]
    return ('F' if 'historicaldocuments/frus' in h else '')+('A' if re.search(r'w\.(aapd|akten-zur|ddf-|gaulle-lettres)',h) else '')
J=re.compile(r'\b(talk|meet|call|lunch|dine|receiv|told|tell|convers|session|discuss|see[s]? )',re.I)
out=[]
def nm(e): return {t for t in e.get('tags') or [] if t.startswith('name:')}
for d,E in D.items():
    F=[e for e in E if src(e.get('n') or '')=='F' and not e.get('part_of')]; A=[e for e in E if src(e.get('n') or '')=='A' and not e.get('part_of')]
    for a in A:
        for f in F:
            na,nf=nm(a),nm(f); k=na&nf
            if len(k)>=2 and len(k)/min(len(na),len(nf))>=.5: 
                pl=a.get('place')==f.get('place'); out.append((d,len(k),pl,a,f,k))
C=collections.Counter(o[0][:4] for o in out); print(len(out),C,sum(o[2] for o in out))
import random; random.seed(1)
for o in random.sample([x for x in out if x[2]],12): print('\n##',o[0],sorted(o[5])[:4],'\n A',o[3]['id'],o[3]['c'][:200],'\n F',o[4]['id'],o[4]['c'][:200])
