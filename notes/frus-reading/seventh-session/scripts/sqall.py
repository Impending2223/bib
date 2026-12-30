import re,yaml,glob,os
E={}
def walk(x):
    if isinstance(x,dict):
        if 'id' in x and 'c' in x: E[x['id']]=x
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
for f in glob.glob('lists/cal/196[5-9]*.yaml'): walk(yaml.load(open(f),Loader=yaml.CSafeLoader))
q=re.compile(r"(?<![\w'\"])'(?=\S)(.+?)(?<=[^\s])'(?!\w)")
bad={}
for i,x in E.items():
    for k in('c','n'):
        for z in q.finditer(x.get(k) or ''):
            if not x[k][:z.start()].count('"')%2: bad.setdefault(i,[]).append((k,z.group(0)))
P={}
for p in sorted(glob.glob('inbox/merged/2026-12-2*frus-*196[67]-*.yaml')):
    for i in re.findall(r'\bid: (cal\.[\w.\-]+)',open(p).read()): P.setdefault(i,os.path.basename(p))
by={}
for i,l in bad.items(): by.setdefault(P.get(i,'other'),[]).extend((i,)+z for z in l)
for p in sorted(by): print(len(by[p]),p,by[p][:2])
import json; json.dump(by,open('/tmp/claude-0/s/530152238032/scratchpad/main/sq.json','w'),ensure_ascii=False)
