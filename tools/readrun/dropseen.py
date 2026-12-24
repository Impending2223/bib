#!/usr/bin/env python3
"""dropseen.py inbox/witnesses/FILE.yaml...: take out of each file the rows whose id another witness file already holds
(the same work cited by two runs): `./bib check` allows an id once; the edges, which name the id, stand. Prints them."""
import re, sys
from pathlib import Path
W = Path('inbox/witnesses'); ID = re.compile(r"^- id: '?([^'\n]+)'?$", re.M)
for f in map(Path, sys.argv[1:]):
    seen = {i: p.name for p in [*W.glob('*.yaml'), *Path('sources/witnesses').glob('*.yaml')] if p.resolve() != f.resolve() for i in ID.findall(p.read_text())}
    s = f.read_text(); i = s.find('- id: '); head, rows = s[:i], re.split(r'(?m)^(?=- id: )', s[i:])
    out = []
    for r in filter(None, rows):
        k = ID.search(r)[1]
        if k in seen: print(f'{f.name}: {k} (in {seen[k]})')
        else: out.append(r); seen[k] = f.name
    f.write_text(head + ''.join(out))
