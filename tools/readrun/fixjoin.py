"""fixjoin.py [--fix]: the claim maps' errors in the tree; --fix: a cite joined after a parenthesis ('...); II, 27') gets its card printed again, where a claim row names those pages."""
import sys,re,os,glob
os.chdir('/home/user/bib'); sys.path.insert(0,'tools')
from bib import store,claims
er,_=claims.problems(store.Series())
print(len(er),'errors')
if '--fix' in sys.argv:
    want={}
    for i,m in er:
        r=re.search(r"['\"](w\.\S+) ((?:[IVX]+, )?[\d–,n. ]+): ",m)
        if r: want.setdefault(i,set()).add((r[1],r[2]))
    for f in glob.glob('lists/cal/*.yaml'):
        L=open(f).read().split('\n'); cur=None; ch=0
        for k,l in enumerate(L):
            m=re.match(r'  - id: (\S+)',l)
            if m: cur=m[1]
            if cur in want and re.match(r'    n: ',l):
                for w,p in want[cur]:
                    t=re.sub(r'; '+re.escape(p)+r'(?=[ ;.])',f'; [[{w}]], {p}',l,count=1)
                    ch+=t!=l; l=t
                L[k]=l
        if ch: open(f,'w').write('\n'.join(L)); print(f,ch)
    er,_=claims.problems(store.Series()); print(len(er),'left')
for x in er[:25]: print(x[0],x[1][:150])
