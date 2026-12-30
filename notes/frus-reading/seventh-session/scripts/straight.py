import re,sys,yaml
for f in sys.argv[1:]:
    t=open(f).read(); A=yaml.load(t,Loader=yaml.CSafeLoader); out=[]
    for l in t.split('\n'):
        if '’' in l or 'ʼ' in l:
            m=re.match(r"\s+(?:- )?[a-z_]+: (')",l)
            r="''" if m else "'"
            l=l.replace('’',r).replace('ʼ',r)
        out.append(l)
    n='\n'.join(out); B=yaml.load(n,Loader=yaml.CSafeLoader)
    def fix(x):
        if isinstance(x,str): return x.replace('’',"'").replace('ʼ',"'")
        if isinstance(x,list): return [fix(i) for i in x]
        if isinstance(x,dict): return {k:fix(v) for k,v in x.items()}
        return x
    assert fix(A)==B,f
    open(f,'w').write(n); print(f,'ok')
