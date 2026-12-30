"""tiefix.py: after grown.py; ties only what is certain: where the line was one sentence before others were added, its older
sources to that sentence; where one sentence or one source came in, those to each other. Writes tiefix.json (entry id ->
rows), tiefix-left.txt (entries for a reader), prints a sample. tiewrite.py then writes it into the calendar."""
import os
WORK=os.environ.get('WORK','work/tmp')
import json,re,sys,glob,collections,yaml
sys.path.insert(0,'.')
from tools.bib import store,claims,cuts
W='--write' in sys.argv
g=json.load(open(WORK+'/grown.json'))
SR=store.Series();NOW={e['id']:e for _,e in SR.lists['cal'].entries()}
nz=lambda s:re.sub(r'\s+',' ',re.sub(r'\{\d+\}','',str(s or ''))).strip()
key=lambda r:r.rsplit(': ',1)[0]
def spec(e,L):
    """letters -> the row's target in the entry's own form; None where parts and letters do not match"""
    us=claims.units(e['c'])
    if len(L)==len(us): return 'all'
    if not e.get('cuts'): return ', '.join(sorted(L))
    parts=[n for n in cuts.units_of(e) if (claims.parse_target(n,e) or set())<=L]
    got=set().union(*[claims.parse_target(n,e) for n in parts]) if parts else set()
    return ', '.join(parts) if got==L else None
new={};st=collections.Counter();left=[]
for cat,v in g.items():
    for i,o in v:
        e=NOW.get(i)
        if not e: continue
        us=claims.units(e['c']);ou=[nz(u) for u in claims.units(nz(o['c']))]
        nu=[nz(u) for u in us]
        LT=claims.letters(len(us))
        same={LT[k] for k,u in enumerate(nu) if u in ou or u.rstrip('.;')in[x.rstrip('.;') for x in ou]}
        fresh=set(LT)-same
        if len(ou)!=len(same): st['old words not all found']+=1;left.append(i);continue
        src=e.get('src') or claims.mechanical(e)
        if not src: continue
        nomap=not e.get('src')
        old={key(r) for r in ((claims.mechanical(o) or {}).get('rows') or [])+((o.get('src')or{}).get('rows')or[])}
        rows=list(src['rows']);un=[r for r in rows if r.endswith(': ?')] if not nomap else [r for r in rows if r.endswith((': ?',': all'))]
        O=[r for r in un if key(r) in old];N=[r for r in un if key(r) not in old]
        ch={}
        if len(ou)==1:
            s=spec(e,same)
            if s:
                for r in O: ch[r]=f'{key(r)}: {s}'
        if fresh and N and (len(fresh)==1 or len({key(r).split(' ')[0] for r in N})==1 and len(N)==1):
            s=spec(e,fresh)
            if s:
                for r in N: ch[r]=f'{key(r)}: {s}'
        if nomap and len(ch)<len(un):
            for r in un:
                if r not in ch and r.endswith(': all'): ch[r]=f'{key(r)}: ?'
            if not any(not x.endswith('?') for x in ch.values()): ch={}
        if ch:
            new[i]=[ch.get(r,r) for r in rows];st['mended wholly' if not any(r.endswith(': ?') for r in new[i]) else 'mended in part']+=1
            if any(r.endswith(': ?') for r in new[i]): left.append(i)
        else: st['needs reading']+=1;left.append(i)
print(dict(st),'left for reading',len(left))
json.dump(new,open(WORK+'/tiefix.json','w'),ensure_ascii=False);open(WORK+'/tiefix-left.txt','w').write('\n'.join(left))
import random;random.seed(3)
if not W:
    for i in random.sample(sorted(new),7): print('\n',i,'\n',NOW[i]['c'][:500],'\n  ','\n   '.join(new[i]))
