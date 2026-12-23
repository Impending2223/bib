"""STYLE: the reread trial: writes notes/reread-trial/before/LIST.yaml, arm b's patches as they stood before the reread
(notes/reread-trial/before.tsv), from the saved copies and, for lists 1, 6 and 7, the reader's own recorded commands (list 6
was rebuilt by hand in the same way). Kept as the record of how; it needs the trial's own trees and transcripts."""
import json,yaml,os,re,subprocess
R='/home/user/readings/r2/'; OUT='/home/user/bib/notes/reread-trial/before/'
Y=lambda p: yaml.load(open(p,encoding='utf-8'),yaml.CSafeLoader)
fin=lambda n: Y(R+'frus-1963-05-%d-sonnet/inbox/2026-12-22-frus-1963-05-%d-sonnet.yaml'%(n,n))
def out(n,d):
    yaml.safe_dump(d,open(OUT+'%d.yaml'%n,'w'),allow_unicode=True,sort_keys=False,width=110)
def back(n,old,ids,words):
    """The final patch with each entry's line as in old {key: c}; entries not in old are left out."""
    by={}
    for k,i in ids.items(): by[i]=k
    d=fin(n); ops=[]; ch=drop=0
    for o in d['ops']:
        if 'add' in o:
            e=o['add']['entry']
            if e['id'].startswith('cal.thread'): ops.append(o); continue
            k=by[e['id']]
            if k not in old: drop+=1; continue
            ch+=e['c']!=old[k]; e['c']=old[k]
        ops.append(o)
    d['ops']=ops; out(n,d); print(n,'before',len(old),'entries; changed',ch,'; added since',drop,'; gone since',[k for k in old if k not in ids])
# 1
S=R+'scratch/frus-1963-05-1-sonnet'; P='/home/user/judge/replay1'
for f in ('064555-Bash.sh','064626-Bash.sh'):
    t=open(P+'/'+f).read().replace(S,P)
    if f.startswith('064626'): t=re.split(r"\nEOF\n",t)[0]+"\nEOF\n"
    open(P+'/x.sh','w').write(t); subprocess.run(['bash',P+'/x.sh'])
g={}; exec(open(P+'/entries.py').read(),g); E={}
g['build'](lambda key,date,when,thread,c,*a,**k: E.__setitem__(key,c), lambda *a,**k:'', lambda *a,**k:'', lambda *a,**k:'', lambda *a,**k:'')
back(1,E,json.load(open(S+'/km.json')),None)
# 7
S=R+'scratch/frus-1963-05-7-sonnet/'; E={}
D=os.path.expanduser("~/.claude/projects/-home-user-bib/d3f0afe7-efb9-51f6-9beb-973d8e998710/subagents/agent-a1de30fa3f27c48dd.jsonl")
src={}
for l in open(D):
    r=json.loads(l)
    if r.get('type')=='assistant':
        for c in r['message']['content']:
            if c['type']=='tool_use' and c['name']=='Write' and re.search(r'/e[1-4]\.py$',c['input']['file_path']): src.setdefault(c['input']['file_path'][-5:],c['input']['content'])
g={'A':lambda key,date,thread,c,*a,**k: E.__setitem__(key,c)}
for f in sorted(src):
    t=re.sub(r"^exec\(open.*$","",src[f],flags=re.M)
    exec(t,g)
back(7,E,json.load(open(S+'ids.json')),None)
# 2
t=open('/home/user/readings/snapshots/b/frus-1963-05-2-sonnet/20261223T075424Z.yaml',encoding='utf-8').read()
d=yaml.load(t,yaml.CSafeLoader); hit=0
for o in d['ops']:
    e=o.get('add',{}).get('entry')
    if e:
        for a,b in ((" on a visit of May 2–4, with Nehru"," with Nehru"),("others endorsed U.S. linear plans through 1962, and the","and the")):
            if a in e['c']: e['c']=e['c'].replace(a,b); hit+=1
now={o['add']['entry']['c'][:60]:o['add']['entry']['id'] for o in fin(2)['ops'] if 'add' in o}
for o in d['ops']:   # four entries took another id later, their lines the same
    e=o.get('add',{}).get('entry')
    if e and e['c'][:60] in now: e['id']=now[e['c'][:60]]
print(2,'reversed',hit); out(2,d)
for n,s in ((4,'20261223T065507Z'),(5,'20261223T071137Z')):
    d=Y('/home/user/readings/snapshots/b/frus-1963-05-%d-sonnet/%s.yaml'%(n,s)); out(n,d)
for n in (1,2,4,5,6,7):
    a={o['add']['entry']['id']:o['add']['entry']['c'] for o in Y(OUT+'%d.yaml'%n)['ops'] if 'add' in o}
    b={o['add']['entry']['id']:o['add']['entry']['c'] for o in fin(n)['ops'] if 'add' in o}
    w=lambda x: sum(len(c.split()) for c in x.values())
    print(n,len(a),'->',len(b),'same id, line changed',sum(a[i]!=b[i] for i in a if i in b),'words',w(a),'->',w(b))
