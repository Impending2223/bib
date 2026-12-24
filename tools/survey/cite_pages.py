"""The document number of a cite against its page, for AAPD 1962 and DDF 1962: python3 tools/survey/cite_pages.py [FILE...]"""
import csv,re,glob,sys
B='/home/user/bib/'
def tab(f):
    r=[x for x in csv.reader(open(f),delimiter='\t',quoting=csv.QUOTE_NONE)][1:]
    return {int(x[0]):int(x[2]) for x in r if x and x[0].isdigit()}
import os
A={}
for f in glob.glob(B+'notes/aapd-reading/1962*.tsv'): A.update(tab(f))
D={}
for v in '12':
    d={}
    for f in glob.glob(B+f'notes/ddf-reading/1962-{v}*.tsv'): d.update(tab(f))
    D['I'*int(v)]=d
def ok(t,n,p):
    if n not in t: return None
    nx=[t[k] for k in sorted(t) if k>n]
    return t[n]<=p<=(nx[0] if nx else 9999)
files=sys.argv[1:] or glob.glob(B+'lists/cal/196*.yaml')
bad=0;seen=0
for f in files:
    s=open(f).read(); 
    for m in re.finditer(r"\[\[w\.(akten-zur-auswartigen-politik|ddf-1962)\]\],(?: (I+),)? no\. (\d+), (\d+)",s):
        t=A if m[1][0]=='a' else D.get(m[2])
        if t is None: continue
        r=ok(t,int(m[3]),int(m[4])); seen+=1
        if r is False:
            i=s.rfind('id: ',0,m.start()); bad+=1; print(s[i+4:s.index('\n',i)],m[0], 'should be no.',[k for k in sorted(t) if t[k]<=int(m[4])][-1:])
print(seen,'cites',bad,'off',len(A),len(D['I']),len(D['II']))
