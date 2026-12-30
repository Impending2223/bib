"""after a join: lost.py OURS THEIRS -> entries of either side whose id is now neither held nor an alias, and ids whose line is unlike one side's"""
import subprocess,sys,yaml,difflib,re
L=getattr(yaml,'CSafeLoader',yaml.SafeLoader)
def load(rev):
    out={};al={}
    fs=subprocess.run(['git','ls-tree','--name-only',rev,'lists/cal/'],capture_output=True,text=True).stdout.split()
    for f in fs:
        if not re.search(r'/\d{6}[^/]*\.yaml$',f): continue
        d=yaml.load(subprocess.run(['git','show',f'{rev}:{f}'],capture_output=True,text=True).stdout,L)
        for e in d.get('entries') or []:
            out[e['id']]=str(e.get('c'))
            for a in e.get('aliases') or []: al[a]=e['id']
    return out,al
now,al=load('HEAD')
base,_=load(subprocess.run(['git','merge-base',sys.argv[1],sys.argv[2]],capture_output=True,text=True).stdout.strip())
lines={}
for k,c in now.items(): lines.setdefault(c,k)
for name in sys.argv[1:]:
    side,_=load(name); n=0
    for k,c in side.items():
        if base.get(k)==c: continue
        cur=now.get(k) or now.get(al.get(k,''))
        if cur==c or c in lines: continue
        if cur is None: print(name[:20],'LOST',k,c[:120]); n+=1; continue
        r=difflib.SequenceMatcher(None,re.sub(r'\{\d+\}','',cur),re.sub(r'\{\d+\}','',c),autojunk=False).ratio()
        if r<.45: print(name[:20],'UNLIKE',k,round(r,2),'|',c[:110],'| now:',cur[:110]); n+=1
    print(name,len(side),'entries;',n,'to look at')
