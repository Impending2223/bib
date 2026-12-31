"""grown.py SESSION-ID SINCE: from git, the entries whose line a session's own commits (its id in their trailer) changed
and which still have an untied source; writes grown.json in the working folder (WORK), the old line, note and map of each."""
import os
WORK=os.environ.get('WORK','work/tmp')
import subprocess,re,sys,json,collections,yaml
sys.path.insert(0,'.')
from tools.bib import store,claims
g=lambda *a:subprocess.run(['git',*a],capture_output=True,text=True).stdout
nz=lambda s:re.sub(r'\s+',' ',re.sub(r'\{\d+\}','',str(s or ''))).strip()
cs=[l for l in g('log','--no-merges','--reverse','--format=%H','--grep='+sys.argv[1],'--since='+sys.argv[2],'HEAD').split() ]
def blocks(t):
    out={}
    for b in re.split(r'(?m)^(?=[ \t]*- id: )',t)[1:]:
        out[re.match(r'\s*- id: (\S+)',b)[1]]=b
    return out
SR=store.Series();NOW={e['id']:e for _,e in SR.lists['cal'].entries()}
def val(b):
    try: d=yaml.load(re.sub(r'(?m)^'+re.match(r'\s*',b)[0],'',b).split('\n\n')[0],yaml.CSafeLoader); return d[0]
    except Exception: return None
prev={};n=0
for c in cs:
    for f in g('diff-tree','--no-commit-id','--name-only','-r',c,'--','lists/cal').split():
        a=blocks(g('show',f'{c}~1:{f}'));b=blocks(g('show',f'{c}:{f}'))
        for i in b:
            if i in a and a[i]!=b[i] and i in NOW:
                x,y=val(a[i]),val(b[i])
                if x and y and nz(x.get('c'))!=nz(y.get('c')): prev.setdefault(i,x)
res=collections.defaultdict(list)
for i,x in prev.items():
    e=NOW[i];rows=(e.get('src')or{}).get('rows')or[]
    q=[r for r in rows if r.endswith(': ?')]
    if len(claims.units(e.get('c')))<2 or (rows and not q): continue
    n0=str(e.get('n') or '').split('To check:')[0]
    ou=claims.units(x['c']);grew=nz(e['c']).startswith(nz(x['c']).rstrip('.'))
    res['no map' if not rows else ('one' if len(ou)<2 else 'several')+(' grew at end' if grew else ' other')].append(i)
print(len(cs),'commits;',len(prev),'entries whose line changed;',{k:len(v) for k,v in res.items()})
json.dump({k:[(i,dict(c=str(prev[i]['c']),n=str(prev[i].get('n') or ''),src=prev[i].get('src'))) for i in v] for k,v in res.items()},open(WORK+'/grown.json','w'))
