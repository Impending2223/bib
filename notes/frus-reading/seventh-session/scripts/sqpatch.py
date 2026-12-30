import re,yaml,sys
q=re.compile(r"(?<![\w'\"])'(?=\S)(.+?)(?<=[^\s])'(?!\w)")
for p in sys.argv[1:]:
    n=[]
    def w(x):
        if isinstance(x,dict):
            for k,v in x.items():
                if k=='c' and isinstance(v,str):
                    for z in q.finditer(v):
                        if not v[:z.start()].count('"')%2 and not z.group(0).startswith("'s "): n.append(z.group(0)[:50])
                else: w(v)
        elif isinstance(x,list):
            for v in x: w(v)
    w(yaml.load(open(p),Loader=yaml.CSafeLoader)); print(p.split('/')[-1],'single-quoted quotations',len(n),n[:4])
