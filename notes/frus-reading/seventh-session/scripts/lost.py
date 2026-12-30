import yaml,glob,subprocess,sys,re
L=yaml.CSafeLoader
def load(t):
    r={}
    st=[yaml.load(t,Loader=L)]
    while st:
        x=st.pop()
        if isinstance(x,dict):
            if 'id' in x and 'c' in x: r[x['id']]=x
            st+=x.values()
        elif isinstance(x,list): st+=x
    return r
cur={};al={}
for f in glob.glob('lists/cal/19*.yaml'):
    if not re.search(r'/196[5-8]',f) : continue
    cur.update(load(open(f).read()))
for i,x in cur.items():
    for a in x.get('aliases') or x.get('alias') or []: al[a]=i
print(len(cur))
for f in ['lists/cal/196611.yaml','lists/cal/196612.yaml','lists/cal/196701.yaml']:
    old=load(subprocess.run(['git','show','HEAD:'+f],capture_output=True,text=True).stdout)
    for i,x in old.items():
        if i not in cur: print('GONE',i,'alias of',al.get(i)); continue
        y=cur[i]
        for k in set(x)|set(y):
            if x.get(k)!=y.get(k) and k!='src': print(i,k,'|',str(x.get(k))[:0] , len(str(x.get(k) or '')),'->',len(str(y.get(k) or '')))
for p in ['1966-12-5','1966-12-6','1967-01-1']:
    for q in glob.glob(f'inbox/merged/*frus-{p}-*.yaml'):
        d=yaml.load(open(q),Loader=L); ops=d.get('ops') if isinstance(d,dict) else d
        n={}
        for o in ops or []:
            k=next(iter(o)); n[k]=n.get(k,0)+1
            v=o[k]; i=v.get('id') if isinstance(v,dict) else v
            e=cur.get(i) or cur.get(al.get(i))
            if e is None and str(i).startswith('cal.196') and re.match(r'cal\.196[5-8]',i): print('MISSING',q[-30:],k,i)
            if k=='add-words' and e is not None:
                w=(o.get('words') or o.get('text') or (v.get('words') if isinstance(v,dict) else '') or '')
                if w and w[:40] not in e['c']: print('words?',i,w[:60])
        print(q[13:],n)
