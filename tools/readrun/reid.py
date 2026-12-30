"""reid.py [--write] TREE PATCH...: new entries whose id bears another date than their `date:` get the id their date calls for,
the next number free in the calendar, the ledger and every patch of TREE's inbox; every link to them in TREE's patches,
witness files, notes and ledger follows. Run before the patches are brought in: an id already merged is never changed."""
import glob, re, sys, yaml
a = [x for x in sys.argv[1:] if x != '--write']; write = '--write' in sys.argv
tree, patches = a[0].rstrip('/') + '/', a[1:]
files = [f for g in ('inbox/2*.yaml', 'inbox/witnesses/2*.yaml', 'notes/book-checks/*-sonnet.md', 'inbox/new-entries.tsv') for f in glob.glob(tree + g)]
used = set()
for f in glob.glob('/home/user/bib/lists/cal/*.yaml') + files:
    used |= set(re.findall(r'\bcal\.[0-9-]+\.[a-z0-9-]+', open(f).read()))
merged = set()
for f in glob.glob('/home/user/bib/lists/cal/*.yaml'):
    merged |= set(re.findall(r'^- id: (\S+)', open(f).read(), re.M))
ren = {}
for p in patches:
    for op in yaml.safe_load(open(p))['ops']:
        if 'add' not in op: continue
        e = op['add'].get('entry') or op['add']; i, date = e['id'], str(e.get('date'))
        old, slug = re.match(r'cal\.([0-9-]+)\.(.+)$', i).groups()
        if old == date or i in merged: continue
        slug = e.get('thread') or re.sub(r'-\d+$', '', slug); n, new = 1, f'cal.{date}.{slug}'
        while new in used: n += 1; new = f'cal.{date}.{slug}-{n}'
        used.add(new); ren[i] = new
for k, v in ren.items(): print(k, '->', v)
if write and ren:
    rx = re.compile(r'\b(' + '|'.join(sorted(map(re.escape, ren), key=len, reverse=True)) + r')(?![\w-])')
    for f in files:
        t = open(f).read(); u = rx.sub(lambda m: ren[m[1]], t)
        if f.endswith('.tsv'):  # the ledger's first column is the entry's date
            u = ''.join(l if (c := l.split('\t')) and (len(c) < 3 or c[2] not in ren.values()) else '\t'.join([c[2].split('.')[1]] + c[1:]) for l in u.splitlines(True))
        if u != t: open(f, 'w').write(u)
