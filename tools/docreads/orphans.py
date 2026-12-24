import yaml,glob,collections,re,sys
from concurrent.futures import ProcessPoolExecutor
def load(f):
    o=[]
    def walk(x):
        if isinstance(x,dict):
            if str(x.get('id','')).startswith('cal.') and 'date' in x: o.append(x); 
            for v in x.values(): walk(v)
        elif isinstance(x,list):
            for v in x: walk(v)
    walk(yaml.load(open(f),Loader=yaml.CSafeLoader)); return o
if __name__=='__main__':
    E=[e for l in ProcessPoolExecutor(8).map(load,sorted(glob.glob('/home/user/bib/lists/cal/19[67]*.yaml'))) for e in l]
    parents={e.get('part_of') for e in E}; G=collections.defaultdict(list)
    for e in E:
        n=str(e.get('n',''))
        m=re.match(r"\s*\[\[w\.(aapd-\d+|ddf-\d+)\]\],? (?:(I+), )?no\. (\d+)",n)
        if m: G[(m[1],m[2] or '',int(m[3]),e['date'])].append(e)
    tot=0; vol=collections.Counter()
    for k,l in sorted(G.items()):
        free=[e for e in l if not e.get('part_of') and e['id'] not in parents]
        par=[e for e in l if e['id'] in parents]
        if len(free)>=2:
            tot+=1; vol[k[0]]+=1
            print('##',*k,'free',len(free),'of',len(l),'parents',[p['id'] for p in par])
            if '-v' in sys.argv:
                for e in free: print('    ',e['id'],e.get('follows'),str(e.get('c'))[:130].replace('\n',' '))
    print(tot,vol)
