"""longchg.py: entries changed against HEAD whose line is over 100 words now, with the words before."""
import subprocess,yaml,re,os
os.chdir('/home/user/bib'); w=lambda c:len(re.sub(r'\{\d+\}','',c or '').split())
for f in subprocess.run('git diff --name-only HEAD -- lists/cal',shell=True,capture_output=True,text=True).stdout.split():
    L=yaml.CSafeLoader; new={e.get('id'):e for e in yaml.load(open(f),Loader=L)['entries']}
    old={e.get('id'):e for e in yaml.load(subprocess.run(['git','show','HEAD:'+f],capture_output=True,text=True).stdout or 'entries: []',Loader=L)['entries']}
    for i,e in new.items():
        if w(e.get('c'))>100 and e['c']!=(old.get(i) or {}).get('c'): print(i,w((old.get(i) or {}).get('c')),'->',w(e['c']))
