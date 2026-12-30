import re,yaml,glob,sys
E={}
def walk(x):
    if isinstance(x,dict):
        if 'id' in x and 'c' in x: E[x['id']]=x
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
for f in glob.glob('lists/cal/196[1-9]*.yaml'): walk(yaml.load(open(f),Loader=yaml.CSafeLoader))
for p in sys.argv[2:]:
    ids=[i for i in dict.fromkeys(re.findall(r'\bid: (cal\.[\w.\-]+)',open(p).read())) if i in E]
    np=[i for i in ids if not E[i].get('place')]
    cf=[i for i in ids if re.search(r'FRUS 19\d\d–\d\d, [XVI]+, (?:pt\. \d, )?docs?\. \[\d+\]',E[i].get('n') or '')]
    print(p.split('/')[-1],len(ids),'no place',len(np),'odd cite',len(cf))
    if sys.argv[1]=='v':
        for i in np: print(i,'|',E[i]['c'][:130],'|',(E[i].get('n') or '')[90:260])
