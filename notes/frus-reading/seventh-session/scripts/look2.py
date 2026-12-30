import json,sys
p='/tmp/claude-0/-home-user-bib/45667dc3-623e-5844-8511-0f1e3e77215c/tasks/%s.output'%sys.argv[1]
want=set(map(int,sys.argv[2].split(',')));H=int(sys.argv[3]);n=0;ids={}
for l in open(p):
    try:d=json.loads(l)
    except: continue
    c=(d.get('message') or {}).get('content')
    if not isinstance(c,list): continue
    for b in c:
        if b.get('type')=='tool_use':
            n+=1; ids[b['id']]=n
            if n in want: s=b['input'].get('command','');print('##',n,'...',s[-H:])
        elif b.get('type')=='tool_result' and ids.get(b['tool_use_id']) in want:
            t=b.get('content'); t=t if isinstance(t,str) else ''.join(x.get('text','') for x in t or [])
            print('->',ids[b['tool_use_id']],len(t),t[:H],'\n.....\n',t[-H//2:])
