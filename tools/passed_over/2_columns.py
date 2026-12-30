import json,re,collections
import os
S=os.environ['WORK'];d=json.load(open(S+'/first.json'));r=json.load(open(S+'/rows.json'))
FORCE={'notes/book-checks/frus-1961-03-%d.md'%i for i in (1,3,5)}|{'notes/book-checks/audit-frus-1961-03-1.md'}
r=[x for x in r if d.get(x['f'],'0')<'2026-12-22' or x['f'] in FORCE]
def hdrkind(r):
    h=r['h']
    if not h: return None
    idx={}
    for i,n in enumerate(h):
        if re.search(r'why|ground|reason|disposition|ruling',n): idx.setdefault('why',i)
        elif re.search(r'^(p\.?|pp\.?|page|pages|doc|doc\.|docs?|no\.|where|item|image)\b|page',n): idx.setdefault('page',i)
        elif re.search(r'date|day|when',n): idx.setdefault('date',i)
        elif re.search(r'event|unit|matter|what|subject|passed|item|row|substance|content',n): idx.setdefault('matter',i)
    return idx
c=collections.Counter();out=[]
for x in r:
    idx=hdrkind(x); c[tuple(sorted(idx)) if idx else ('nohdr',x['t'],len(x['c']) if x['t']=='tab' else 0)]+=1
    x['idx']=idx
print(len(r), len({x['f'] for x in r}))
for k,v in c.most_common(30): print(v,k)
hs=collections.Counter(tuple(x['h']) for x in r if x['h'])
for k,v in hs.most_common(40): print(v,k)

for x in r:
    cl=x['c'];idx=x['idx'] or {}
    g=None
    def get(k): 
        i=idx.get(k); return cl[i] if i is not None and i<len(cl) else ''
    if 'why' in idx: g=get('why'); m=get('matter'); pg=get('page'); dt=get('date')
    elif x['t']=='tab': g=cl[-1]; m=get('matter') or (cl[-2] if len(cl)>1 else ''); pg=get('page') or cl[0]; dt=get('date')
    else: g=None; m=cl[0]; pg=''; dt=''
    x.update(g=g,m=m,pg=pg,dt=dt)
json.dump(r,open(S+'/r2.json','w'),ensure_ascii=False)
