p='lists/cal/196705.yaml';t=open(p).read()
a="""  - id: cal.1967-05-15.middle-east-six-day-war
    when: May 15
    date: '1967-05-15'
    place: washington
    thread: middle-east-six-day-war
    also: [egypt]
"""
assert t.count(a)==1
t=t.replace(a,a+"    follows:\n      - cal.1967-05-15.egypt-2\n")
b="Check: the day of the two''s words; who the two are. Names: Eshkol."
assert t.count(b)==1
t=t.replace(b,"Check: the day of the two''s words. Names: Eshkol.")
open(p,'w').write(t)
