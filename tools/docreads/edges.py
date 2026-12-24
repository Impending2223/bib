"""edges.py BYWORK FILE...: add to sources/witnesses/by-work/BYWORK the edges of the files (yaml, or '# - {..}' comments), each once"""
import sys,yaml,re
f='/home/user/bib/sources/witnesses/by-work/'+sys.argv[1]; have=yaml.safe_load(open(f)) or []
k=lambda x:(str(x['at']),x['of'],x['kind']); H={k(x) for x in have}; add=[]
for b in sys.argv[2:]:
    t=open(b).read(); new=[yaml.safe_load(l) for l in re.findall(r'(?m)^# *(?:- )?(\{at.*\})',t)] or [x for x in yaml.safe_load(t) or [] if 'at' in x]
    for x in new:
        if k(x) not in H: H.add(k(x)); add.append(x)
    print(b[-50:],len(new),len(add))
s=open(f).read(); open(f,'a').write(('' if s.endswith('\n') else '\n')+''.join('- at: %s\n  of: %s\n  kind: %s\n'%(repr(str(x['at'])),x['of'],x['kind']) for x in add))
