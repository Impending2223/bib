"""OURS THEIRS...: ids whose event differs between the merge base and ours, where the branch changed the entry: the change may be on the wrong event. After a join M: swapped.py M^1 M^2; a hit goes to its twin by totwin.py."""
import sys,subprocess,yaml,difflib
from concurrent.futures import ProcessPoolExecutor
def git(*a): return subprocess.run(['git',*a],capture_output=True,text=True).stdout
def load(rev,files):
    out={}
    for f in files:
        for x in git('show',f'{rev}:{f}').split('\n  - id: ')[1:]:
            k,_,r=x.partition('\n'); out[k.strip()]='    id: '+k+'\n'+r
    return out
def P(x): return yaml.load(x,Loader=yaml.CSafeLoader)
def one(b):
    ours=sys.argv[1]; mb=git('merge-base',ours,b).strip()
    fs=[f for f in git('diff','--name-only',mb,b,'--','lists/cal').split() if f.endswith('.yaml') and f.split('/')[-1][:4].isdigit()]
    B,O,T=load(mb,fs),load(ours,fs),load(b,fs); r=[]
    for i,t in T.items():
        x=B.get(i); o=O.get(i)
        if not x or x==t or not o or o==x: continue
        x,t,o=P(x),P(t),P(o)
        if o['c']==x['c']: continue
        q=difflib.SequenceMatcher(None,o['c'][:400],x['c'][:400],autojunk=False).ratio()
        if q<.6 and o['c'][:45]!=x['c'][:45]:
            h=x['c'][:40].replace("'","''") if "'" in x['c'][:40] else x['c'][:40]; tw=[k for k,v in O.items() if h in v]
            r.append((round(q,2),i,tw,[k for k in t if t.get(k)!=x.get(k)],o['c'][:110],x['c'][:110]))
    return b,mb[:9],r
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p:
        for b,mb,r in p.map(one,sys.argv[2:]):
            print('=====',b,mb,len(r))
            for x in sorted(r): print(x[0],x[1],'->',x[2],x[3],'\n   O',x[4],'\n   B',x[5])
