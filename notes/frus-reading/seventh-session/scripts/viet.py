import re,glob,sys,yaml
ids=set()
for p in glob.glob('inbox/merged/2026-12-2*-frus-196[67]*sonnet*.yaml')+glob.glob('inbox/merged/2026-12-2*-frus-*check-1966*.yaml'):
    ids|=set(re.findall(r'\bid: (cal\.[\w.\-]+)',open(p).read()))
M={'Ky':'Kỳ','Thieu':'Thiệu'}
prot=re.compile(r'Remarks[^\[]*Prime Minister Ky, |Following the Meeting in Guam[^\[]*|"[^"]*"|(?<!\*)\*[^*\n]+\*|\]\([^)]*\)|\[\[[^\]]*\]\]')
rx=re.compile(r'(?<![\w-])(Ky|Thieu)(?![\w])')
n=0;show=[]
sys.path.insert(0,'tools')
from bib.claims import chash
F={'Nguyen Cao Kỳ':'Nguyễn Cao Kỳ','Nguyen Van Thiệu':'Nguyễn Văn Thiệu','Bui Diem':'Bùi Diễm','Tran Van Do':'Trần Văn Đỗ'}
def fix(s,i):
    global n
    out=[];pos=0
    for m in list(prot.finditer(s))+[None]:
        e=m.start() if m else len(s)
        def r(z):
            global n
            n+=1; show.append((i,s[pos:e][max(0,z.start()-45):z.end()+25])); return M[z.group(1)]
        out.append(rx.sub(r,s[pos:e]))
        if m: out.append(m.group(0)); pos=m.end()
    s=''.join(out)
    for a,b in F.items(): s=s.replace(a,b)
    return s
for f in sorted(glob.glob('lists/cal/196*.yaml')):
    t=open(f).read(); out=[]
    for b in re.split(r'(?m)^(?=\s*- id: )',t):
        m=re.match(r'\s*- id: (\S+)\n',b)
        if m and m.group(1) in ids and rx.search(b):
            b='\n'.join(fix(l,m.group(1)) if re.match(r'\s+[cn]: ',l) else l for l in b.split('\n'))
            mm=re.search(r'(?m)^(\s+src:\n\s+c: )([0-9a-f]+|\S+)$',b)
            if mm:
                x=yaml.load(b,Loader=yaml.CSafeLoader)[0]; b=b[:mm.start(2)]+chash(re.sub(r"\{\d+\}","",x["c"]))+b[mm.end(2):]; print('rehash',x['id'],mm.group(2),chash(re.sub(r"\{\d+\}","",x["c"])))
        out.append(b)
    u=''.join(out)
    if u!=t:
        yaml.load(u,Loader=yaml.CSafeLoader)
        if sys.argv[1]=='go': open(f,'w').write(u)
        print(f)
print(n)
for a,b in show:
    if sys.argv[1]!='go': print(a,'|',b.replace('\n',' '))
