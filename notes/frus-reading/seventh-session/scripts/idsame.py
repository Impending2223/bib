"""idsame.py REF [REV]: after a join, every calendar id of REF (origin/main) must tell the same event on REV (default: the working tree):
printed: ids gone (aliases counted as present), and ids whose date or line differ much, REF's line above ours, for the session to read."""
import difflib, re, subprocess, sys, yaml, glob
from concurrent.futures import ProcessPoolExecutor
def load(t):
    return {e['id']: (str(e.get('date')), e.get('c') or '', tuple(e.get('aliases') or ())) for e in yaml.load(t, Loader=yaml.CSafeLoader).get('entries', ()) if e.get('id')}
def one(a):
    ref, f = a
    try: return load(open(f).read() if ref is None else subprocess.run(['git', 'show', f'{ref}:{f}'], capture_output=True, text=True, check=True).stdout)
    except (subprocess.CalledProcessError, FileNotFoundError, TypeError): return {}
def tree(ref):
    fs = glob.glob('lists/cal/*.yaml') if ref is None else [x for x in subprocess.run(['git', 'ls-tree', '-r', '--name-only', ref, 'lists/cal/'], capture_output=True, text=True).stdout.split() if x.endswith('.yaml')]
    d = {}
    with ProcessPoolExecutor() as p:
        for r in p.map(one, [(ref, f) for f in fs]): d.update(r)
    return d
if __name__ == '__main__':
    A, B = tree(sys.argv[1]), tree(sys.argv[2] if len(sys.argv) > 2 else None)
    al = {a for v in B.values() for a in v[2]}
    gone = [i for i in A if i not in B and i not in al]
    w = lambda s: re.findall(r"\w{4,}", s.lower())
    far = []
    for i, (d, c, _) in A.items():
        if i not in B or (B[i][0] == d and B[i][1] == c): continue
        x, y = set(w(c)), set(w(B[i][1])); r = len(x & y) / max(1, min(len(x), len(y)))
        if r < .6 or B[i][0] != d: far.append((r, i))
    print(len(A), 'ids;', len(gone), 'gone;', sum(A[i][:2] != B[i][:2] for i in A if i in B), 'lines or dates changed;', len(far), 'to read')
    for i in gone: print('GONE', i, A[i][1][:120])
    for r, i in sorted(far): print(f'\n{r:.2f} {i} {A[i][0]} | {B[i][0]}\n  ref : {A[i][1][:200]}\n  ours: {B[i][1][:200]}')
