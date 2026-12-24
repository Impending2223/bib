"""tidy2.py [ID 'old' 'new']...: 1) a second bare printing of a cite in a de Gaulle, DDF or AAPD note goes, 2) words in a line are changed and the line's hash with them"""
import re,sys,glob,yaml
sys.path.insert(0,'/home/user/bib/tools')
from bib import claims
a=sys.argv[1:]; ed={}
for i in range(0,len(a),3): ed.setdefault(a[i],[]).append((a[i+1],a[i+2]))
CARD=r'\[\[w\.(?:gaulle-[a-z0-9-]+|ddf-\d+|aapd-\d+)\]\]'
n=0
for f in sorted(glob.glob('/home/user/bib/lists/cal/19*.yaml')):
    t=open(f).read(); ps=re.split(r'(?m)^(?=  - id: )',t); ch=0
    for k,p in enumerate(ps):
        m=re.search(r'(?m)^    n: (.*)$',p); i=re.match(r'  - id: (\S+)',p)
        if not m: continue
        note=m[1]
        for sep in(r'; ',r'\. '):
            for c in re.finditer(r'(?<!To check)'+sep+r'('+CARD+r', [^\[\];()]*?)(?=\. (?:\[\[|See|Made|Names|Check|To check|The order|Note|[A-Z][a-z]+ )|\.?\'?$)',note):
                if note.index(c[1])<c.start(1): note=note[:c.start()]+note[c.end():]; ch+=1; break
        if note!=m[1]: p=ps[k]=p.replace(m[1],note,1)
        if i and i[1] in ed:
            c0=yaml.safe_load(p)[0]['c']
            for o,w in ed[i[1]]:
                assert p.count(o)==1,(i[1],o); p=p.replace(o,w)
            h=str(claims.chash(yaml.safe_load(p)[0]['c'])); old=str(claims.chash(c0))
            p=re.sub(r"(?m)^(      c: )'?"+old+r"'?$",lambda q:q[1]+(h if re.search('[a-df]',h) and not re.fullmatch(r'\d+e\d+',h) else f"'{h}'"),p); ps[k]=p; ch+=1; print(i[1],old,h)
    if ch:
        new=''.join(ps); yaml.safe_load(new); open(f,'w').write(new); n+=ch
print(n)
