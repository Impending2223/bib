"""childfollows.py: a subentry that `follows:` its own parent loses that link and the note's sentence of the order"""
import re,glob
for f in glob.glob('/home/user/bib/lists/cal/1*.yaml'):
    t=open(f).read(); ps=re.split(r'(?m)^(?=  - id: )',t); ch=0
    for k,p in enumerate(ps):
        m=re.search(r'(?m)^    part_of: (\S+)$',p)
        if not m or not re.search(r'(?m)^      - %s$'%re.escape(m[1]),p): continue
        q=re.sub(r'(?m)^    follows:\n((?:      - \S+\n)+)',lambda g:(lambda r:'    follows:\n'+r if r else '')(g[1].replace('      - '+m[1]+'\n','')),p)
        q=re.sub(r' The order: after \[\[%s\]\],.*?\)\.(?= |\')'%re.escape(m[1]),'',q)
        if q!=p: ps[k]=q; ch=1; print(re.match(r'  - id: (\S+)',p)[1]); print(re.search(r'(?m)^    n: .*',q)[0][:500])
    if ch: open(f,'w').write(''.join(ps))
