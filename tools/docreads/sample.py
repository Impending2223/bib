import re,glob,random,yaml,sys
new=set(o['add'].get('entry',o['add'])['id'] for f in sys.argv[2:] for o in yaml.safe_load(open(glob.glob('/home/user/bib/inbox/merged/'+f)[0]))['ops'] if 'add' in o); E=[]
for f in glob.glob('/home/user/bib/lists/cal/19*.yaml'):
    for p in re.split(r'(?m)^(?=  - id: )',open(f).read()):
        m=re.match(r'  - id: (\S+)',p)
        if m and m[1] in new: E.append(p)
print(len(new),len(E)); random.seed(8)
for p in random.sample(E,int(sys.argv[1])): print(re.sub(r'(?s)    src:.*?(?=    tags|\Z)','',p))
