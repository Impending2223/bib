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

src=f"""`w.aapd-{y}`, *Akten zur Auswärtigen Politik der Bundesrepublik Deutschland {y}*. Read the {len(sel)} documents of the list `{R}/list.tsv` (nos. {f[0][0]} to {f[-1][0]}{'' if ORD=='all' else ', those of order '+ORD}; {span}), each whole, with its notes. The other documents are read in other runs; {done} Their text: `{R}/text.txt`, each page headed by its page in the PDF and its printed page (the PDF leaves out blank pages, so the difference is not one number: cite the printed page the head gives); the PDF: `{R}/book.pdf` (born digital). The volume's index of persons, for first names: `{R}/persons.txt`. Cite by the card, the document's number and the printed page: "[[w.aapd-{y}]], no. 83, 392-395". A talk is told in entries by subject, each a unit of its own; a bare detail stays with the part of the talk it belongs to. A dated act of 1960 or after that only a note tells is told like any other. Drive id, for the book-check file: {ids[y]}."""
oth=f"the queue session and others read other sources (FRUS from 1962 on, *Cankao xiaoxi*, Cuba, the Soviet and Chinese leaderships, civil rights, *CQ*, Nixon). Beside you in this session: {beside}."
subprocess.run(['python3',HERE+'assign.py',n,src,oth,DATE],check=True)
for w in('sonnet',): open(f'{S}runs/{n}-{w}.md','a').write('- Threads: take every slug from lists/cal/th.yaml, never from memory or an old note; a unit no thread fits is filed under the nearest one, and the patch proposes the new thread (C4); a sovereign state that has none may be named as the thread at once (plain name; latin-america-<name>), with a line in your note for the merger to make it.\n')
open(f"{S}runs/{n}-sonnet.md","a").write("- A subentry (`part_of:`) never `follows:` its own parent, only its siblings.\n- One sitting, one parent (C8): the units told at one talk, conference or session are parts (`part_of:`) of one entry for that sitting, which gives its place, hour and people and names each part; two sittings are two parents. Use the entry the calendar has for the meeting where it has one. Never a chain of `follows:` with no parent.\n")
open(f"{S}runs/{n}-sonnet.md","a").write('- "Already entered", "already told" is no ground for a row under "## Passed over" (C10): that entry takes this volume\'s cite, tied to its sentence, with any words the volume adds. Read each candidate of `./bib dupes` by its whole line, never by its first words.\n')
open(f"{S}runs/{n}-sonnet.md","a").write("- A line of over about 100 words is told in parts (C8): a talk's or telegram's separate subjects are entries under one parent, each with its own thread. Before handing in, count the words of each line and split those over 100, or cut what repeats. The final check is made with each page printed again beside the finished lines from it, every page; the session looks at the record of it.\n")
open(f"{S}runs/{n}-sonnet.md","a").write('- The final check is made once (S11), and closely. Take two or three pages at a time, printed beside the finished lines from them, and go word by word: who says it (the minister, the ambassador, the man he quotes, the editors), hedges ("seems", "would", "might") kept, prospects and reports not told as facts, the substance the line leaves out, dates, page and note numbers, and dated units in the notes that no line tells. Say in the note how many lines were mended.\n')
open(f"{S}runs/{n}-sonnet.md","a").write('- Whenever you print a page, print it with its heading ("==== PDF p. N ===="), in the final check too: the session counts by it which pages were opened again (`tools/docreads/pages_opened.py`).\n')
open(f"{S}runs/{n}-sonnet.md","a").write('- The claim map (`notes/guide/reading.md`): in an entry of several sentences, name the sentence for every source, the older ones included. When you add a sentence to an entry already in the calendar, look at every source it already has and tie each to the sentence it supports; leave no row at `?`.\n')
open(f"{S}runs/{n}-sonnet.md","a").write('- The printed document\'s own row (C30, C21, `notes/guide/documents.md`): the build is to write the citation from it, so its `what` gives the kind in English, the number, the writer, the post, the recipient and the date in that guide\'s order ("Telegrams nos. 1-7 from Jean Bourdeillette, Tel Aviv, to Maurice Couve de Murville (Jan. 4, 1960)"), its `where` the archive and file as the heading or the volume gives them (never "printed by" or "cited by": the print is in `copies` and the edge), and it is `read: true`; where the volume omits a passage, say so in the row. A record a note names and does not print: its row in the same form, and in the entry it stands behind "To check:" with the note that cites it.\n- Commentary (C16): what someone did, said, felt, knew or was is told in an entry however late it is told; the gloss is for the rest, and only where it helps.\n')
print(sum(int(x[4] or 1) for x in f),'pages of documents')
print('ROWS WITHOUT A START OR A PAGE COUNT (the text is short there: add the pages by hand):',[x[:5] for x in f if not x[3] or not x[4]])
