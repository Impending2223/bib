import re,sys,glob,collections,json
HEAD=re.compile(r'(?i)passed[- ]over|left out|not entered|not told|^#+ *skipped')
rows=[]
for f in sorted(glob.glob('notes/**/*.md',recursive=True)):
    if f in ('notes/leads-canvass.md',) or f.endswith('passed-over-for-reader.md'): continue
    if re.match(r'notes/(model-trial|reread-trial|dupes-trial|trial|workflow-trial|merge-comparison|pilots)/',f): continue
    L=open(f,errors='replace').read().split('\n')
    on=False;lvl=0;hdr=None;head=''
    for i,l in enumerate(L):
        m=re.match(r'(#+)\s*(.*)',l)
        if m:
            n=len(m[1])
            if HEAD.search(l): on=True;lvl=n;head=l;hdr=None
            elif on and n<=lvl: on=False
            continue
        if not on or not l.strip(): continue
        s=l.strip()
        if s.startswith('|'):
            c=[x.strip() for x in re.split(r'(?<!\\)\|',s.strip('|'))]
            if all(re.fullmatch(r':?-+:?',x) or x=='' for x in c): continue
            if i+1<len(L) and re.match(r'\s*\|[\s:-]*-',L[i+1]): hdr=[x.lower() for x in c]; continue
            rows.append(dict(f=f,i=i+1,i_line=i+1,c=c,h=hdr,t='tab',head=head))
        else:
            hdr=None
            b=re.sub(r'^([-*]|\d+\.)\s+','',s)
            rows.append(dict(f=f,i=i+1,i_line=i+1,c=[b],h=None,t='li' if b!=s else 'p',head=head))
import os
json.dump(rows,open(os.environ['WORK']+'/rows.json','w'),ensure_ascii=False)
print(len(rows), collections.Counter(r['t'] for r in rows), len({r['f'] for r in rows}))
