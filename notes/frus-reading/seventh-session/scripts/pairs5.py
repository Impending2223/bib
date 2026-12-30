import yaml,glob,sys
own=None
E={}
for f in glob.glob('lists/cal/1966*.yaml')+glob.glob('lists/cal/1967*.yaml')+glob.glob('lists/cal/196[0-58-9]*.yaml'):
    d=yaml.load(open(f),Loader=yaml.CSafeLoader)
    st=[d]
    while st:
        x=st.pop()
        if isinstance(x,dict):
            if 'id' in x and 'c' in x: E[x['id']]=x
            st+=x.values()
        elif isinstance(x,list): st+=x
import re
seen=set(); n=0
def pr(i):
    if i in seen: print('   (above)',i); return
    seen.add(i); x=E.get(i)
    if not x: print('   ??',i); return
    docs=re.findall(r'historicaldocuments/(frus[^/)]+/d\d+)',x.get('n','') or '')
    print('  ',i,'part_of',x.get('part_of'),docs,'|',re.sub(r'https?://\S+','',x['c']))
for i,x in sorted(E.items()):
    for c in x.get('conflict') or []:
        if '1967-03-5' not in str(c.get('from')): continue
        n+=1; print('##',n,i,c.get('kind') or c.get('field'),c.get('from'),c.get('of')); pr(i)
        for o in c.get('of') or []: pr(o)
