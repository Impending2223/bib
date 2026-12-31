"""tiewrite.py: writes the ties tiefix.py found (tiefix.json) into the calendar."""
import os
WORK=os.environ.get('WORK','work/tmp')
import sys,json;sys.path.insert(0,'tools')
from bib import store,claims
N=json.load(open(WORK+'/tiefix.json'))
s=store.Series('.');t={};n=0
for sec,e in s.lists['cal'].entries():
    if e['id'] in N:
        src=e.get('src') or {'c':claims.chash(e['c'])}
        src['rows']=N[e['id']];e['src']=src;t[id(sec)]=sec;n+=1
for x in t.values(): s.save_section(x)
print(n,'entries',len(t),'files')
