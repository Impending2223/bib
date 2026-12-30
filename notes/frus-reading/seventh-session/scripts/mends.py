import sys,yaml,subprocess,difflib,random
rev,p=sys.argv[1:3]
def L(t):
    d={}
    y=yaml.load(t,Loader=yaml.CSafeLoader); y=y if isinstance(y,list) else y.get('ops',y)
    for o in y:
        if isinstance(o,dict) and 'add' in o:
            e=o['add'].get('entry',o['add']); d[(e.get('n') or '')[:120]+'|'+(e.get('c') or '')[:25]]=e
    return d
a=L(subprocess.run(['git','show',f'{rev}:{p}'],capture_output=True,text=True).stdout)
q=p if len(sys.argv)<4 else sys.argv[3]
b=L(open(q).read())
A=list(a.values());n=0;out=[]
ids={e['id']:e for e in A}
for e in b.values():
    o=ids.get(e['id'])
    if not o: 
        r=difflib.get_close_matches(e['c'],[x['c'] for x in A],1,.6)
        o=next((x for x in A if r and x['c']==r[0]),None)
    if o and o['c']!=e['c']:
        n+=1; s=difflib.SequenceMatcher(None,o['c'].split(),e['c'].split())
        out.append((e['id'],[(' '.join(o['c'].split()[i:j]),' '.join(e['c'].split()[k:l])) for t,i,j,k,l in s.get_opcodes() if t!='equal']))
print(len(b),'c changed',n)
for i,x in out:
    print(i); [print('    -',u[:230],'\n    +',v[:230]) for u,v in x]
