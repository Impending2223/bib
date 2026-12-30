import re,subprocess,sys,yaml,glob
sys.path.insert(0,'tools')
from bib.claims import chash
Y=lambda s:"'"+s.replace("'","''")+"'"
def path(i): 
    m=re.match(r'cal\.(\d{4})-(\d\d)',i); return [f for f in glob.glob(f'lists/cal/{m[1]}{m[2]}*.yaml') if f'- id: {i}\n' in open(f).read()][0]
def ent(i): return next(e for e in yaml.load(open(path(i)),Loader=yaml.CSafeLoader)['entries'] if e['id']==i)
def edit(i,fn,rows=()):
    f=path(i); s=open(f).read(); a=s.index(f'  - id: {i}\n'); m=re.compile(r'(?m)^  - id: |^\S').search(s,a+5); b=m.start() if m else len(s)
    x=s[a:b]; e=yaml.load(x,Loader=yaml.CSafeLoader)[0]; new=fn(dict(e))
    for k in('c','n'):
        if new.get(k)!=e.get(k):
            mm=re.search(rf'(?m)^    {k}: .*\n(?:      .*\n)*',x); assert mm,(i,k); x=x[:mm.start()]+f'    {k}: {Y(new[k])}\n'+x[mm.end():]
    if 'src' in e:
        for r in rows:
            mm=list(re.finditer(r"(?m)^        - .*\n",x[x.index('    src:'):]));o=x.index('    src:'); end=o
            for q in mm:
                if q.start()+o==end or end==o: pass
            k=re.search(r"(?m)^      rows:\n((?:        - .*\n(?:          .*\n)*)+)",x); x=x[:k.end()]+f"        - {Y(r)}\n"+x[k.end():]
        x=re.sub(r'(?m)^      c: [0-9a-f\']+$',lambda z:'      c: '+(h if not re.fullmatch(r'\d+(e\d+)?',h:=chash(new['c'])) else "'"+h+"'"),x,count=1)
    s=s[:a]+x+s[b:]; yaml.load(x,Loader=yaml.CSafeLoader); open(f,'w').write(s); print('ok',i)
def rep(*prs):
    def g(e):
        for k,a,b in prs:
            assert e[k].count(a)==1,(e['id'],a[:60],e[k].count(a)); e[k]=e[k].replace(a,b)
        return e
    return g
def res(i,t='ours'): print(subprocess.run(['./bib','resolve',i,'--take',t],capture_output=True,text=True).stdout.strip().split('\n')[-1])
F='https://history.state.gov/historicaldocuments/'
for i in ['cal.1961-05-27.vietnam','cal.1961-07-11.foreign-aid','cal.1961-10-09.laos-2','cal.1965-09-09.european-community','cal.1965-10-01.india-and-china','cal.1966-03-11.india-and-china','cal.1967-04-21.europe-and-the-alliance','cal.1967-11-22.middle-east']: res(i)
D=lambda v,p,d:f'[FRUS 1964–68, {v}, doc. {d}]({F}frus1964-68v{p}/d{d})'
def pre(t): 
    def g(e): e['n']=t+' '+e['n']; return e
    return g
edit('cal.1961-05-27.vietnam',pre(D('XXXIII','33',117)+' (n.6, the letter, there dated May 29).'),[F+'frus1964-68v33/d117: 1'])
edit('cal.1961-07-11.foreign-aid',rep(('c','asks that the OEEC Council','agrees to ask the OEEC Council to have its'),) if 'asks that the OEEC Council' in ent('cal.1961-07-11.foreign-aid')['c'] else (lambda e:e))
print(ent('cal.1961-07-11.foreign-aid')['c'][280:480]); print(ent('cal.1961-07-11.foreign-aid')['n'][-160:])
edit('cal.1961-10-09.laos-2',rep(('c','he refuses a written','Harriman recalls his words of Sept. 12 and asks how he means to formalize them; Pushkin refuses a written')))
print(ent('cal.1965-09-09.european-community')['c'][:300]); print(ent('cal.1965-09-09.european-community')['n'])
edit('cal.1965-10-01.india-and-china',lambda e:{**e,'n':D('XXVI','26',229)+" (Green's account, Feb. 17, 1967). "+e['n']+' Check: Green, Feb. 17, 1967, says the movement aimed at seven generals and killed five, Nasution and Suharto escaping.'})
edit('cal.1966-03-11.india-and-china',lambda e:{**e,'n':D('XXVI','26',229)+" (Green's account, Feb. 17, 1967). "+e['n']+" Doc. 202 (para. 4) gives the army's concern as reported."},[F+'frus1964-68v26/d229: 4'])
edit('cal.1967-04-21.europe-and-the-alliance',rep(('n','(the April coup). ','(the April coup). '+D('XVI','16',275)+' (the swearing-in under a civilian head). '+D('XVI','16',276)+" (the arrests; Kollias). "),('n',' Made public:'," The time is the first day's: the seizure in the night, the King talking with the Defense Attaché at 0415 (FRUS 1964–68, XVI, doc. 273, para. 1). Made public:")))
edit('cal.1967-11-22.middle-east',pre(D('XXXIII','33',417)+' (Resolution 242).'))
edit('cal.1966-02-02.europe-and-the-alliance',rep(('c','they hold France will likely retreat','they hold there is a good chance France will retreat')))
edit('cal.1966-02-02.india-and-china-food-5',rep(('c','World Food Program, raising the U.S. half share if others raise theirs,','World Food Program, where he could even raise the U.S. half share if others raise theirs,')))
edit('cal.1966-03-11.cambodia',rep(('c','"Lets','"Let\'s')))
