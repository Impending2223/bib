"""holdedges.py BYWORK.yaml PATCH-STEM...: take out of the by-work file the edges whose witness no registry and none of the named patches' witness files has; keep them in work/held/ (appended). restore: holdedges.py --restore BYWORK.yaml [STEM...] puts back those whose witness now stands."""
import sys,glob,yaml,os
H=os.environ['READRUN'].rstrip('/')+'/work/held/'; os.chdir('/home/user/bib')
a=sys.argv[1:]; back=a[0]=='--restore'; f=a[1] if back else a[0]; stems=a[2:] if back else a[1:]
ids=set()
for p in glob.glob('sources/witnesses/*.yaml')+[f'inbox/witnesses/{s}.yaml' for s in stems]:
    d=yaml.safe_load(open(p)) or []
    d=d if isinstance(d,list) else d.get('witnesses') or d.get('rows') or []
    for r in d:
        if isinstance(r,dict) and r.get('id'): ids.add(r['id'])
def q(v):
    v=str(v)
    try: plain=str(yaml.safe_load('k: '+v)['k'])==v
    except Exception: plain=False
    return v if plain else "'"+v.replace("'","''")+"'"
def dump(rows): return ''.join(f"- at: {x['at']}\n"+''.join(f"  {k}: {q(v)}\n" for k,v in x.items() if k!='at') for x in rows)
ok=lambda x: not str(x['of']).startswith('x.') or x['of'] in ids
h=H+os.path.basename(f); held=yaml.safe_load(open(h)) if os.path.exists(h) else []; held=held or []
f = f if "/" in f else f"sources/witnesses/by-work/{f}.yaml"; rows=yaml.safe_load(open(f)) or []; head=''.join(l for l in open(f) if l.startswith('#'))
if back: rows+= [x for x in held if ok(x)]; keep=rows; held=[x for x in held if not ok(x)]
else: keep=[x for x in rows if ok(x)]; held+=[x for x in rows if not ok(x)]
open(f,'w').write(head+dump(keep)); yaml.safe_load(open(f)); open(h,'w').write(dump(held)); print(len(keep),'in the file;',len(held),'held')
