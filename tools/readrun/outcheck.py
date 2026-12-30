"""outcheck.py CARD ID...: a cite of CARD that fell into a Check sentence moved before the first ' Check:' """
import sys,re;sys.path.insert(0,'tools')
from bib import store
card=sys.argv[1]
for i in sys.argv[2:]:
    S=store.Series(); _,s,e=S.get(i); n=e['n']
    m=re.search(r'; (\[\[w\.'+card+r'\]\], (?:\([^)]*\)|[^\[;.(])*)(?=\. |\.$|;)',n); k=n.find(' Check:')
    if not m or m.start()<k: print('!!',i); continue
    n=n[:m.start()]+n[m.end():]
    a=n[:k].rstrip(); e['n']=a+' '+m.group(1)+'.'+n[k:]
    S.save_section(s); print(i,e['n'][max(0,k-60):k+260])
