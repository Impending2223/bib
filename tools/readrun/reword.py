"""reword.py EDITS.yaml: words of standing calendar entries changed by the session: a list of `id: ID`, `at: c|n|...`, `old`, `new`; `old` stands once in the
entry's text as the YAML reads it. The `src` hash is made anew where `c` changes; a line whose old hash was already stale is said."""
import glob, os, re, sys, yaml
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from bib import claims
from bib.cuts import strip
H = lambda c: claims.chash(strip(c)[0])
where = {}
for f in glob.glob('lists/cal/*.yaml'):
    for i in re.findall(r'(?m)^  - id: (\S+)', open(f).read()): where[i] = f
for d in yaml.safe_load(open(sys.argv[1])):
    i, k = d['id'], d.get('at', 'c')
    if i not in where: sys.exit(i + ': no such entry')
    s = open(where[i]).read(); a = s.index(f'  - id: {i}\n'); m = re.compile(r'\n(?=  - id: |\S)').search(s, a); b = m.end() if m else len(s)
    e = s[a:b]; o = yaml.safe_load(e)[0]
    line = re.search(rf'(?m)^    {k}: .*\n', e)[0]
    if o[k].count(d['old']) != 1: sys.exit(f"{i}: {o[k].count(d['old'])} times: {d['old']}")
    v = o[k].replace(d['old'], d['new']); e = e.replace(line, f"    {k}: '" + v.replace("'", "''") + "'\n")
    if k == 'c' and o.get('src'):
        if o['src']['c'] != H(o['c']): print(i, 'hash was stale')
        e = e.replace('c: ' + str(o['src']['c']), 'c: ' + H(v))
    assert yaml.safe_load(e)[0][k] == v
    open(where[i], 'w').write(s[:a] + e + s[b:]); print(i, k)
