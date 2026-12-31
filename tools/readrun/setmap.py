"""setmap.py ID...: gives each entry's claim map (`src.c`) the hash of its line as it now stands. Run it only on an entry whose `rows:`
have been read beside the changed line and tell, unit by unit, what each source supports; the rows are not touched. (`rehash.py` lists the stale maps.)"""
import glob, os, re, sys, yaml
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from bib import claims
from bib.cuts import strip
L = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)
want = set(sys.argv[1:])
for f in sorted(glob.glob('lists/cal/*.yaml')):
    s = open(f).read(); hit = [i for i in want if f'  - id: {i}\n' in s]
    if not hit: continue
    for e in yaml.load(s, Loader=L)['entries']:
        if e['id'] not in hit: continue
        want.discard(e['id']); units = set(re.findall(r'\{(\d+)\}', e['c'])) or {'1'}
        used = set(u for r in e['src'].get('rows') or [] for u in re.findall(r'\b\d+\b', r.rsplit(': ', 1)[-1]) if ': ' in r)
        if used - units: print(e['id'], 'rows name units the line has not:', sorted(used - units)); continue
        a = s.index(f"  - id: {e['id']}\n"); m = re.compile(r"\n      c: '?\w+'?\n").search(s, a)
        s = s[:m.start()] + f"\n      c: '{claims.chash(strip(e['c'])[0])}'\n" + s[m.end():]; print(e['id'], 'set')
    open(f, 'w').write(s)
if want: print('not found:', sorted(want))
