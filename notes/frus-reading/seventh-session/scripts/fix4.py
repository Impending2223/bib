import re,yaml,json,glob,sys
P={}
for k,v in {'baghdad':'cal.1967-04-06.iraq-2 cal.1967-04-06.iraq-3 cal.1967-04-06.iraq-4 cal.1967-04-06.iraq-5','athens':'cal.1967-04-07.greece cal.1967-04-08.greece-7 cal.1967-04-08.greece-8 cal.1967-04-08.greece-9','saigon':'cal.1967-04-08.vietnam-elections cal.1967-04-08.vietnam-elections-2 cal.1967-04-08.vietnam-elections-6','rawalpindi':'cal.1967-04-07.pakistan cal.1967-04-07.pakistan-2','new-delhi':'cal.1967-04-11.india','tehran':'cal.1967-04-11.iran-2','jidda':' '.join('cal.1967-04-11.middle-east-yemen'+x for x in ['','-2','-3','-4','-5','-6','-7','-8','-9'])}.items():
    for i in v.split(): P[i]=k
ids=set()
for l in ('04-2','04-4'): ids|=set(re.findall(r'\bid: (cal\.[\w.\-]+)',open(f'inbox/merged/2026-12-23-frus-1967-{l}-sonnet.yaml').read()))
rx=re.compile(r"(FRUS 19\d\d–\d\d, [XVI]+, (?:pt\. \d, )?doc\. )\[(\d+)\]\((https://history\.state\.gov/[^)]+)\)(?! ?,? ?\[\d+\]|,? and \[)")
n=c=0
for f in glob.glob('lists/cal/196[5-9]*.yaml'):
    t=o=open(f).read(); out=[]
    for b in re.split(r'(?m)^(?=\s*- id: )',t):
        m=re.match(r'\s*- id: (\S+)\n',b)
        if m:
            i=m.group(1)
            if i in P and not re.search(r'(?m)^\s*place:',b):
                b=re.sub(r"(?m)^(\s*)(date: .*\n)",lambda z:z.group(1)+z.group(2)+z.group(1)+'place: '+P[i]+'\n',b,count=1); n+=1
            if i in ids: b,k=rx.subn(r"[\1\2](\3)",b); c+=k; b=re.sub(r"(?m)^(\s*n: )(\[.*)$",lambda z:z.group(1)+"'"+z.group(2).replace("'","''")+"'",b)
        out.append(b)
    t=''.join(out)
    if t!=o:
        A=[];B=[]
        yaml.load(t,Loader=yaml.CSafeLoader); open(f,'w').write(t); print(f)
print('places',n,'cites',c)
