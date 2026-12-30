import re
p='lists/cal/196708.yaml'; t=open(p).read(); t2,n=re.subn(r'\s+Names: none\.?(?=[\'"\s])','',t); print('names none',n)
a="LBJ Library (cited by [[w.berman-lyndon-johnsons-war]], 55 n.2). See [[cal.1967-07-12.vietnam-force-levels]]. Names: Johnson, McNamara.'\n    tags: [name:johnson-lyndon-b, "
b=a.replace('Johnson, McNamara.','Johnson, Lisagor, McNamara.').replace('tags: [','tags: [name:peter-lisagor, ')
print('lisagor',t2.count(a)); t2=t2.replace(a,b); open(p,'w').write(t2)
p='lists/cal/196707.yaml'; t=open(p).read(); a='villages near Latrun, which the army depopulated'; print('latrun',t.count(a)); open(p,'w').write(t.replace(a,'villages near Latrun, which the Israeli army depopulated'))
