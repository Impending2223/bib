# what ./bib check refuses about parts, and conflict blocks; seconds instead of minutes
import re,glob
P={};F={};D={};C=0
for f in glob.glob('/home/user/bib/lists/cal/196[1-9]*.yaml'):
    for b in re.split(r"(?m)^  - (?=id: )",open(f).read())[1:]:
        i=re.match(r"id: ['\"]?([^\s'\"]+)",b).group(1)
        m=re.search(r"(?m)^    date: ['\"]?([0-9-]+)",b); D[i]=m.group(1) if m else None
        m=re.search(r"(?m)^    part_of: ['\"]?([^\s'\"]+)",b)
        if m: P[i]=m.group(1)
        m=re.search(r"(?m)^    follows:((?: .*)?(?:\n      - .*)*)",b)
        if m: F[i]=re.findall(r"cal\.[^\s,'\"\]]+",m.group(1))
        C+='\n    conflict:' in b
for i,p in P.items():
    bad=[x for x in F.get(i,[]) if P.get(x)!=p]
    if bad: print(i,'part of',p,'follows',bad)
    if p not in D: print(i,'part of',p,'(no such id)')
    elif D[p]!=D[i]: print(i,D[i],'part of',p,D[p],'(another date)')
    if p in P: print(i,'part of a part',p)
print(len(P),'parts; conflict blocks',C)
