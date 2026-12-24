"""draftorph.py NAME: entries of a reader's draft of one document and day with no parent among them, 2 or more"""
import sys,yaml,re,collections,glob
import os; S=os.environ['READS']; n=sys.argv[1]
f=(glob.glob(f'{S}/readers/{n}-sonnet/inbox/2026-*-{n}-sonnet.yaml')+glob.glob(f'/home/user/bib/inbox/2026-*-{n}-sonnet.yaml'))[0]
A=[o['add'].get('entry',o['add']) for o in yaml.load(open(f),Loader=yaml.CSafeLoader)['ops'] if 'add' in o]
par={e.get('part_of') for e in A}; G=collections.defaultdict(list)
for e in A:
    m=re.search(r'(?:ddf|aapd)-[\d-]+\]\](?:, [IV]+)?,? no\. (\d+)',str(e['n'])); G[(int(m[1]) if m else 0,str(e['date']))].append(e)
print(len(A),'parts',sum(1 for e in A if e.get('part_of')))
for k,l in sorted(G.items()):
    x=[e for e in l if not e.get('part_of') and e['id'] not in par]
    if len(x)>1: print(*k,len(x)); [print('   ',e['id'],str(e['c'])[:170]) for e in x]
