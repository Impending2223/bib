"""verify.py: every id at HEAD, and every id added by untracked merged patches, stands in the tree or is an alias; entries changed by months"""
import yaml,subprocess,glob,re,collections
from concurrent.futures import ProcessPoolExecutor
def ids(t):
    d=yaml.load(t,Loader=yaml.CSafeLoader); o={}
    def w(x):
        if isinstance(x,dict):
            if 'id' in x and 'c' in x: o[x['id']]=x
            for v in x.values(): w(v)
        elif isinstance(x,list):
            for v in x: w(v)
    w(d); return o
def one(f):
    b=f.split('bib/')[1]
    h=subprocess.run(['git','show','HEAD:'+b],capture_output=True,text=True).stdout
    c=open(f).read()
    return b,(ids(h),ids(c)) if h!=c else (None,ids(c))
if __name__=='__main__':
    H={};C={};al=set()
    with ProcessPoolExecutor(3) as ex:
        for b,(h,c) in ex.map(one,sorted(glob.glob('/home/user/bib/lists/cal/19[67]*.yaml'))):
            for e in c.values(): al|=set(e.get('aliases') or e.get('alias') or [])
            C|=c; H|=(h if h is not None else c)
    print('at HEAD',len(H),'now',len(C)); print('gone:',[i for i in H if i not in C and i not in al])
    n=subprocess.run(['git','ls-files','-o','--exclude-standard','inbox/merged'],capture_output=True,text=True).stdout.split()
    A=[]
    for f in n:
        for o in yaml.load(open(f),Loader=yaml.CSafeLoader)['ops']:
            if 'add' in o: A.append((f.split('/')[-1],(o['add'].get('entry',o['add']))['id']))
    print(collections.Counter(f for f,_ in A)); print('added but missing:',[x for x in A if x[1] not in C and x[1] not in al])
    S={i for _,i in A}; print('new, in no patch:',[i for i in C if i not in H and i not in S][:20])
    ch=[i for i in H if i in C and C[i]!=H[i]]; print('changed',len(ch))
    for i in ch:
        a,b=str(H[i].get('c')),str(C[i].get('c'))
        if len(b)<len(a) or len(str(C[i].get('n')))<len(str(H[i].get('n'))): print('SHORTER',i,len(a),len(b),len(str(H[i].get('n'))),len(str(C[i].get('n'))))
