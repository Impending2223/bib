"""dedupwit.py WITNESSFILE: take out rows whose id a folded witness file already holds"""
import re,glob,sys
R='/home/user/bib/'; have=set()
for f in glob.glob(R+'sources/witnesses/*.yaml'): have|=set(re.findall(r'(?m)^- id: (\S+)',open(f).read()))
f=sys.argv[1]; ps=re.split(r'(?m)^(?=- id: )',open(f).read()); out=[]
for p in ps:
    m=re.match(r'- id: (\S+)',p)
    if m and m[1] in have: print('dup',m[1]); continue
    out.append(p)
open(f,'w').write(''.join(out)); print(len(out)-1,'rows left')
