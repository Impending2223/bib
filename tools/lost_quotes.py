"""lost_quotes.py PATCH: what a merge dropped.

PATCH is a reader's patch as the reader wrote it (copy it before the merger
changes it). Run after the merge, from the repository's root. Prints each `add`
whose quoted words are nowhere in the calendar now (id, number missing, number
of quotations, the first one missing), and, marked NOQ, each `add` without a
quotation, for comparing by hand. A quotation listed may be told in other
words, or be the scan's or the reader's fault: look at the page.
"""
import yaml,re,sys,glob
n=lambda s:re.sub(r'[^a-z0-9]','',re.sub(r'\{\d+\}','',s).lower())
C=n(' '.join(open(f).read() for f in glob.glob('lists/cal/19*.yaml')))
d=yaml.safe_load(open(sys.argv[1])); q0=0;miss=[];tot=0
for o in d['ops']:
    a=o.get('add')
    if not a: continue
    e=a.get('entry',a); c=e.get('c','')
    qs=[p for q in re.findall(r'"([^"]{10,})"',c) for p in re.split(r'\.\.\.|\. \. \.|\[[^\]]*\]|…',q) if len(n(p))>9]
    if not qs: q0+=1; print('NOQ',e['id'],'|',c[:230]); continue
    tot+=1
    m=[p for p in qs if n(p)[:40] not in C]
    if m: miss.append((e['id'],len(m),len(qs),m[0][:130]))
print('no quote',q0,'with quotes',tot,'some missing',len(miss))
for x in miss: print(*x,sep=' | ')
