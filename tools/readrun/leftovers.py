"""What is left over in the eleventh session's books: the calendar entries that cite them with no source named behind, with a registered
note on the cited page and no record tied, with testimony or an interview cited before "To check:", with "as in", or with no place;
the entries dated by the year alone apart. It counts and lists, and changes nothing.

    python3 tools/readrun/leftovers.py OUT.json        run at the top of the tree; the counts are printed, the entries go in OUT.json
"""
import sys,re,json,collections
sys.path.insert(0,'tools')
from bib import store,claims,footnotes,patchcheck as pc,witnesses
C=['w.hsca-final-report','w.sen-church-alleged-assassination-plots','w.churchill-cointelpro-papers','w.carter-politics-of-rage-1995','w.sen-church-final-report-book-iii','w.sen-church-final-report-book-ii','w.garrow-fbi-and-martin-luther']
s=store.Series('.'); reg=footnotes._register(s)
notes=collections.defaultdict(lambda:collections.defaultdict(set))
for (c,p,n),w in reg.items(): notes[(c,str(p))][str(n)].add((w or {}).get('id') or '')
R=[]
for sec,e in s.lists['cal'].entries():
    n=str(e.get('n') or ''); k=[c for c in C if re.search(re.escape(c)+r'(?![\w-])',n)]
    if not k or 'when' not in e: continue
    pre=n.split('To check:')[0]; its=claims.note_parts(n)[0]
    mine=[i for i in its if claims.item_key(i)[0]=='card' and claims.item_key(i)[1] in C]
    un=[x for x in pc.untied_notes(s,e,None,notes) if x[0] in C]
    rows=(e.get('src') or {}).get('rows') or [] if isinstance(e.get('src'),dict) else []
    named='To check:' in n or any(str(r).startswith('via') for r in rows)
    d=str(e.get('date')); plac=e.get('place') or any(re.match(r'(a|i|city|state|country|p):?',str(t)) and ':place:' in str(t) or str(t).startswith(('city:','state:','country:')) for t in e.get('tags') or [])
    R.append(dict(id=e['id'],d=d,cards=[claims.item_key(i)[1] for i in mine],pins=[(claims.item_key(i)[1],claims.item_key(i)[2]) for i in mine],un=un,named=named,only=all(claims.item_key(i)[1] in C for i in its),
      tes=[i for i in its if re.search(r'(?i)\b(testimony|interview(ed)?|oral history|deposition|affidavit)\b',i) and claims.item_key(i)[0]!='card'],
      asin='as in [[' in n or 'as quoted in' in n, place=bool(plac),c=e['c'],when=e['when'],part=bool(e.get('part_of'))))
json.dump(R,open(sys.argv[1],'w'))
yr=[r for r in R if len(r['d'])==4]; D=[r for r in R if len(r['d'])>4]
p=lambda *a:print(*a)
p(len(R),'entries cite the seven books;',len(yr),'dated by year alone; of them only these books:',sum(r['only'] for r in R))
for nm,X in(('dated',D),('year',yr)):
    p('==',nm); p(' no source named behind (no To check, no via):',sum(not r['named'] for r in X))
    p(' rest on registered note untied:',sum(bool(r['un']) for r in X),' and nothing named:',sum(bool(r['un']) and not r['named'] for r in X))
    for c in C: p('   ',c,'cites',sum(c in r['cards'] for r in X),'unnamed',sum(c in r['cards'] and not r['named'] for r in X),'untied reg note',sum(any(u[0]==c for u in r['un']) for r in X))
    p(' testimony/interview before To check:',sum(bool(r['tes']) for r in X),' as in:',sum(r['asin'] for r in X),' no place:',sum(not r['place'] for r in X), 'of which only-these-books',sum(not r['place'] and r['only'] for r in X))
