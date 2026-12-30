import json,sys
p='/tmp/claude-0/-home-user-bib/45667dc3-623e-5844-8511-0f1e3e77215c/tasks/%s.output'%sys.argv[1]
n=0
for l in open(p):
    try:d=json.loads(l)
    except: continue
    c=(d.get('message') or {}).get('content')
    if not isinstance(c,list): continue
    for b in c:
        if b.get('type')=='tool_use':
            n+=1; print(n,b['name'],json.dumps(b['input'])[:int(sys.argv[2])].replace('\\n',' ; '))
        elif b.get('type')=='tool_result':
            t=b.get('content'); t=t if isinstance(t,str) else ''.join(x.get('text','') for x in t or [])
            print('   ->',len(t), 'TRUNC' if 'truncated' in t[:3000] or 'Output too large' in t or 'persisted' in t[:400] else '')
        elif b.get('type')=='text' and d['message'].get('role')=='assistant': print('  TEXT',b['text'][:200])
