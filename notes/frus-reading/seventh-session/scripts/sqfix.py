import json,re,glob,yaml
d=json.load(open('/tmp/claude-0/s/530152238032/scratchpad/main/sq.json'))
W={}
for p in d:
    if p=='other': continue
    for i,k,z in d[p]:
        if k=='c' and not re.match(r"'s ",z): W.setdefault(i,[]).append(z)
T={f:open(f).read() for f in glob.glob('lists/cal/196[5-9]*.yaml')}; O=dict(T); n=0
for i,zs in W.items():
    for f in T:
        m=re.search(r'- id: '+re.escape(i)+r'\n',T[f])
        if not m: continue
        e=re.search(r'\n\s*- id: ',T[f][m.end():]); e=m.end()+(e.start() if e else len(T[f])-m.end())
        b=T[f][m.start():e]
        for z in zs:
            w=z[1:-1]; a="''"+w.replace("'","''")+"''"
            if a in b: b=b.replace(a,'"'+w.replace("'","''")+'"',1); n+=1
            elif z in b: b=b.replace(z,'"'+w+'"',1); n+=1
            else: print('MISS',i,z)
        T[f]=T[f][:m.start()]+b+T[f][e:]; break
    else: print('NONE',i)
for f in T:
    if T[f]!=O[f]:
        A=json.dumps(yaml.load(O[f],Loader=yaml.CSafeLoader),default=str,ensure_ascii=False).replace('\\"',"'"); B=json.dumps(yaml.load(T[f],Loader=yaml.CSafeLoader),default=str,ensure_ascii=False).replace('\\"',"'")
        assert A==B,f
        open(f,'w').write(T[f]); print(f)
print('done',n)
