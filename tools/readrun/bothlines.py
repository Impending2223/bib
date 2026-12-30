import sys,re
sys.path.insert(0,'tools')
from bib import store
S=store.Series()
sp=lambda s: re.split(r'(?<=[.;?!”’\'"])\s+(?=[A-Z“"$\'0-9*\[])',s or '')
for l in S.lists.values():
    for s,e in l.entries():
        by={x.get('field'):x for x in e.get('conflict') or []}
        if 'c' in by:
            c=by['c'];b,o,t=[sp(c.get(k)) for k in('base','ours','theirs')]
            print('##',e['id'][4:],len(o),len(t))
            for x in b:
                f=''.join(k for k,v in(('o',o),('t',t)) if x not in v)
                print('  B' + (f'-{f}' if f else ''), x if f else x[:90])
            for x in o:
                if x not in b: print('  O' + ('=T' if x in t else ''),x)
            for x in t:
                if x not in b and x not in o: print('  T',x)
        elif 'cuts' in by: print('## CUTS',e['id'][4:],e['c'][:300],by['cuts']['ours'],by['cuts']['theirs'])
