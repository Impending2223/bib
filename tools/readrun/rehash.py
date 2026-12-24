"""rehash.py: claim maps (`src.c`) whose hash was made of the line with its {n} marks left in (an agent's hand) get the hash the checks
make, of the line without them; the map itself is untouched. Then the maps truly stale here and not on origin/main are listed, to map again."""
import glob, os, re, subprocess, sys, yaml
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from bib import claims
from bib.cuts import strip
L = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)
H = lambda e: claims.chash(strip(e['c'])[0])
def ents(t):
    d = yaml.load(t, Loader=L); return d if isinstance(d, list) else d.get('entries', [])
stale = lambda e: isinstance(e.get('src'), dict) and e['src'].get('c') and str(e['src']['c']) != H(e)
n = 0
for f in sorted(glob.glob('lists/cal/*.yaml')):
    s = t = open(f).read(); left = []
    for e in ents(t):
        if not e.get('c') or not stale(e): continue
        old = str(e['src']['c'])
        if old != claims.chash(e['c']): left.append(e['id']); continue
        a = s.index(f"  - id: {e['id']}\n"); m = re.compile(r"\n      c: '?" + old + r"'?\n").search(s, a)
        s = s[:m.start()] + f"\n      c: '{H(e)}'\n" + s[m.end():]; n += 1
    if s != t: open(f, 'w').write(s)
    if left:
        r = subprocess.run(['git', 'show', 'origin/main:' + f], capture_output=True, text=True).stdout
        was = {e['id'] for e in ents(r) if e.get('c') and stale(e)} if r else set()
        for i in left:
            if i not in was: print('stale here, not on main:', i)
print(n, 'hashes made anew')
