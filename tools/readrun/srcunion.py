"""claim maps left open by settle_fields: the rows of both sides (the finer numbering where one side cut a part)"""
import sys
sys.path.insert(0,'tools')
from bib import store,claims,merge
S=store.Series(); secs={}
cut=lambda r:r.rsplit(': ',1)
for l in S.lists.values():
  for s,e in list(l.entries()):
    c=e.get('conflict') or []
    x=next((x for x in c if x.get('field')=='src'),None)
    if not x or {'c','cuts'}&{y.get('field') for y in c}: continue
    B=(x.get('base') or {}).get('rows') or []; o=dict(map(cut,(x['ours'] or {}).get('rows') or [])); t=dict(map(cut,(x['theirs'] or {}).get('rows') or [])); out=[]
    for key in list(o)+[y for y in t if y not in o]:
        a,b=o.get(key),t.get(key)
        if a is None:
            if f'{key}: {b}' in B: continue
            v=b
        elif b is None:
            if f'{key}: {a}' in B: continue
            v=a
        elif a==b or f'{key}: {b}' in B: v=a
        elif f'{key}: {a}' in B: v=b
        else:
            z=list(dict.fromkeys(a.split(', ')+b.split(', ')))
            if any(y.isdigit() for y in z): z=[y for y in z if y not in('all','?')]
            v=', '.join(z)
        out.append(f'{key}: {v}')
    nums={n for _,n in e.get('cuts') or []}
    bad=[r for r in out for y in cut(r)[1].split(', ') if y.isdigit() and y not in nums]
    print(e['id'],'BADNUM' if bad else 'ok',bad)
    if bad: continue
    n=dict(e); n['src']={'c':claims.chash(e['c']),'rows':out}; n['conflict']=[y for y in c if y is not x]
    if not n['conflict']: del n['conflict']
    merge._replace(s,e,store.normalize_entry(n)); secs[s.lst.key+s.file]=s
for s in secs.values(): S.save_section(s)
