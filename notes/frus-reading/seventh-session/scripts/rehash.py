import sys,yaml,re,glob
sys.path.insert(0,'tools')
from bib.claims import chash
from bib.cuts import strip
def fm(h): return "'"+h+"'" if re.fullmatch(r'\d+(e\d+)?',h) else h
def st(c): r=strip(c); return r[0] if isinstance(r,tuple) else r
for f in sorted(glob.glob('lists/cal/19*.yaml')):
    s=open(f).read(); n=0
    if 'src:' not in s: continue
    for e in yaml.load(s,Loader=yaml.CSafeLoader)['entries']:
        r=e.get('src'); c=e.get('c')
        if not isinstance(r,dict) or not c or not r.get('c') or '{' not in c: continue
        h=str(r['c'])
        if h==chash(c)!=chash(st(c)):
            a=s.index(f"- id: {e['id']}\n"); b=re.compile(r"(?m)^      c: '?"+re.escape(h)+r"'?$").search(s,a)
            s=s[:b.start()]+'      c: '+fm(chash(st(c)))+s[b.end():]; n+=1; print(e['id'])
    if n: yaml.load(s,Loader=yaml.CSafeLoader); open(f,'w').write(s)
