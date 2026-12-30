"""near.py PATCHBASE [N]: each entry a merged patch added, beside its nearest entry from OUTSIDE the patch within a day; the N nearest pairs."""
import sys,yaml,glob,re,math,datetime as D
from collections import Counter
b=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 10
L=lambda f:yaml.load(open(f),Loader=yaml.CSafeLoader)
ids={(o['add'].get('id') or o['add']['entry']['id']) for o in L(f'inbox/merged/{b}.yaml')['ops'] if 'add' in o}
E={}
def walk(x):
    if isinstance(x,dict):
        if 'id' in x and 'c' in x and 'date' in x: E[x['id']]=x
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
ms={i[4:11] for i in ids}
for m in ms:
    for f in glob.glob('lists/cal/%s*.yaml'%m.replace('-','')): walk(L(f))
W=lambda e:Counter(w for w in re.findall(r"[a-zà-ỹ0-9]{3,}",re.sub(r'\(https?[^)]*\)','',str(e['c'])).lower()))
T={i:W(e) for i,e in E.items()}; df=Counter(w for t in T.values() for w in t); n=len(T)
V={i:{w:c*math.log(n/df[w]) for w,c in t.items()} for i,t in T.items()}
nm={i:math.sqrt(sum(x*x for x in v.values())) or 1 for i,v in V.items()}
def d(e):
    s=str(e['date']); 
    return D.date.fromisoformat(s) if len(s)==10 else None
out=[]
for i in ids:
    if i not in E or not d(E[i]): continue
    best=(0,None)
    for j,e in E.items():
        if j in ids or j==i or not d(e) or abs((d(e)-d(E[i])).days)>1: continue
        s=sum(x*V[j].get(w,0) for w,x in V[i].items())/nm[i]/nm[j]
        if s>best[0]: best=(s,j)
    if best[1]: out.append((best[0],i,best[1]))
for s,i,j in sorted(out,reverse=True)[:N]:
    print(f'\n## {s:.2f}\nNEW {i}: {str(E[i]["c"])[:700]}\nOLD {j}: {str(E[j]["c"])[:700]}')
