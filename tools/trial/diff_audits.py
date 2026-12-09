"""The audit-model trial (notes/proposals/audit-model-trial.md): list where two audits of one reader's patch differ.

For a sample directory holding reader.yaml, opus-final.yaml and sonnet.yaml, write diffs.md: each op that the two
audits left differently (one has it and the other not, or both have it in different words), with the reader's
version beside, labelled A and B in an order shuffled per sample, so a judge cannot tell which model made which.
The labels' key goes to notes/trial/key.tsv, which the judge must not read.

    python3 -I tools/trial/diff_audits.py notes/trial/sample-1 [...]
"""
import os, random, sys, yaml

def key(op):
    kind = next(iter(op)); v = op[kind] or {}
    if kind == 'add':
        e = v.get('entry', {}); return (kind, e.get('id'))
    if kind == 'place-key':
        return (kind, v.get('key'))
    if kind == 'cite':
        return (kind, v.get('id'), str(v.get('item', ''))[:80], str(v.get('on', ''))[:40])
    if kind == 'add-words':
        return (kind, v.get('id'), str(v.get('after', ''))[:60])
    return (kind, v.get('id'))

def norm(op):
    kind = next(iter(op)); v = dict(op[kind] or {})
    v.pop('base', None)
    return yaml.safe_dump({kind: v}, allow_unicode=True, sort_keys=True, width=1000)

def load(path):
    d = yaml.safe_load(open(path)) or {}
    out = {}
    for op in d.get('ops', []):
        k = key(op); n = 2
        while k in out: k = k + (n,); n += 1
        out[k] = norm(op)
    return out

def block(text):
    return '```yaml\n' + text.rstrip() + '\n```\n' if text else '(none)\n'

def run(sdir, keyrows):
    r, o, s = (load(os.path.join(sdir, f)) for f in ('reader.yaml', 'opus-final.yaml', 'sonnet.yaml'))
    name = os.path.basename(sdir.rstrip('/'))
    rnd = random.Random('trial-' + name)
    a_is_opus = rnd.random() < 0.5
    A, B = (o, s) if a_is_opus else (s, o)
    keyrows.append((name, 'opus' if a_is_opus else 'sonnet', 'sonnet' if a_is_opus else 'opus'))
    keys = sorted(set(A) | set(B), key=lambda k: tuple(str(x) for x in k))
    diffs = [k for k in keys if A.get(k) != B.get(k)]
    lines = [f'# {name}: where audits A and B differ\n',
             f'{len(diffs)} differences. Each gives the reader\'s op as handed in (none: the reader had no such op), then A\'s and B\'s (none: that audit struck it or never made it). An audit may have made the same change under another id; look for it among the other differences before ruling.\n']
    for i, k in enumerate(diffs, 1):
        lines.append(f'\n## {i}. {k[0]} {k[1]}\n')
        lines.append('Reader:\n' + block(r.get(k)))
        lines.append('A:\n' + block(A.get(k)))
        lines.append('B:\n' + block(B.get(k)))
    open(os.path.join(sdir, 'diffs.md'), 'w').write(''.join(lines))
    print(name, len(diffs), 'differences')

if __name__ == '__main__':
    rows = []
    for sdir in sys.argv[1:]:
        run(sdir, rows)
    root = os.path.dirname(os.path.abspath(sys.argv[1].rstrip('/')))
    with open(os.path.join(root, 'key.tsv'), 'w') as f:
        f.write('sample\tA\tB\n' + ''.join('\t'.join(x) + '\n' for x in rows))
