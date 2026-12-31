"""mkaapd.py NAME YEAR FIRST LAST [OTHERS]: list, run folder (each page headed by its PDF and printed page), and the reader's tree and sheet (./bib assign)"""
import os;ORD=os.environ.get('ORD','all');DATE=os.environ['DATE']
import sys,subprocess,os,re
import os; S=os.environ['READS']+'/'; HERE=os.path.dirname(os.path.abspath(__file__))+'/'; n,y,a,b=sys.argv[1:5]; beside=(sys.argv+[''])[5]; R=S+'runs/'+n
ids=dict(tuple(l.split()[1:3]) for l in open(HERE+'lists.sh') if l.startswith('aapd '))
rows=open(f'/home/user/bib/notes/aapd-reading/{y}.tsv').read().rstrip('\n').split('\n')
def num(r): return int(re.match(r'\d+',r.split('\t')[0])[0])
FREE={l.split('\t')[1] for l in open('/home/user/bib/notes/aapd-reading/put-by.tsv') if l.split('\t')[0]=='aapd-'+y and l.rstrip().endswith('free')}  # put by once, free now: read whatever its order
sel=[r for r in rows[1:] if (ORD=='all' or r.split('\t')[5]==ORD or r.split('\t')[0] in FREE) and int(a)<=num(r)<=int(b)]
_pb={tuple(l.split('\t')[:2]) for l in open('/home/user/bib/notes/aapd-reading/put-by.tsv') if l.rstrip().endswith('waits')}; _k='aapd-'+str(y); print('put by:',[r.split('\t')[0] for r in sel if (_k,r.split('\t')[0]) in _pb]); sel=[r for r in sel if (_k,r.split('\t')[0]) not in _pb]
os.makedirs(R,exist_ok=True); open(R+'/list.tsv','w').write('\n'.join([rows[0]]+sel)+'\n')
subprocess.run(['python3',HERE+'mkrun.py',n,ids[y],R+'/list.tsv'],check=True)
t=open(R+'/text.txt').read()
def head(m):
    pg=int(m[1]); ls=[l for l in m[2].strip().split("\n") if l.strip()]; ls=ls[:2]+ls[-2:]; c=[int(x) for l in ls for x in re.findall(r'(?<!\S)(\d{1,4})(?!\S)',l) if 100<=pg-int(x)<=140]
    return f'\n==== PDF p. {pg} = printed p. {c[0] if c else "? (see the pages beside it)"} ====\n{m[2]}'
t=re.sub(r'(?s)\n==== PDF p\. (\d+) ====\n(.*?)(?=\n==== PDF p\.|\Z)',head,t); open(R+'/text.txt','w').write(t)
if True:
    al=[r.split('\t') for r in rows[1:]]; off=sorted((int(r[3]),int(r[3])-int(r[2])) for r in al if r[3] and r[2])
    def pr(p):
        o=[x for q,x in off if q<=p]; return p-(o[-1] if o else off[0][1])
    t=re.sub(r'==== PDF p\. (\d+) = printed p\. [^=]*====',lambda m:f'==== PDF p. {m[1]} = printed p. {pr(int(m[1]))} ====',t); open(R+'/text.txt','w').write(t)
print('pages without a number:',t.count('printed p. ?'))
if os.path.exists(S+f'runs/persons-{y}.txt'): subprocess.run(['cp',S+f'runs/persons-{y}.txt',R+'/persons.txt'])
f=[r.split('\t') for r in sel]
subprocess.run(['./bib','assign','reader',n,'--source',f'w.aapd-{y}',R+'/',R+'/list.tsv','--dir',S+'readers','--day',DATE]+(['--others',beside] if beside else []),cwd='/home/user/bib',check=True)
print(sum(int(x[4] or 1) for x in f),'pages of documents')
print('ROWS WITHOUT A START OR A PAGE COUNT (the text is short there: add the pages by hand):',[x[:5] for x in f if not x[3] or not x[4]])
