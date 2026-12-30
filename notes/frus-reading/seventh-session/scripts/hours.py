import re
p='lists/cal/196707.yaml'; t=open(p).read()
b='cal.1967-07-21.'
for i,h,z in [(b+'middle-east-six-day-war-aftermath-6','23:10','America/New_York'),(b+'middle-east-six-day-war-aftermath-9','23:10','America/New_York'),(b+'korea','12:07','Asia/Seoul'),(b+'korea-10','12:07','Asia/Seoul')]:
    t,n=re.subn(r"(?m)^(  - id: "+re.escape(i)+r"\n(?:    .*\n)*?    date: '1967-07-21'\n)",lambda m:m[1]+f"    time: 1967-07-21T{h}Z\n    time_zone: {z}\n",t); print(i,n)
open(p,'w').write(t)
