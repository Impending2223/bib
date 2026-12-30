# semitree.py PATCH...: the ids a patch added whose line in the TREE now has 2+ semicolons or a sentence over 50 words
import sys,yaml,re,glob
L=getattr(yaml,"CSafeLoader",yaml.SafeLoader)
ids={}
def walk(x,p):
    if isinstance(x,dict):
        if 'c' in x and 'date' in x and 'id' in x: ids[x['id']]=p
        for v in x.values(): walk(v,p)
    elif isinstance(x,list):
        for v in x: walk(v,p)
for p in sys.argv[1:]: walk(yaml.load(open(p),L),p)
yrs={i[4:11].replace('-','') for i in ids}
for f in sorted(glob.glob('lists/cal/19*.yaml')):
    if not any(f.split('/')[-1].startswith(y[:6]) for y in yrs): continue
    d=yaml.load(open(f),L); st=[d]
    while st:
        x=st.pop()
        if isinstance(x,dict):
            if x.get('id') in ids and 'c' in x:
                t=re.sub(r'\([^)]*\)|"[^"]*"','Q',str(x['c']))
                n=t.count(';'); m=max(len(s.split()) for s in re.split(r'(?<=[.?!}])\s',t))
                if n>=2 or m>50: print(x['id'],n,m,f.split('/')[-1])
            st+=list(x.values())
        elif isinstance(x,list): st+=x
