"""bringin.py SOURCE BYWORK LETTERS: brings the finished spans (letters) of a shared reader tree into the main tree while the
other spans are still being read: a shadow copy of the tree holds only their files and ledger rows; `readers merge` runs on it;
people rows this run brings and none of these patches uses are taken out; their edges are joined to by-work/BYWORK.yaml.
The spans brought in are listed in S/work/broughtin-SOURCE.txt and are left out of later calls."""
import sys,os,re,json,glob,shutil,subprocess,yaml
S=os.environ['READRUN'].rstrip('/')+'/'; M='/home/user/bib/'
src,byw,let=sys.argv[1],sys.argv[2],sys.argv[3]
os.chdir(M)
T=S+f'readers/{src}-sonnet'; new=f'{src}x{let}'; N=S+f'readers/{new}-sonnet'
if os.path.exists(N): shutil.rmtree(N)
subprocess.run(['cp','-a',T,N],check=True)
m=json.load(open(S+f'readers/{src}.json')); m['source']=new; m['trees']={'sonnet':N}; m['merged']=False
json.dump(m,open(S+f'readers/{new}.json','w'))
mine=lambda n: re.search(re.escape(src)+'(['+let+'])-(?:sonnet|edges)',n)
edges={}
for d in ('inbox','inbox/witnesses','notes/book-checks'):
    for f in glob.glob(N+f'/{d}/*{src}*'):
        b=os.path.basename(f)
        if not mine(b): os.remove(f)
        elif '-edges' in b: edges[b]=open(f).read(); os.remove(f)
subprocess.run([sys.executable,M+'tools/readrun/madefix.py']+glob.glob(N+f'/inbox/witnesses/*{src}*'),check=True)
edges={b:re.sub(r'\bx\.\.(?=[a-z0-9])','x.undated.',t) for b,t in edges.items()}
p=N+'/inbox/new-entries.tsv'; L=open(p).read().splitlines(True)
base=set(subprocess.run(['git','-C',N,'show',m['commit']+':inbox/new-entries.tsv'],capture_output=True,text=True).stdout.splitlines(True))
keep=[l for l in L if l in base or mine(l)]; open(p,'w').writelines(keep); print(len(L)-len(keep),'ledger rows of others left out')
had=set(open('sources/people.yaml').read().splitlines())
r=subprocess.run(['./bib','readers','merge',new,'--dir',S+'readers'],capture_output=True,text=True); print(r.stdout[-2500:],r.stderr[-1500:])
if r.returncode: sys.exit(1)
ren=dict(re.findall(r'reader: (\S+) -> (\S+)',r.stdout)); rp=S+f'work/renames-{src}.tsv'
old=dict(l.rstrip('\n').split('\t') for l in open(rp)) if os.path.exists(rp) else {}
for f in glob.glob(f'inbox/*{src}[{let}]-sonnet.yaml'):
    t=open(f).read(); own={o['add']['entry']['id'] for o in yaml.load(t,Loader=yaml.CSafeLoader)['ops'] if 'add' in o}
    k=0
    for a,b in old.items():
        if a in own or a in ren.values(): continue
        t,c=re.subn(re.escape(a)+r'(?![\w-])',b,t); k+=c
    if k: open(f,'w').write(t); print(k,'links to renamed ids mended in',f)
open(rp,'a').writelines(f'{a}\t{b}\n' for a,b in ren.items())
use=''.join(open(f).read() for f in glob.glob(f'inbox/*{src}[{let}]-sonnet.yaml'))
rows=[l for l in open('sources/people.yaml').read().splitlines() if l not in had and re.match(r'[a-z0-9-]+: \{',l)]
drop=[l for l in rows if not re.search('name:'+re.escape(l.split(':')[0])+r'(?![\w-])',use)]
s=open('sources/people.yaml').read()
for l in drop: s=s.replace(l+'\n','',1)
open('sources/people.yaml','w').write(s); print(len(rows),'people rows new,',len(drop),'unused taken out')
q=f'sources/witnesses/by-work/{byw}.yaml'; out=open(q).read() if os.path.exists(q) else f'# w.{byw}: its edges.\n'; n=0
if out and not out.endswith('\n'): out+='\n'
for b,t in sorted(edges.items()):
    d=yaml.safe_load(t)
    if not d: continue
    d=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
    for e in d:
        n+=1; out+=f"- at: {yaml.safe_dump(e['at'],allow_unicode=True).strip().removesuffix('...').strip()}\n"+''.join(f"  {k}: {yaml.safe_dump(v,allow_unicode=True,width=10**6).strip().removesuffix('...').strip()}\n" for k,v in e.items() if k!='at')
if n: open(q,'w').write(out); yaml.safe_load(out)
print(n,'edges joined'); open(S+f'work/broughtin-{src}.txt','a').write(let+'\n')
shutil.rmtree(N); os.remove(S+f'readers/{new}.json')
