"""notes3.py [--write]: the notes two branches both changed, joined piece by piece from the version both began with: a piece
one side added stays, one a side took out goes. Prints each with its three versions; read them before --write. A
conflict with no base is left."""
import sys,re,glob,yaml
sys.path.insert(0,'tools')
from bib import notemerge
def split(s,sep='; '):
    out=[];d=0;q=False;c='';i=0
    while i<len(s):
        ch=s[i]
        if ch in '([': d+=1
        elif ch in ')]': d-=1
        elif ch=='"': q=not q
        if d<=0 and not q and s.startswith(sep,i): out.append(c); c=''; i+=len(sep); continue
        c+=ch; i+=1
    return out+[c]
LAB=('To check: ','Names: ')
def pieces(n):
    P=[]
    for k,s in enumerate(notemerge.sentences(n)):
        s=s.strip(); lab=next((l for l in LAB if s.startswith(l)),'')
        body=s[len(lab):]; body=body[:-1] if body.endswith('.') else body
        run= lab or body.startswith('[[w.') or '; [[w.' in body
        its=(body.split(', ') if lab=='Names: ' else split(body)) if run else [body]
        P.append((lab or ('run' if run else 'sent'),its))
    return P
def merge(b,o,t):
    B,O,T=map(pieces,(b,o,t))
    fl=lambda P:[(l if l in LAB else '',x) for l,its in P for x in its]
    b_,o_,t_=map(lambda P:list(fl(P)),(B,O,T)); sb,so,st=set(b_),set(o_),set(t_)
    out=[]; seen=set()
    for l,its in O:
        k=[x for x in its if ((q:=(l if l in LAB else '',x)) in st or q not in sb) and q not in seen and not seen.add(q)]
        out.append([l,k])
    have=lambda q:any((l if l in LAB else '',x)==q for l,k in out for x in k)
    prev=None
    for l,its in T:
        for x in its:
            q=(l if l in LAB else '',x)
            if q in sb and q not in so: continue       # ours took it out
            if not have(q):
                if l in LAB:
                    g=next((g for g in out if g[0]==l),None)
                    if g: g[1].append(x)
                    elif l=='To check: ':
                        n=next((z for z,g in enumerate(out) if g[0]=='Names: '),len(out)); out.insert(n,[l,[x]])
                    else: out.append([l,[x]])
                else:
                    pos=None
                    if prev:
                        for z,g in enumerate(out):
                            if prev in g[1] and g[0] not in LAB: pos=(z,g[1].index(prev)); break
                    if l=='run' and pos and out[pos[0]][0]=='run': out[pos[0]][1].insert(pos[1]+1,x)
                    else:
                        z=pos[0]+1 if pos else next((z for z,g in enumerate(out) if g[0] in LAB or g[1] and g[1][0].startswith(('Check:','See [['))),len(out))
                        out.insert(z,[l,[x]])
            if l not in LAB: prev=x
    r=[]
    for l,k in out:
        if not k: continue
        r.append((l if l in LAB else '')+(', ' if l=='Names: ' else '; ').join(k)+'.')
    return ' '.join(r)
def indent(t):          # a conflict block as the store writes it
    return re.sub(r'(?m)^(    conflict:\n)(    - (?:.*\n)(?:      .*\n|    - .*\n)*)',lambda m:m[1]+''.join('  '+l+'\n' for l in m[2].splitlines()),t)
if __name__=='__main__':
    W='--write' in sys.argv
    q=lambda s:'    '+yaml.dump({'n':s},allow_unicode=True,width=10**7)
    k=0
    for f in sorted(glob.glob('lists/cal/19*.yaml')):
        s=open(f).read()
        if 'conflict:' not in s: continue
        P=re.split(r'(?m)^(?= *- id: cal\.)',s); ch=0
        for j,b in enumerate(P):
            if '\n    conflict:' not in b: continue
            e=yaml.safe_load(b)[0]; cs=e['conflict']; c=[x for x in cs if x.get('field')=='n']
            if not c: continue
            c=c[0]; assert len([x for x in cs if x.get('field')=='n'])==1,e['id']
            if c.get('base') is None: print('NOBASE',e['id'],c); continue
            r=merge(c['base'],c['ours'],c['theirs']); k+=1
            print('\n##',e['id']); 
            for t in ('base','ours','theirs'): print('  ',t[0].upper(),c[t])
            print('   =',r)
            if W:
                rest=[x for x in cs if x is not c]
                b2=re.sub(r'(?m)^    n: .*\n(?:      .*\n|\n)*',lambda _:q(r),b,count=1)
                b2=re.sub(r'(?m)^    conflict:\n(?:      .*\n|\n|    - .*\n)*','',b2)
                if rest: b2=b2.rstrip('\n')+'\n'+''.join('    '+l+'\n' for l in yaml.safe_dump({'conflict':rest},allow_unicode=True,sort_keys=False,width=10**6).splitlines())
                b2=indent(b2); y=yaml.safe_load(b2)[0]; assert y['n']==r and y.get('conflict',[])==rest and {a:v for a,v in y.items() if a not in('n','conflict')}=={a:v for a,v in e.items() if a not in('n','conflict')},e['id']
                P[j]=b2; ch=1
        if ch: open(f,'w').write(''.join(P))
    print(k)
