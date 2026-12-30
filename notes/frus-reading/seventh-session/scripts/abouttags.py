# keep about.py's new a: tags only on entries origin/main (40a2e127d) does not hold; others get back HEAD's a: tags
import re,subprocess,glob,sys,yaml
go=len(sys.argv)>1
G=lambda r,f:subprocess.run(['git','show',f'{r}:{f}'],capture_output=True,text=True).stdout
T=re.compile(r'(?m)^    tags:.*\n(?:      .*\n)*'); I=re.compile(r'^  - id: (\S+)')
def blocks(s): return re.split(r'(?m)^(?=  - id: )',s)
def tags(b):
    m=T.search(b); return yaml.load(m[0],Loader=yaml.CSafeLoader)['tags'] or [] if m else []
main=set(re.findall(r'(?m)^[^:]*:  - id: (\S+)',subprocess.run(['git','grep','-E','^  - id: ','40a2e127d','--','lists/cal'],capture_output=True,text=True).stdout.replace('40a2e127d:','')))
print(len(main),'ids of main'); n=k=0; odd=[]
for f in sorted(glob.glob('lists/cal/1*.yaml')):
    s=open(f).read(); h=G('HEAD',f)
    if s==h: continue
    H={I.match(b)[1]:b for b in blocks(h) if I.match(b)}; out=[]
    for b in blocks(s):
        m=I.match(b)
        if m and m[1] in H and m[1] in main and b!=H[m[1]]:
            i=m[1]; new=tags(b); old=tags(H[i])
            want=[t for t in new if not t.startswith('a:')]+[t for t in old if t.startswith('a:')]
            if set(new)!=set(want):
                x=T.search(b)
                if T.sub('',b)==T.sub('',H[i]) and [t for t in new if t[:2]!='a:']==[t for t in old if t[:2]!='a:']: out.append(H[i]); n+=1; continue
                if x is None: print('no tags now',i); out.append(b); continue
                if set(want)==set(old): want=old
                ot=T.search(H[i]); line=(ot[0] if want==old and ot else f"    tags: [{', '.join(want)}]\n" if want else '')
                b=b[:x.start()]+line+b[x.end():]; n+=1
                if b!=H[i]: odd.append(i)
        elif m and m[1] in H and b!=H[m[1]]: k+=1
        out.append(b)
    t=''.join(out)
    if go and t!=s: yaml.load(t,Loader=yaml.CSafeLoader); open(f,'w').write(t)
print('put back',n,'| of mine still changed',k,'| put back but still differ from HEAD',len(odd),odd[:12])
