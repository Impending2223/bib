import re,glob,sys
n=m=0
for f in sorted(glob.glob('lists/cal/196[67]*.yaml')):
    t=open(f).read(); parts=re.split(r'(?m)^(?=  - id: )',t); 
    for k,b in enumerate(parts):
        if 'Made public: FRUS 1964–68 (' not in b: continue
        b1=re.sub(r'\n\s+',' ',b); v=set(re.findall(r'\[FRUS 1964–68, ([IVXL]+(?:, pt\. \d)?), doc',b1))
        if len(v)==1: parts[k]=b.replace('Made public: FRUS 1964–68 (','Made public: FRUS 1964–68, %s ('%v.pop()); n+=1
        else: m+=1; print(b.split('\n')[0],v)
    if 'go' in sys.argv: open(f,'w').write(''.join(parts))
print('set',n,'left',m)
