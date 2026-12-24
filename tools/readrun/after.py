"""after.py RUN [n]: after a merge: the run's added entries found, over 100 words, n sampled."""
import yaml,glob,re,random,sys
run=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 5; ids=set()
for f in glob.glob(f'inbox/merged/*{run}*.yaml'):
    for o in yaml.safe_load(open(f))['ops']:
        if 'add' in o: ids.add(o['add']['entry']['id'])
E={}
for f in glob.glob('lists/cal/*.yaml'):
    s=open(f).read()
    if any(i in s for i in ids):
        for e in yaml.load(s,Loader=yaml.CSafeLoader)['entries']:
            if e.get('id') in ids: E[e['id']]=e
print(len(ids),'ids',len(E),'found; over 100:',[(i,len(re.sub(r'\{\d+\}','',e['c']).split())) for i,e in E.items() if len(re.sub(r'\{\d+\}','',e['c']).split())>100])
print('outside:',[i for i,e in E.items() if not('1960'<=e['date'][:10]<='1970-01-19')])
for i in random.sample(sorted(E),min(n,len(E))): print('\n',i,E[i].get('time'),E[i]['c'],'\n  N:',E[i]['n'][:300])
