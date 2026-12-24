"""deadedges.py BYWORK: take out edges to x. ids that no witness file (folded or in the inbox) holds"""
import re,sys,glob
R='/home/user/bib/'; have=set()
for f in glob.glob(R+'sources/witnesses/*.yaml')+glob.glob(R+'inbox/witnesses/*.yaml'): have|=set(re.findall(r'(?m)^- id: (\S+)',open(f).read()))
f=R+'sources/witnesses/by-work/'+sys.argv[1]; t=open(f).read(); ps=re.split(r'(?m)^(?=- )',t); out=[]
for p in ps:
    m=re.search(r'(?m)^  of: (x\.\S+)',p)
    if m and m[1] not in have: print('out',m[1]); continue
    out.append(p)
open(f,'w').write(''.join(out))
