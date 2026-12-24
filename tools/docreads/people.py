"""people.py NAME: the new rows of both trees, against tags in use (another order, or same surname)"""
import sys,subprocess,re
import os; S=os.environ['READS']+'/'; HERE=os.path.dirname(os.path.abspath(__file__))+'/'; n=sys.argv[1]
tags=set(open(S+'tags.txt').read().split()); by={}
for t in tags:
    by.setdefault(frozenset(t.split('-')),[]).append(t)
old=set(re.findall(r'(?m)^([a-z0-9-]+):',open('/home/user/bib/sources/people.yaml').read()))
R={}
for w in('sonnet','haiku'):
    d=subprocess.run(['git','-C',f'{S}readers/{n}-{w}','diff','sources/people.yaml'],capture_output=True,text=True).stdout
    R[w]={l[1:].split(':')[0]:l[1:] for l in d.split('\n') if re.match(r'\+[a-z]',l)}
for w in R:
    for k in R[w]:
        s=set(k.split('-')); hit=[t for t in tags|old if t!=k and len(t.split('-'))>1 and (set(t.split('-'))==s or (len(s)>1 and s<set(t.split('-'))) or (len(set(t.split('-')))>1 and set(t.split('-'))<s))]
        if hit or k in old: print(w,k,'->',hit[:5],'KEY IN USE' if k in old else '')
o=R['haiku']; print('ONLY HAIKU:',[o[k] for k in o if k not in R['sonnet']])
