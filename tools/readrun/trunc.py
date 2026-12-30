"""lines ending mid-word or without a stop, new since REV"""
import sys,re,glob,subprocess,concurrent.futures as cf
def lines(t):
    out={}; i=None
    for x in t.split('\n'):
        m=re.match(r'\s*- id: (\S+)',x)
        if m: i=m[1]
        m=re.match(r"    c: (.*)",x)
        if m and i: out[i]=m[1]
    return out
def f(p):
    n=lines(open(p).read()); o=lines(subprocess.run(['git','show',f'{sys.argv[1]}:{p}'],capture_output=True,text=True).stdout)
    r=[]
    for i,c in n.items():
        if o.get(i)==c: continue
        d=re.sub(r"\{\d+\}","",c).strip()
        if d[:1] in "'\"" and d[-1:]==d[:1]: d=d[1:-1]
        ps=[x.strip() for x in re.split(r'\{\d+\}',c.strip("'"))]
        if not re.search(r"""[.?!…"')\]”’%*]$""",d): r.append((i,'end',d[-90:]))
        for a in ps[:-1]:
            if not re.search(r"""[.?!;:,…"')\]”’*—–-]$""",a): r.append((i,'cut',a[-90:]))
        for a in ps:
            if len(a)>25 and sum(b.startswith(a[:60]) for b in ps)>1: r.append((i,'twice',a[:90]))
    r.append((p,"changed",sum(o.get(i)!=c for i,c in n.items()))) if 0 else None; global N
    return r+[("N","N",sum(o.get(i)!=c for i,c in n.items()))]
with cf.ThreadPoolExecutor(4) as x:
    for r in x.map(f,sorted(glob.glob('lists/cal/19*.yaml'))):
        for a in r: print(*a)
