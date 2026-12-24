"""MERGE ID=TWIN...: for a join M (ours M^1, theirs M^2): ID goes back to ours; what theirs changed in it goes to TWIN, field by field
(taken whole where TWIN still has the old text; settled as a field both sides changed where not; else printed)."""
import sys,subprocess,yaml
sys.path.insert(0,'tools')
from bib import store,merge
import settle_fields as sf
def git(*a): return subprocess.run(['git',*a],capture_output=True,text=True).stdout
def get(rev,f,i):
    for x in git('show',f'{rev}:{f}').split('\n  - id: ')[1:]:
        if x.startswith(i+'\n'): return yaml.load('    id: '+x.split('\n# ')[0],Loader=yaml.CSafeLoader)
M=sys.argv[1]; a,b=M+'^1',M+'^2'; mb=git('merge-base',a,b).strip(); S=store.Series(); secs={}
for arg in sys.argv[2:]:
    i,tw=arg.split('='); _,s,e=S.get(i); f='lists/cal/'+s.file.split('/')[-1]; _,s2,_=S.get(tw)
    o,x,t,w=get(a,f,i),get(mb,f,i),get(b,f,i),get(a,'lists/cal/'+s2.file.split('/')[-1],tw)
    assert o and x and t and w,(i,bool(o),bool(x),bool(t),bool(w))
    for k in dict.fromkeys(list(t)+list(x)):
        if k in('id','aliases') or t.get(k)==x.get(k): continue
        if w.get(k)==x.get(k):
            if k in t: w[k]=t[k]
            else: w.pop(k,None)
            print(tw,k,'taken')
        elif k=='n':
            g,why=sf.merge_text(x['n'],w['n'],t['n']); print(tw,'n','merged' if g else '!! '+str(why))
            if g: w['n']=g
            else: print('  B',x['n'],'\n  W',w['n'],'\n  T',t['n'])
        elif k=='src':
            g=sf.merge_src(x.get('src'),w.get('src'),t.get('src')); print(tw,'src','merged' if g else '!!')
            if g: w['src']=g
        elif k=='tags':
            w['tags']=[y for y in w.get('tags',[]) if y in t['tags'] or y not in x.get('tags',[])]+[y for y in t['tags'] if y not in w.get('tags',[]) and y not in x.get('tags',[])]; print(tw,'tags merged')
        else: print('!!',tw,k,'\n  B',x.get(k),'\n  W',w.get(k),'\n  T',t.get(k))
    s.changed=s2.changed=True
    merge._replace(s,S.get(i)[2],store.normalize_entry(o)); merge._replace(s2,S.get(tw)[2],store.normalize_entry(w))
    secs[s.lst.key+s.file]=s; secs[s2.lst.key+s2.file]=s2
for s in secs.values(): S.save_section(s)
