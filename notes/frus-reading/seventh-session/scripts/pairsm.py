import re,sys,yaml,glob
E={}
def walk(x):
    if isinstance(x,dict):
        if 'id' in x and 'c' in x:
            E[x['id']]=x
            for a in x.get('aliases') or []: E.setdefault(a,x)
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
for f in glob.glob('lists/cal/196*.yaml'): walk(yaml.load(open(f),Loader=yaml.CSafeLoader))
seen=set()
def pr(i,ind):
    if i in seen: print(ind,i,'(above)'); return
    seen.add(i); x=E.get(i)
    if not x: print(ind,i,'??'); return
    d=re.findall(r'(v\d+(?:p\d)?/d\d+)',x.get('n') or '')
    print(ind,i,d,'of',x.get('part_of'),'|',x['c'][:int(sys.argv[2])])
for l in open(sys.argv[1]):
    if l.startswith('  conflict '):
        ids=re.findall(r'cal\.[\w.\-]*[\w]',l)
        print('##'); pr(ids[0],'')
        for o in ids[1:]: pr(o,'   =')
