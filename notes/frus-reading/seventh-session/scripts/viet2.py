"""viet2.py [go]: marks on known Vietnamese names in the c and n of my lists' entries, outside quotations, titles, links (rule L8)."""
import re,glob,sys,yaml
sys.path.insert(0,'tools')
from bib.claims import chash
ids=set()
for p in glob.glob('inbox/merged/2026-12-2*-frus-196[67]*.yaml'):
    ids|=set(re.findall(r'\bid: (cal\.[\w.\-]+)',open(p).read()))
F={'Pham Binh':'Phạm Bình','Pham Van Dong':'Phạm Văn Đồng','Mai Van Bo':'Mai Văn Bộ','Vo Van Sung':'Võ Văn Sung','Dang Van Sung':'Đặng Văn Sung','Le Duc Tho':'Lê Đức Thọ','Nguyen Huu Tho':'Nguyễn Hữu Thọ','Ngo Minh Loan':'Ngô Minh Loan','Hoang Xuan Lam':'Hoàng Xuân Lãm','Bui Diem':'Bùi Diễm','Tran Van Do':'Trần Văn Đỗ','Pham Xuan Chieu':'Phạm Xuân Chiểu','Vo Nguyen Giap':'Võ Nguyên Giáp','Phan Khac Suu':'Phan Khắc Sửu'}
rx=re.compile(r'(?<![\w-])('+'|'.join(F)+r')(?!\w)')
prot=re.compile(r'"[^"]*"|(?<!\*)\*[^*\n]+\*|\[[^\]]*\]\([^)]*\)|\[\[[^\]]*\]\]')
n=0
for f in sorted(glob.glob('lists/cal/196*.yaml')):
    t=open(f).read(); out=[]
    for b in re.split(r'(?m)^(?=\s*- id: )',t):
        m=re.match(r'\s*- id: (\S+)\n',b)
        if m and m[1] in ids and rx.search(b):
            def line(l):
                global n
                if not re.match(r'\s+[cn]: ',l): return l
                o='';p=0
                for z in list(prot.finditer(l))+[None]:
                    e=z.start() if z else len(l)
                    def r(k):
                        global n
                        n+=1; print(m[1],'|',l[max(0,p+k.start()-45):p+k.end()+30]); return F[k[1]]
                    o+=rx.sub(r,l[p:e])
                    if z: o+=z[0]; p=z.end()
                return o
            u='\n'.join(line(l) for l in b.split('\n'))
            if u!=b:
                b=u; mm=re.search(r'(?m)^(\s+src:\n\s+c: )(\S+)$',b)
                if mm:
                    x=yaml.load(b,Loader=yaml.CSafeLoader)[0]; b=b[:mm.start(2)]+chash(re.sub(r'\{\d+\}','',x['c']))+b[mm.end(2):]
        out.append(b)
    u=''.join(out)
    if u!=t:
        yaml.load(u,Loader=yaml.CSafeLoader)
        if sys.argv[1:]==['go']: open(f,'w').write(u)
print(n)
