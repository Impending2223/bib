import re
p='lists/cal/196707.yaml'; t=open(p).read(); print(t.count('the the ')); print([t[m.start()-60:m.end()+40] for m in re.finditer('the the ',t)]); open(p,'w').write(t.replace('the the ','the '))
p='lists/cal/196706.yaml'; t=open(p).read(); a=" Check: the day of Johnson''s approval, noted by Jim Jones on Rostow''s message."; print(t.count(a)); open(p,'w').write(t.replace(a," Jim Jones noted the approval on Rostow''s message."))
