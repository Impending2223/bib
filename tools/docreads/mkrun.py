"""python3 mkrun.py NAME SRCID [FIRSTPDF LASTPDF] [LIST]: a folder with the copy's text, one file a PDF page"""
import sys,os,re
import os; S=os.environ['READS']+'/'; HERE=os.path.dirname(os.path.abspath(__file__))+'/'
name,sid=sys.argv[1:3]; d=S+'runs/'+name; os.makedirs(d,exist_ok=True)
t=open(S+'txt/'+sid+'.txt',encoding='utf8',errors='replace').read().split('\f')
if open(S+'src/'+sid,'rb').read(4)==b'%PDF':
    if not os.path.exists(d+'/book.pdf'): os.symlink(S+'src/'+sid,d+'/book.pdf')
    pages=set()
    if len(sys.argv)==5: pages=set(range(int(sys.argv[3]),int(sys.argv[4])+1))
    elif len(sys.argv)==4:
        for r in open(sys.argv[3]).read().split('\n')[1:]:
            c=r.split('\t')
            if len(c)>4 and c[3]: pages|=set(range(int(c[3]),int(c[3])+int(c[4] or 3)+1))
    with open(d+'/text.txt','w') as f:
        for i in sorted(pages): f.write(f'\n==== PDF p. {i} ====\n'+t[i-1])
    print(name,len(pages),'pages',os.path.getsize(d+'/text.txt'))
else:
    for part in t[1:]:
        n=re.search(r'==== (.*?) =',part)[1].split('/')[-1]; x=re.sub(r'[ \t]*\n(\s*\n)+','\n\n',part); x=re.sub(r'(?m)^[ \t]+','',x)
        if len(x)>1500: open(d+'/'+n.replace('.html','.txt'),'w').write(x)
    print(name,os.listdir(d))
