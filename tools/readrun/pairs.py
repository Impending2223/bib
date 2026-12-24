"""pairs.py FILE...: every "possible duplicate" a merger's transcript (.jsonl) or saved merge output shows, each flagged entry's line above
the lines of the entries it was matched to, for the session's own reading (the queue session, Dec. 23, 2026)."""
import json, os, re, sys, glob, yaml
F = {}
for path in sys.argv[1:]:
    for l in open(path) if path.endswith('.jsonl') else [json.dumps({'message': {'content': [{'type': 'tool_result', 'content': open(path).read()}]}})]:
        m = json.loads(l).get('message', {}).get('content')
        for b in m if isinstance(m, list) else []:
            if b.get('type') != 'tool_result': continue
            t = b['content'] if isinstance(b['content'], str) else '\n'.join(x.get('text', '') for x in b['content'])
            for i, of in re.findall(r'conflict  (\S+): possible duplicate of ([^\n]+)', t):
                F.setdefault(i, []).extend(x for x in of.split(', ') if x not in F.get(i, []))
E, A = {}, {}
for f in glob.glob('lists/cal/19*.yaml'):
    for e in yaml.load(open(f), Loader=yaml.CSafeLoader)['entries']:
        E[e.get('id')] = e
        for a in e.get('aliases') or []: A[a] = e.get('id')
txt = lambda i: (lambda e: f"{e['when']} | {e['c']}" if e else 'GONE')(E.get(i) or E.get(A.get(i)))
print(len(F), 'flagged')
import collections, math
W = lambda c: set(re.findall(r"[^\W\d_]{4,}|\d[\d,.]*", re.sub(r'\{\d+\}', '', c or '').lower()))
df = collections.Counter(w for e in E.values() for w in W(e.get('c')))
wt = lambda ws: sum(math.log(len(E) / df[w]) for w in ws if df[w])
def near(i, o):                                          # the share of the shorter line's words, by rarity, that the other has
    a, b = (W((E.get(x) or E.get(A.get(x)) or {}).get('c')) for x in (i, o))
    return wt(a & b) / max(1, min(wt(a), wt(b)))
least, most = float(os.environ.get('NEAR', 0)), float(os.environ.get('BELOW', 9))    # NEAR=.15: only pairs at least so alike;
top, cut = int(os.environ.get('TOP', 99)), int(os.environ.get('CUT', 420))              # BELOW=.33: only entries whose closest pair is less alike;
F = {i: of for i, of in F.items() if max(near(i, o) for o in of) < most}               # TOP=2: the two closest; CUT: signs of each line
F = {i: k for i, of in F.items() if (k := [o for o in of if near(i, o) >= least])}
print(len(F), 'with a pair at least', least, 'alike')
for i, of in F.items():
    print(f"\n### {i[4:]}  {txt(i)[:max(cut, 300)]}")
    for o in sorted(of, key=lambda o: -near(i, o))[:top]:
        t = txt(o); print(f"  = {near(i, o):.2f} {o[4:]}  {t if len(t) < cut else t[:cut] + '…'}")
