p='lists/cal/196605.yaml';t=open(p).read()
a=" The line follows doc. 149''s text. Check: the given name of General Thắng."
print(t.count(a));t=t.replace(a,"");open(p,'w').write(t)
