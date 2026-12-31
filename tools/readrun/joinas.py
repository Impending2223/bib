"""joinas.py OLD REF 'words': merges REF, a later head of a branch joined before at its commit OLD, into the branch checked
out, both read with the ids as they stand here (oldnumbers.py HEAD REF first). Refuses where files are uncommitted. The
clashes stand in the entries (./bib conflicts): then notes3.py --write, srcrows.py --write, and the rest by hand."""
import re,subprocess,sys,json,os,tempfile
old,ref,words=sys.argv[1:]; L=os.environ.get('READRUN','.cache').rstrip('/')+'/'
ren=json.load(open(L+f'ren-{ref[:9]}.json'))
def g(*a,ok=(0,),**k):
    r=subprocess.run(['git',*a],capture_output=True,text=True,**k); assert r.returncode in ok,(a[:3],r.stderr[-600:]); return r.stdout
assert not g('status','--porcelain','-uno').strip(),'uncommitted changes'
rx=re.compile(r'(?<![\w.-])('+'|'.join(map(re.escape,sorted(ren,key=len,reverse=True)))+r')(?![\w-]|\.\w)') if ren else None
def renamed(r):
    env={**os.environ,'GIT_INDEX_FILE':tempfile.mktemp(dir=L)}
    g('read-tree',r,env=env); n=0; info=''
    if ren:
        for f in g('grep','-lF',*[x for i in ren for x in('-e',i)],r,ok=(0,1)).split('\n'):
            if not f: continue
            f=f.split(':',1)[1]; s=g('show',f'{r}:{f}'); t,k=rx.subn(lambda m:ren[m[1]],s); n+=k
            h=subprocess.run(['git','hash-object','-w','--stdin'],input=t,capture_output=True,text=True,check=True).stdout.strip()
            info+=f'100644 {h}\t{f}\n'
        subprocess.run(['git','update-index','--index-info'],input=info,text=True,check=True,env=env)
    t=g('write-tree',env=env).strip(); os.remove(env['GIT_INDEX_FILE']); return t,n
(b,_),(t,n)=renamed(old),renamed(ref)
print(len(ren),'ids,',n,'places')
C=os.environ.get('TRAILER','')                       # the commit's last lines, from the session
b=g('commit-tree',b,'-m','base').strip(); t=g('commit-tree',t,'-p',b,'-m','theirs').strip()
r=subprocess.run(['git','merge-tree','--write-tree','--merge-base',b,'HEAD',t],capture_output=True,text=True)
print(r.returncode,'\n'.join(x for x in r.stdout.split('\n')[1:] if 'CONFLICT' in x)[:3000],r.stderr[-400:])
tree=r.stdout.split('\n')[0]
c=g('commit-tree',tree,'-p','HEAD','-p',g('rev-parse',ref).strip(),'-m','Merge: '+words+('\n\n'+C if C else '')).strip(); g('reset','-q','--hard',c); print(c[:9])
