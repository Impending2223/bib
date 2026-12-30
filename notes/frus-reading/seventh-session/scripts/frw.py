import re,glob,sys,yaml
sys.path.insert(0,'tools')
from bib.claims import chash
from bib.cuts import strip
K='[[w.foreign-relations-of-the]], [FRUS';n=r=0
for f in sorted(glob.glob('lists/cal/19*.yaml')):
    s=o=open(f).read()
    if 'w.foreign-relations-of-the' not in s and 'id: cal.1961-10-09.laos-2' not in s: continue
    out=[]
    for b in re.split(r'(?m)^(?=  - id: )',s):
        n+=b.count(K); b=b.replace(K,'[FRUS')
        def row(m):
            global r
            l=m[2]; u=re.search(re.escape(l)+r'\((https://[^)]+)\)',b)
            if not u: print('no link',m[0]); return m[0]
            r+=1; return f"{m[1]}'{u[1]}: "
        b=re.sub(r"(?m)^(        - )'w\.foreign-relations-of-the (\[FRUS [^\]]*\])[^:']*: ",row,b)
        if b.startswith('  - id: cal.1961-10-09.laos-2\n'):
            c=yaml.load(b,Loader=yaml.CSafeLoader)[0]['c']; x=strip(c); x=x[0] if isinstance(x,tuple) else x; b=re.sub(r'(?m)^      c: \S+$','      c: '+chash(x),b)
        out.append(b)
    s=''.join(out)
    if s!=o: yaml.load(s,Loader=yaml.CSafeLoader); open(f,'w').write(s)
print(n,'cites',r,'rows')
