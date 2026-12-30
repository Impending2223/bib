"""mkddf.py NAME VOL FIRST LAST TOME OFFSET 'SPAN' 'DONE': list, run folder and assignments for a stretch of the DDF"""
import os;ORD=os.environ.get('ORD','all');DATE=os.environ['DATE']
import sys,subprocess,os
import os; S=os.environ['READS']+'/'; HERE=os.path.dirname(os.path.abspath(__file__))+'/'; n,vol,a,b,tome,off,span,done=sys.argv[1:9]; R=S+'runs/'+n
ids=dict(tuple(l.split()[1:3]) for l in open(HERE+'lists.sh') if l.startswith('ddf '))
rows=open(f'/home/user/bib/notes/ddf-reading/{vol}.tsv').read().rstrip('\n').split('\n')
FREE={l.split('\t')[1] for l in open('/home/user/bib/notes/aapd-reading/put-by.tsv') if l.split('\t')[0]=={'1961-1':'ddf-1961 I','1961-2':'ddf-1961 II'}.get(vol,vol) and l.rstrip().endswith('free')}  # put by once, free now: read whatever its order
sel=[r for r in rows[1:] if (ORD=='all' or r.split('\t')[5]==ORD or r.split('\t')[0] in FREE) and int(a)<=int(r.split('\t')[0])<=int(b)]
_pb={tuple(l.split('\t')[:2]) for l in open('/home/user/bib/notes/aapd-reading/put-by.tsv') if l.rstrip().endswith('waits')}; _k={'1961-1':'ddf-1961 I','1961-2':'ddf-1961 II'}.get(vol,vol); print('put by:',[r.split('\t')[0] for r in sel if (_k,r.split('\t')[0]) in _pb]); sel=[r for r in sel if (_k,r.split('\t')[0]) not in _pb]
os.makedirs(R,exist_ok=True); open(R+'/list.tsv','w').write('\n'.join([rows[0]]+sel)+'\n')
subprocess.run(['python3',HERE+'mkrun.py',n,ids[vol],R+'/list.tsv'],check=True)
card='w.ddf-'+vol[:4]; f=[r.split('\t') for r in sel]; p0=int(f[0][3])-int(off)
src=f"""`{card}`, *Documents diplomatiques français* {vol[:4]}, tome {tome}. Read the {len(sel)} documents of the list `{R}/list.tsv` (nos. {f[0][0]} to {f[-1][0]}, {span}{'' if ORD=='all' else ', those of order '+ORD}), each whole, with its notes. The other documents are read in other runs; {done} Their text: `{R}/text.txt`, each page headed by its page in the PDF; the scan: `{R}/book.pdf`. The text is a machine's reading of a clear scan: where a name, figure or date looks wrong, look at the page image (`pdftoppm -f N -l N -r 110 -png`). Printed page = PDF page less {off}. Cite by the card, the tome, the document's number and the printed page: "[[{card}]], {tome}, no. {f[0][0]}, {p0}-{p0+int(f[0][4])-1}". Tell each talk's or telegram's own substance, joined by document and subject. A dated act of 1960 or after that only an editor's note tells is told like any other. Drive id, for the book-check file: {ids[vol]}."""
oth=f"the queue session and others read other sources (FRUS from 1962 on, *Cankao xiaoxi*, Cuba, the Soviet and Chinese leaderships, civil rights, *CQ*, Nixon). Beside you in this session: {sys.argv[9]}. De Gaulle's letters and speeches of the span are in the calendar (`w.gaulle-...`): find those entries before you add."
subprocess.run(['python3',HERE+'assign.py',n,src,oth,DATE],check=True)
for w in('sonnet',): open(f'{S}runs/{n}-{w}.md','a').write('- Threads: take every slug from lists/cal/th.yaml, never from memory or an old note; a unit no thread fits is filed under the nearest one, and the patch proposes the new thread (C4); a sovereign state that has none may be named as the thread at once (plain name; latin-america-<name>), with a line in your note for the merger to make it.\n')
open(f"{S}runs/{n}-sonnet.md","a").write("- A subentry (`part_of:`) never `follows:` its own parent, only its siblings.\n- One sitting, one parent (C8): the units told at one talk, conference or session are parts (`part_of:`) of one entry for that sitting, which gives its place, hour and people and names each part; two sittings are two parents. Use the entry the calendar has for the meeting where it has one. Never a chain of `follows:` with no parent.\n")
print(sum(int(x[4] or 1) for x in f),'pages of documents')

print('ROWS WITHOUT A START OR A PAGE COUNT (the text is short there: add the pages by hand):',[x[:5] for x in f if not x[3] or not x[4]])

if os.path.exists(S+f'runs/persons-{vol}.txt'): open(f"{S}runs/{n}-sonnet.md","a").write(f"- People: the volume's index of persons, with full names and offices, is `{S}runs/persons-{vol}.txt`: look every name up there before you key it (French \"M.\" is Monsieur, no initial; no title in a key; a surname alone only where the index gives no more), then in `sources/people.yaml` for a key in use.\n")
