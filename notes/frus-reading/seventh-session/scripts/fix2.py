import re
p='lists/cal/196703.yaml'; t=open(p).read()
i=t.index("- id: cal.1967-03-02.white-house\n"); j=t.index("\n  - id:",i); b=t[i:j]
k=t.index("The eighth and last of the Congressional receptions"); r=re.findall(r"- id: (\S+)",t[:k])[-1]
n=b.replace("(n.1, the President''s Daily Diary).","(n.1, by the President''s Daily Diary, \"March 2–6\"). Check: the day he left, for he is in Washington through the evening of Mar. 2 ([[%s]])."%r)
assert n!=b; open(p,'w').write(t[:i]+n+t[j:]); print(n)
