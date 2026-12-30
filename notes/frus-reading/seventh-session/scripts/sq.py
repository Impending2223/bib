import re,yaml,sys,glob
ids=set()
for p in sys.argv[1:]:
    d=yaml.safe_load(open(p)); 
    for o in (d.get('ops') or d.get('patch') or d if isinstance(d,dict) else d):
        pass
    ids|=set(re.findall(r'\bid: (cal\.[\w.\-]+)',open(p).read()))
E={}
def walk(x):
    if isinstance(x,dict):
        if 'id' in x and 'c' in x: E[x['id']]=x
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
for f in glob.glob('lists/cal/196*.yaml'): walk(yaml.load(open(f),Loader=yaml.CSafeLoader))
q=re.compile(r"(?<![\w'\"])'(?=\S)(.+?)(?<=[^\s])'(?!\w)")
n=0;m=0
for i in sorted(ids):
    x=E.get(i)
    if not x: continue
    for k in('c','n'):
        for z in q.finditer(x.get(k) or ''):
            # inside double quotes?
            pre=x[k][:z.start()]; ins=pre.count('"')%2
            n+=1; m+=ins
            print('IN ' if ins else 'out',i,k,z.group(0)[:110])
print(len(ids),n,'inside double',m)
