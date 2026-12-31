"""mkddf.py NAME VOL FIRST LAST OFFSET [OTHERS]: list, run folder (each page headed by its PDF and printed page, OFFSET less), and the reader's tree and sheet (./bib assign), for a stretch of the DDF"""
import os;ORD=os.environ.get('ORD','all');DATE=os.environ['DATE']
import sys,subprocess,os,re
import os; S=os.environ['READS']+'/'; HERE=os.path.dirname(os.path.abspath(__file__))+'/'; n,vol,a,b,off=sys.argv[1:6]; beside=(sys.argv+[''])[6]; R=S+'runs/'+n
ids=dict(tuple(l.split()[1:3]) for l in open(HERE+'lists.sh') if l.startswith('ddf '))
rows=open(f'/home/user/bib/notes/ddf-reading/{vol}.tsv').read().rstrip('\n').split('\n')
FREE={l.split('\t')[1] for l in open('/home/user/bib/notes/aapd-reading/put-by.tsv') if l.split('\t')[0]=={'1961-1':'ddf-1961 I','1961-2':'ddf-1961 II'}.get(vol,vol) and l.rstrip().endswith('free')}  # put by once, free now: read whatever its order
sel=[r for r in rows[1:] if (ORD=='all' or r.split('\t')[5]==ORD or r.split('\t')[0] in FREE) and int(a)<=int(r.split('\t')[0])<=int(b)]
_pb={tuple(l.split('\t')[:2]) for l in open('/home/user/bib/notes/aapd-reading/put-by.tsv') if l.rstrip().endswith('waits')}; _k={'1961-1':'ddf-1961 I','1961-2':'ddf-1961 II'}.get(vol,vol); print('put by:',[r.split('\t')[0] for r in sel if (_k,r.split('\t')[0]) in _pb]); sel=[r for r in sel if (_k,r.split('\t')[0]) not in _pb]
os.makedirs(R,exist_ok=True); open(R+'/list.tsv','w').write('\n'.join([rows[0]]+sel)+'\n')
subprocess.run(['python3',HERE+'mkrun.py',n,ids[vol],R+'/list.tsv'],check=True)
f=[r.split('\t') for r in sel]
t=open(R+'/text.txt').read(); t=re.sub(r'(?m)^==== PDF p\. (\d+) ====$',lambda m:f'==== PDF p. {m[1]} = printed p. {int(m[1])-int(off)} ====',t); open(R+'/text.txt','w').write(t)
if os.path.exists(S+f'runs/persons-{vol}.txt'): subprocess.run(['cp',S+f'runs/persons-{vol}.txt',R+'/persons.txt'])
subprocess.run(['./bib','assign','reader',n,'--source','w.ddf-'+vol[:4],R+'/',R+'/list.tsv','--dir',S+'readers','--day',DATE]+(['--others',beside] if beside else []),cwd='/home/user/bib',check=True)
print(sum(int(x[4] or 1) for x in f),'pages of documents')
print('ROWS WITHOUT A START OR A PAGE COUNT (the text is short there: add the pages by hand):',[x[:5] for x in f if not x[3] or not x[4]])
