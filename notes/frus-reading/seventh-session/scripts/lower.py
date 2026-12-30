"""lower.py PATCH...: sentences beginning with a small letter, doubled words, in the lines of merged entries of the named patches."""
import sys,yaml,re,glob
L=lambda f:yaml.load(open(f),Loader=yaml.CSafeLoader); ids=set()
for p in sys.argv[1:]:
    ids|={(o['add'].get('id') or o['add']['entry']['id']) for o in L(p)['ops'] if 'add' in o}
E={}
def w(x):
    if isinstance(x,dict):
        if 'id' in x and 'c' in x: E[x['id']]=x
        for v in x.values(): w(v)
    elif isinstance(x,list): [w(v) for v in x]
for m in {i[4:8] for i in ids}:
    for f in glob.glob('lists/cal/%s*.yaml'%m): w(L(f))
A=r'(?:p\.m|a\.m|U\.S|U\.N|no|No|vs|Gen|Col|Mr|Dr|St|Sen|Rep|doc|docs|n|para|paras|approx|Jr|cf|e\.g|i\.e|etc|D\.C|U\.K|[A-Z])'
for i in sorted(ids&set(E)):
    c=E[i]['c']
    for m in re.finditer(r'(\S+)\. ([a-zé]\w*)',c):
        if not re.search(A+'$',m[1]): print(i,'|',c[max(0,m.start()-40):m.end()+30])
    for m in re.finditer(r'\b(\w{2,}) \1\b',c): print(i,'||',m[0])
