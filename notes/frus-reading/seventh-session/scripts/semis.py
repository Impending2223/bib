# semis.py PATCH...: lines (outside quotations) with 2+ semicolons, or a sentence over 50 words
import sys,yaml,re
for p in sys.argv[1:]:
    a=[]
    def walk(x):
        if isinstance(x,dict):
            if 'c' in x and 'date' in x and 'id' in x: a.append(x)
            for v in x.values(): walk(v)
        elif isinstance(x,list):
            for v in x: walk(v)
    walk(yaml.safe_load(open(p)))
    s=[];l=[]
    for e in a:
        t=re.sub(r'\([^)]*\)|"[^"]*"','Q',str(e['c']))
        if t.count(';')>=2: s.append(e['id'])
        if any(len(x.split())>50 for x in re.split(r'(?<=[.?!])\s',t)): l.append(e['id'])
    print(p.split('/')[-1],len(a),'adds; 2+ semicolons',len(s),'; a sentence over 50 words',len(l)); 
    if '-v' in sys.argv: print(sorted(set(s+l)))
