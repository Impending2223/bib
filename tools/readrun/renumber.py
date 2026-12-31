"""renumber.py REF WORKTREE OURS ALLREFS...: before a branch's first join: its new ids that OURS gives to another event get
free numbers (free in every ref named, aliases counted), in a commit on REF made in WORKTREE; prints the commit to merge."""
import re,subprocess,sys,difflib,os
ref,wt,ours,*allrefs=sys.argv[1:]
def g(*a): return subprocess.run(['git','-C',wt,*a],capture_output=True,text=True,check=True).stdout
def ids(r):
    out={}
    for l in g('grep','-E',r'^ *- id: cal\.',r,'--','lists/cal').splitlines():
        _,f,x=l.split(':',2); m=re.search(r'- id: (\S+)',x); out[m[1]]=f
    return out
def cline(r,f,i,cache={}):
    t=cache.get((r,f)) or cache.setdefault((r,f),g('show',f'{r}:{f}'))
    m=re.search(r'(?m)^( *)- id: '+re.escape(i)+r'\n((?:\1  .*\n|\n)*)',t); b=m[2]
    c=re.search(r'(?m)^ +c: ((?:.*\n)(?:      +.*\n)*)',b); return (c[1] if c else '').strip()
base=g('merge-base',ours,ref).strip()
assert ours!="HEAD"
A,B,C=ids(ours),ids(ref),ids(base)
clash=[i for i in B if i in A and i not in C]
used=set(A)|set(B)|set(re.findall(r"cal\.[\w.-]+",g("grep","-hE",r"^ *(aliases:|- cal\.)",ours,"--","lists/cal")))
for r in allrefs: used|=set(ids(r))
ren={}
for i in clash:
    a,b=cline(ours,A[i],i),cline(ref,B[i],i)
    if a==b: continue
    q=difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
    print(f'{i} {q:.2f}\n   A {a[:230]}\n   B {b[:230]}',file=sys.stderr)
    if q>0.6: continue
    stem=re.sub(r'-\d+$','',i) if re.search(r'-\d+$',i) and re.sub(r'-\d+$','',i) in used else i
    n=2
    while f'{stem}-{n}' in used: n+=1
    ren[i]=f'{stem}-{n}'; used.add(ren[i])
g('checkout','-q','--detach',ref)
if ren:
    rx=re.compile(r'(?<![\w.-])('+'|'.join(map(re.escape,sorted(ren,key=len,reverse=True)))+r')(?![\w-]|\.\w)')
    fs=set()
    for i in ren: 
        r=subprocess.run(['git','-C',wt,'grep','-lF',i],capture_output=True,text=True); fs|=set(r.stdout.split('\n'))-{''}
    n=0
    for f in fs:
        p=os.path.join(wt,f); s=open(p,encoding='utf-8').read(); t,k=rx.subn(lambda m:ren[m[1]],s); n+=k
        if k: open(p,'w',encoding='utf-8').write(t)
    g('commit','-qam','Ids given to two events by two sessions: these renumbered before the join\n\n'+'\n'.join(f'{a} -> {b}' for a,b in ren.items())+('\n\n'+os.environ['TRAILER'] if os.environ.get('TRAILER') else ''))
    print(len(ren),'renumbered',n,'places',file=sys.stderr)
print(g('rev-parse','HEAD').strip())
