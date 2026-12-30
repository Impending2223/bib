import json,sys,glob
for a in sys.argv[1:]:
    seen={}
    for l in open(glob.glob(f'/tmp/claude-0/-home-user-bib/45667dc3-623e-5844-8511-0f1e3e77215c/tasks/{a}.output')[0]):
        try: m=json.loads(l).get('message') or {}
        except Exception: continue
        if isinstance(m,dict) and m.get('usage'): seen[m.get('id')]=(m['usage'],m.get('model'))
    t=[sum((u.get(k) or 0) for u,_ in seen.values()) for k in('input_tokens','cache_creation_input_tokens','cache_read_input_tokens','output_tokens')]
    print(a,set(x for _,x in seen.values()),t,'$%.2f'%((t[0]*3+t[1]*6+t[2]*.3+t[3]*15)/1e6))
