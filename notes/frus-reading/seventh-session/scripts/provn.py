import re
f='/home/user/bib/lists/cal/196603.yaml';t=open(f).read()
blocks=[]
for k in ('','-2','-3','-4'):
    o='cal.1966-03.vietnam-macv'+k; n='cal.1966-03-14.vietnam-macv'+k
    a=t.index('  - id: '+o+'\n'); m=re.compile(r'\n  - id: ').search(t,a+5); b=m.start()+1 if m else len(t)
    x=t[a:b]; t=t[:a]+t[b:]
    x=x.replace('id: '+o+'\n','id: '+n+'\n    aliases: ['+o+']\n',1)
    x=x.replace("    when: Mar.\n","    when: Mar. 14\n")
    x,c=re.subn(r"    date: '?1966-03'?\n","    date: '1966-03-14'\n",x); assert c==1
    x=x.replace(' See [[cal.1966-03.vietnam-macv]]; [[cal.1966-03-14.vietnam]]; [[cal.1966-03-14.vietnam]].',' See [[cal.1966-03-14.vietnam]].')
    assert 'cal.1966-03.vietnam-macv]]' not in x
    blocks.append(x.rstrip('\n')+'\n')
i=t.index('  - id: cal.1966-03-14.vietnam\n'); e=t.index('\n  - id: ',i)+1
sep='' if t[e-2]!='\n' else '\n'
t=t[:e]+''.join(b+sep for b in blocks)+t[e:]
open(f,'w').write(t)
