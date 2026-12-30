import yaml,glob,re,difflib,json
rx=re.compile(r'\s+|\S+')
def tok(s): return re.findall(r'\s*\S+',s)
def d(b,x):
    B,X=tok(b),tok(x); return [(i,j,B[i:j],X[k:l]) for t,i,j,k,l in difflib.SequenceMatcher(None,B,X,autojunk=False).get_opcodes() if t!='equal']
def m3(b,o,t):
    "both sides' edits where they do not touch; None and the clash otherwise"
    a=[x+('o',) for x in d(b,o)]; c=[x+('t',) for x in d(b,t)]
    c=[x for x in c if not any(x[:4]==y[:4] for y in a)]
    al=sorted(a+c,key=lambda x:(x[0],x[1]))
    for p,q in zip(al,al[1:]):
        if q[0]<p[1] or (q[0]==p[0]): return None
    B=tok(b); out=[];i=0
    for x in al: out+=B[i:x[0]]+x[3]; i=x[1]
    return ''.join(out+B[i:])
if __name__=='__main__':
    for f in sorted(glob.glob('lists/cal/196*.yaml')):
        s=open(f).read()
        if 'conflict:' not in s: continue
        for e in yaml.load(s,Loader=yaml.CSafeLoader)['entries']:
            for k in e.get('conflict') or []:
                fl=k.get('field'); print('\n##',e['id'],fl or k,f)
                if fl in('c','n'):
                    b,o,t=(k.get(x) or '' for x in('base','ours','theirs')); r=m3(b,o,t)
                    print('  MERGES' if r else '  CLASH')
                    if not r or 1:
                        for w,x in(('main',o),('mine',t)):
                            for i,j,u,v in d(b,x): print('   ',w,i,'-',''.join(u)[:300],'| +',''.join(v)[:500])
                elif fl not in('src','cuts'): print({x:k.get(x) for x in('base','ours','theirs')})
