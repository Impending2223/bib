p='lists/cal/196708.yaml'; t=open(p).read(); i=t.index('  - id: cal.1967-08-04.vietnam\n'); j=t.index('\n  - id: ',i+5); b=t[i:j]
assert b.count('Names: Johnson, McNamara.')==1 and b.count('name:johnson-lyndon-b, name:mcnamara')==1, b
b=b.replace('Names: Johnson, McNamara.','Names: Johnson, Lisagor, McNamara.').replace('name:johnson-lyndon-b, name:mcnamara','name:johnson-lyndon-b, name:peter-lisagor, name:mcnamara')
open(p,'w').write(t[:i]+b+t[j:]); print('ok')
