# samplep.py N SEED PATCH...: N of the entries these merged patches added, as they stand in the tree
import re,sys,random,yaml,glob
n,seed=int(sys.argv[1]),int(sys.argv[2]);ids=[]
for p in sys.argv[3:]: ids+=re.findall(r"(?m)^\s+id: ['\"]?(cal\.\d[^\s'\"]+)",open(p).read())
ids=sorted(set(ids));W={}
for f in glob.glob('/home/user/bib/lists/cal/*.yaml'):
    for b in re.split(r"(?m)^  - (?=id: )",open(f).read())[1:]:
        W[re.match(r"id: ['\"]?([^\s'\"]+)",b).group(1)]=b
have=[i for i in ids if i in W];print(len(ids),'ids;',len(have),'in the tree; not:',[i for i in ids if i not in W][:10])
random.seed(seed)
for k in random.sample(have,min(n,len(have))):
    e=yaml.safe_load('- '+W[k].replace('\n    ','\n  '))[0]
    print('\n##',k,'|',e.get('thread'),e.get('also'),e.get('place'),e.get('time'),'\n',str(e.get('c'))[:900],'\n N:',e.get('n','')[:300])
