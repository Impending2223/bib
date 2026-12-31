import json,re,glob,yaml,collections,math,datetime,unicodedata,random,sys,pickle,os
import os
S=os.environ['WORK']
keep=json.load(open(S+'/keep.json'));F=json.load(open(S+'/cards.json'))
STOP=set("the a an and or of to in on at for by with from his her its their he she it they that this these those as is are was were be been be not no nor but into over under after before about against than then so up out off more most some any all one two three says say said tells told asks asked will would may might can could has have had new first last also very who whom which what when where how why jan feb mar apr may june jun july jul aug sept sep oct nov dec january february march april august september october november december monday tuesday wednesday thursday friday saturday sunday day days week weeks month months year years early late mid".split())
def norm(t):
    t=unicodedata.normalize('NFKD',t); t=''.join(ch for ch in t if not unicodedata.combining(ch))
    return t.replace('’',"'").replace('đ','d').replace('Đ','D')
def toks(t):
    t=norm(t).lower(); t=re.sub(r"'s\b","",t)
    out=[]
    for w in re.findall(r"[a-z]+|\d[\d,\.]*\d|[\u4e00-\u9fff]{2}",t):
        w=w.replace(',','')
        if w in STOP or (len(w)<3 and not w.isdigit()) or re.fullmatch(r'19\d\d',w): continue
        if not w.isdigit() and len(w)>4: w=re.sub(r'(ing|ed|es|s)$','',w)[:6]
        out.append(w)
    return set(out)
def clean(s): return re.sub(r'\[\[[^\]]*\]\]|\]\(http[^)]*\)|`[^`]*`|cal\.\S+','',s or '')
E=[]
for f in glob.glob('lists/cal/[0-9]*.yaml'):
    for e in yaml.load(open(f),Loader=yaml.CSafeLoader)['entries']:
        n=str(e.get('n',''));c=str(e.get('c',''))
        E.append(dict(id=e['id'],date=str(e.get('date','')),c=toks(clean(c)),n=toks(clean(n)),raw=n))
df=collections.Counter()
for e in E:
    e['all']=e['c']|e['n']; df.update(e['all'])
N=len(E)
idf=lambda w: math.log(N/(1+df.get(w,0)))
byday=collections.defaultdict(list);bym=collections.defaultdict(list);byy=collections.defaultdict(list);bymd=collections.defaultdict(list);inv=collections.defaultdict(set)
cite=collections.defaultdict(list)
for i,e in enumerate(E):
    d=e['date']
    byy[d[:4]].append(i)
    if len(d)>=7: bym[d[:7]].append(i)
    if len(d)==10: byday[d].append(i); bymd[d[5:]].append(i)
    for w in e['all']: inv[w].add(i)
    for m in re.finditer(r'\[\[(w\.[a-z0-9-]+)\]\]([^;\[]{0,80})',e['raw']):
        cite[m[1]].append((i,{int(v) for v in re.findall(r'(?<![\d,])\d{1,4}(?![\d,:])',m[2].split('(')[0]) if int(v)<1900}))
M={'jan':1,'feb':2,'mar':3,'apr':4,'may':5,'jun':6,'jul':7,'aug':8,'sep':9,'oct':10,'nov':11,'dec':12}
MR=r'\b(Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)(?:uary|ruary|ch|il|ust|ember|ober|t)?\.?(?![a-z])'
def dates(x):
    out=[];yr=None
    for s in (x['dt'],x['m']):
        ys=re.findall(r'(?<![\d,])(19[67]\d)(?![\d,])',s)
        if ys: yr=ys[0];break
    for s in (x['dt'],x['m']):
        for a in re.finditer(r'(19[67]\d)-(\d\d)(?:-(\d\d))?',s): out.append((a[1],int(a[2]),int(a[3]) if a[3] else None))
        for a in re.finditer(MR+r'(?:\s+(\d{1,2})(?!\d))?(?:,?\s+(19[67]\d))?',s):
            out.append((a[3] or yr,M[a[1][:3].lower()],int(a[2]) if a[2] else None))
        if out: break
    return out,yr
def cands(x):
    ds,yr=dates(x);c=set()
    for y,m,d in ds:
        if d:
            for y2 in ([y] if y else [str(v) for v in range(1960,1970)]):
                try: base=datetime.date(int(y2),m,d)
                except ValueError: continue
                for k in (-2,-1,0,1,2): c.update(byday.get((base+datetime.timedelta(k)).isoformat(),[]))
                c.update(i for i in bym.get('%s-%02d'%(y2,m),[]) if len(E[i]['date'])==7)
        elif y: c.update(bym.get('%s-%02d'%(y,m),[]))
    lvl='day' if any(d for _,_,d in ds) else 'month' if ds else 'year' if yr else 'none'
    if not ds and yr: c.update(byy[yr])
    return c,lvl,ds
def score(x):
    q=toks(clean(x['m']))
    if not q: return 0,None,'none',0
    c,lvl,ds=cands(x)
    W=sum(idf(w) for w in q)
    if lvl=='none' or not c:
        if lvl=='none':
            rare=sorted(q,key=lambda w:-idf(w))[:4]
            c=set().union(*[inv.get(w,set()) for w in rare])
    best=(0,None)
    for i in c:
        e=E[i]
        s=sum(idf(w) for w in q&e['c'])+0.7*sum(idf(w) for w in (q&e['n'])-e['c'])
        if s/W>best[0]: best=(s/W,i)
    # same card, same page, near date
    card=F.get(x['f'],'')
    pg=re.match(r'\D{0,6}(\d{1,4})',x['pg'] or '')
    pb=0;pi=None
    if card and pg:
        p=int(pg[1])
        for i,pages in cite.get(card,[]):
            if p in pages and i in c:
                s=sum(idf(w) for w in q&E[i]['all'])/W
                if s>=pb: pb=s;pi=i
    return best[0],(E[best[1]]['id'] if best[1] is not None else None),lvl,(pb,E[pi]['id'] if pi is not None else None,len(q))
res=[]
for x in keep:
    s,i,l,p=score(x); x.update(score=s,hit=i,lvl=l,pg_s=p[0] if p else 0,pg_hit=p[1] if p else None,nq=p[2] if p else 0); res.append(x)
json.dump(res,open(S+'/scored.json','w'),ensure_ascii=False)
if __name__=='__main__':
    h=collections.Counter((x['lvl'],int(x['score']*10)) for x in res)
    for l in ('day','month','year','none'): print(l,[h[(l,k)] for k in range(11)])
    random.seed(3)
    for lo,hi in ((.25,.35),(.35,.45),(.45,.55),(.55,.65)):
        s=[x for x in res if lo<=x['score']<hi]
        print('=====',lo,len(s))
        D={e['id']:e for e in E}
        import subprocess
        for x in random.sample(s,8):
            print('ROW',x['lvl'],x['dt'][:30],'|',x['m'][:170],'\n  ->',x['hit'],x['pg_s'])
    ids={x['hit'] for x in res}
