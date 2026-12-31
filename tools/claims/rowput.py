"""rowput.py FILE: lines `entry id | source as the map has it, without ": ?" | parts`; turns that untied row into a tied
one in the month file, refusing a part the line does not have, or a row found twice."""
import sys,re,glob,collections
sys.path.insert(0,'.')
from tools.bib import store,claims
SR=store.Series();NOW={};F={}
for f,e in SR.lists['cal'].entries(): NOW[e['id']]=e
want=collections.defaultdict(list)
for l in open(sys.argv[1]):
    p=[x.strip() for x in l.rstrip('\n').split(' | ')]
    if len(p)==3 and p[2]: want[p[0]].append(p[1:])
ok=bad=0
for f in sorted(glob.glob('lists/cal/*.yaml')):
    t=open(f).read();ids=[i for i in re.findall(r'(?m)^\s*- id: (\S+)',t) if i in want]
    if not ids: continue
    for i in ids:
        e=NOW[i];a=re.search(r'(?m)^(\s*)- id: '+re.escape(i)+r'$',t);z=re.search(r'(?m)^'+a[1]+r'- id: |^\S',t[a.end():]);z=a.end()+z.start() if z else len(t)
        b=t[a.start():z]
        for k,s in want[i]:
            import types
            try:
                us=claims.units(e['c'])
                num=bool(re.match(r'a?\d',s)) or s.split(', ')[0] in claims.FIELDS
                L=claims.parse_target(s,e) if num else claims.parse_units(s,len(us))
                assert L and L!='?' and all(x in claims.letters(len(us)) or x in claims.FIELDS for x in L)
                assert not(e.get('cuts') and not num and s!='all')
                if s=='all' and e.get('cuts'):
                    from tools.bib import cuts; s=', '.join(cuts.every(e))
                q=k.replace("'","''")
                n=b.count(q+": ?'");assert n==1,('count',n)
                b=b.replace(q+": ?'",q+": "+s+"'");ok+=1
            except Exception as x: bad+=1;print('NOT',i,'|',k,'|',s,'|',repr(x)[:80])
        t=t[:a.start()]+b+t[z:]
    open(f,'w').write(t)
print('tied',ok,'not',bad)
