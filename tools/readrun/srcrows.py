"""srcrows.py BASE [--write] [ID...]: the claim maps (`src`) two branches both changed, joined row by row and part by part. BASE is
our commit before the joins. A row one side changed is taken from it; one both changed, part by part; a part cut in two
since (`cut_from`) stands as its pieces. Not settled, and printed: a part whose words differ between the sides, a row one
side took out and the other changed, a line itself in conflict. LOOKED=ID,... settles those looked at by eye."""
import os,re,glob,yaml,sys,subprocess,hashlib,collections
W='--write' in sys.argv; only=[a for a in sys.argv[2:] if a.startswith('cal.')]
BASE=sys.argv[1]; REFS=[BASE]+subprocess.run(f'git log --first-parent --merges --format=%P {BASE}..HEAD | cut -d" " -f2',shell=True,capture_output=True,text=True).stdout.split()
REFS+=sorted({subprocess.run(['git','merge-base',BASE,r],capture_output=True,text=True).stdout.strip() for r in REFS[1:]})
def cut(s): return re.split(r'(?m)^(?= *- id: cal\.)',s)
cache={}
def versions(i,f):
    out=[]
    for r in REFS:
        if (r,f) not in cache:
            t=subprocess.run(['git','show',f'{r}:{f}'],capture_output=True,text=True).stdout
            cache[r,f]={m[1]:b for b in cut(t) if (m:=re.match(r'\s*- id: (\S+)',b))}
        b=cache[r,f].get(i)
        if b:
            try: out.append(str(yaml.safe_load(b)[0].get('c','')))
            except Exception: pass
    return out
def clauses(c):
    o={}; pos=0
    for m in re.finditer(r'((?:\{[^{}]*\d[^{}]*\})+)',c):
        w=c[pos:m.start()].strip(); pos=m.end()
        for u in re.findall(r'\d+',m[1]): o[u]=re.sub(r'\W+',' ',w).strip().lower()
    return o
def sp(rows):
    d=collections.OrderedDict()
    for r in rows or []:
        k,_,u=str(r).rpartition(': '); d.setdefault(k,[]); d[k]+=[x for x in re.split(r',\s*',u) if x not in d[k]]
    return d
def m3(b,o,t):
    B,O,T=set(b or []),set(o or []),set(t or [])
    keep=[u for u in (o or [])+[x for x in (t or []) if x not in (o or [])] if (u in O and u in T) or (u not in B)]
    if len(keep)>1 and '?' in keep: keep.remove('?')
    return keep
def dump(src,ind):
    y=yaml.safe_dump({'src':src},allow_unicode=True,sort_keys=False,width=10**6,default_flow_style=False)
    y=re.sub(r'(?m)^(\s*)- ',r'\1  - ',y)
    return ''.join(ind+l+'\n' for l in y.splitlines())
done=0; flags=[]; LOOKED=set(filter(None,os.environ.get('LOOKED','').split(',')))
for f in sorted(glob.glob('lists/cal/19*.yaml')):
    s=open(f).read()
    if 'conflict:' not in s: continue
    P=cut(s); ch=False
    for n,b in enumerate(P):
        if '\n    conflict:' not in b: continue
        e=yaml.safe_load(b)[0]; i=e['id']
        if only and i not in only: continue
        cs=e['conflict']; F={k.get('field') for k in cs}
        if 'src' not in F or F&{'c','cuts','cut_from'}: continue
        S=[k for k in cs if k.get('field')=='src']
        if len(S)>1: flags.append((i,'two src conflicts')); continue
        k=S[0]; ba,ou,th=[x if isinstance(x,dict) else {} for x in (k.get('base'),k.get('ours'),k.get('theirs'))]
        if not ou or not th: flags.append((i,'a side empty')); continue
        extra=(set(ou)|set(th))-{'c','rows'}
        if any(ou.get(x)!=th.get(x) for x in extra): flags.append((i,'other keys',extra)); continue
        B,O,T=sp(ba.get('rows')),sp(ou['rows']),sp(th['rows'])
        c=str(e['c']); cl=clauses(c); vs=[clauses(v) for v in versions(i,f)]
        inv={}
        for a_,b_ in (e.get('cut_from') or {}).items(): inv.setdefault(str(b_),[]).append(str(a_))
        def spl(x):
            if not x.isdigit() or x in cl: return [x]
            r=[z for y in inv.get(x,[]) for z in spl(y)]
            return sorted(r,key=lambda z:c.index('{'+z+'}') if '{'+z+'}' in c else 0) or [x]
        same=lambda p,q:sorted({y for x in p for y in spl(x)})==sorted({y for x in q for y in spl(x)})
        ln=lambda x:re.sub(r'\{[\d,\s–-]+\}','',str(x)); other_line=th.get('c')!=hashlib.sha1(ln(c).encode()).hexdigest()[:8]
        out=collections.OrderedDict(); bad=[]
        for key in list(O)+[x for x in T if x not in O]:
            o,t,bb=O.get(key),T.get(key),B.get(key)
            if o is not None and t is not None: u=(o if o==t or t==bb else t if o==bb or (all(x.isdigit() and x in cl for x in t) and not all(x.isdigit() for x in bb or [])) else m3(bb,o,t))
            elif bb is not None:
                other=o if o is not None else t
                if other==bb: continue
                if o is not None and all(not x.isdigit() for x in bb): continue        # the readers took the row out; ours only spelt its letters as numbers
                if same(other,bb) or other==['?']: continue
                u=other; bad.append(('one side dropped, other changed',key,bb,other))
            else: u=o if o is not None else t
            u=[y for x in u for y in spl(x)]; u=list(dict.fromkeys(u))
            if not u: bad.append(('nothing left',key,bb,o,t)); u=o or t
            if any(x.isdigit() for x in u) and any(re.fullmatch('[A-Z]+',x) for x in u): bad.append(('letters and numbers mixed',key,bb,o,t))
            if u==t!=o and any(re.fullmatch('[A-Z]+',x) for x in u) and other_line: bad.append(('letters of their line, not ours',key,t))
            for x in u:
                if x.isdigit():
                    if x not in cl: bad.append(('no such mark',key,x))
                    elif i not in LOOKED and o!=t and len({v[x] for v in vs if x in v}|{cl[x]})>1: bad.append(('mark means other words',key,x))
            out[key]=u
        if bad: flags.append((i,bad)); continue
        new=dict(ou); new['c']=hashlib.sha1(re.sub(r'\{[\d,\s–-]+\}','',c).encode()).hexdigest()[:8]
        if new['c'] not in (ou.get('c'),th.get('c')) and (ou.get('c') or th.get('c')): flags.append((i,'hash is neither side',new['c'],ou.get('c'),th.get('c'))); continue
        new['rows']=[f'{a}: {", ".join(u)}' for a,u in out.items()]
        rest=[q for q in cs if q is not k]
        m=re.search(r'(?m)^    src:\n(?:      .*\n)*',b)
        nb=b[:m.start()]+dump(new,'    ')+b[m.end():]
        m=re.search(r'(?m)^    conflict:\n(?:      .*\n)*',nb)
        if rest:
            y=yaml.safe_dump({'conflict':rest},allow_unicode=True,sort_keys=False,width=10**6); y=re.sub(r'(?m)^',r'    ',y.rstrip('\n'))+'\n'; y=re.sub(r'(?m)^    (?=[- ] )','      ',y)
        else: y=''
        nb=nb[:m.start()]+y+nb[m.end():]
        q=yaml.safe_load(nb)[0]; w={**{a:v for a,v in e.items() if a not in('src','conflict')},'src':new}
        if rest: w['conflict']=rest
        assert q==w,i
        P[n]=nb; ch=True; done+=1
    if ch and W: open(f,'w').write(''.join(P))
print(done,'settled'); print(len(flags),'flagged')
for x in flags: print('  ',str(x)[:600])
