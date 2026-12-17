"""Rows for notes/proposals/drive-reading-plan.tsv for the files the Drive inventories list and the plan does not.

    python3 -I tools/notes/drive_plan_rows.py [--write]

Reads notes/drive-inventory-2026-12-01.tsv and notes/drive-inventory.tsv, keeps each file whose Drive id is in no row
of the plan, groups the files into rows, and appends the rows to the plan (without --write it only prints the counts).
Run twice, it adds nothing the second time: a file already in a row is skipped.

STYLE
 1. One row a work (a card, volumes and copies together); one row a periodical issue (CQ Weekly, FBIS, CIA bulletin);
    one row a newspaper day folder; one row a group of archive documents (the inventory's own group label).
 2. Pages are not counted (the inventories were made from the listing). They are estimated from the bytes, by the
    median bytes a page of the plan's counted rows of the same kind, and `pages_basis` says so. A file the inventory
    calls a second copy adds no pages. FBIS ZIPs and CIA bulletins get no pages and no readers.
 3. Readers: pages / 70 rounded up for a book, pages / 150 for a work read by date (batches P1, P2, S2, F1, K1, and
    documents), a fraction for a periodical issue. tier, order, reader_first and reader_last are left empty: they
    are positions in a batch's sequence, which the owner's approval of each batch fixes.
 4. rating: 'not read' where no calendar entry or note cites the card; else 'cited (not yet rated)'.
 5. The rows go at the end of the file, in the order of the inventories.
"""
import csv, glob, math, re, statistics, sys, os, collections
import yaml

csv.field_size_limit(10 ** 9)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
N = ROOT + '/notes/'
PLAN = N + 'proposals/drive-reading-plan.tsv'
CJK = re.compile(r'[\u4e00-\u9fff]')


def read(f):
    return list(csv.DictReader(open(f, encoding='utf-8'), delimiter='\t'))


plan_f = open(PLAN, encoding='utf-8').read()
plan = list(csv.DictReader(plan_f.splitlines(True), delimiter='\t'))
header = list(plan[0].keys())
have = set()
plan_cards = {}
plan_titles = set()
for r in plan:
    plan_titles.add(r['title'])
    if r['card']:
        plan_cards.setdefault(r['card'], r['title'])
    for f in r['files_name_id_bytes'].split('; '):
        p = f.split('|')
        if len(p) >= 3:
            have.add(p[-2])

batch_name = {}
for r in plan:
    if r['proposed_batch'] and r['batch_name']:
        batch_name.setdefault(r['proposed_batch'], r['batch_name'])
batch_name.update({
    'S1': 'Southeast Asia outside Vietnam (proposed Dec. 1)',
    'S2': 'Wilson Center documents, second set (proposed Dec. 8)',
    'P2': 'Daily translations and bulletins, read by date (proposed Dec. 17)',
    'A9': 'The Soviet bloc outside the USSR, Czechoslovakia and East Germany (proposed Dec. 17)',
})


def ratio(rs):
    x = [int(r['bytes']) / int(r['pages']) for r in rs if r['pages'].isdigit() and int(r['pages']) > 0
         and r['pages_basis'] == 'counted' and r['bytes'].isdigit()]
    return statistics.median(x)


works1 = [r for r in plan if r['kind'] == 'work' and r['n_files'] == '1']
BPP_BOOK = ratio([r for r in works1 if not CJK.search(r['files_name_id_bytes'])])
BPP_CJK = ratio([r for r in works1 if CJK.search(r['files_name_id_bytes'])])
BPP_CQ = ratio([r for r in plan if r['title'].startswith('CQ Weekly')])
BPP_DOC = 11600  # the plan's Russian archive row: 1,444,010 bytes, 124 pages

cards = {}
for f in glob.glob(ROOT + '/works/*.yaml'):
    d = yaml.safe_load(open(f, encoding='utf-8'))
    for c in d['cards']:
        cards[c['id']] = c
cites = collections.Counter()
for f in glob.glob(ROOT + '/lists/**/*.yaml', recursive=True):
    for m in set(re.findall(r'\[\[(w\.[a-z0-9.\-]+)\]\]', open(f, encoding='utf-8').read())):
        cites[m] += 1

inv = read(N + 'drive-inventory-2026-12-01.tsv') + read(N + 'drive-inventory.tsv')
seen = set()
rows = []
for r in inv:
    if r['drive_id'] in have or r['drive_id'] in seen:
        continue
    seen.add(r['drive_id'])
    rows.append(r)

DUP = re.compile(r'a second copy of the held|the same file as the held|second upload')


def clean(s):
    return re.sub(r'[\t\r\n|]', ' ', s)


def fmt_file(r):
    n = clean(r['name'])
    return '%s|%s|%s' % (n[:90], r['drive_id'], r['bytes'])


def key(r):
    wc = re.sub(r' \((new|periodical.*)\)$', '', r['work_or_card'])
    nm = r['name']
    if wc.startswith('w.cq-weekly') or wc.startswith('CQ Weekly'):
        m = re.search(r'CQ Weekly (\d{4}-\d\d-\d\d)', nm + ' ' + wc)
        return ('cq', 'CQ Weekly ' + m.group(1) if m else nm[:40])
    if wc.startswith('(newspaper page'):
        return ('nyt', r['folder'].split('/')[-1].strip())
    if wc.startswith('NYT 1960'):
        return ('nyt', wc)
    if wc.startswith('Central Intelligence Bulletin'):
        return ('cia', wc)
    if wc.startswith('FBIS'):
        return ('fbis', wc)
    if wc.startswith('(recorded'):
        return ('one', r['drive_id'])
    if wc.startswith('w.'):
        return ('card', wc)
    return ('group', wc)


groups = collections.OrderedDict()
for r in rows:
    groups.setdefault(key(r), []).append(r)


def mode(xs):
    xs = [x for x in xs if x]
    return collections.Counter(xs).most_common(1)[0][0] if xs else ''


def normbatch(b):
    b = re.sub(r' \(.*\)$', '', b.strip())
    return b if re.match(r'^[A-Z]\d$', b) else ''


out = []
for (kind, k), fs in groups.items():
    row = dict.fromkeys(header, '')
    nbytes = sum(int(f['bytes']) for f in fs)
    dups = [f for f in fs if DUP.search(f['note'])]
    real = [f for f in fs if f not in dups]
    rbytes = sum(int(f['bytes']) for f in real)
    batch = mode([normbatch(f['batch']) for f in fs])
    qi = mode([f['queue_item'] for f in fs])
    types = sorted({f['type'].upper().replace('+', '/') for f in fs})
    added = sorted({f['inventoried'] if f.get('inventoried') else 'Dec. 1' for f in fs})
    if any(f.get('inventoried') == '2026-12-17' for f in fs) and not all(f.get('inventoried') == '2026-12-17' for f in fs):
        pass
    src = 'the inventory of Dec. 2 (notes/proposals/drive-additions-2026-12-01.md)' if not fs[0].get('inventoried') else \
        ('the inventory of Dec. 17 (notes/proposals/drive-additions-2026-12-17.md)' if fs[0]['inventoried'] in ('2026-12-17', '2026-12-09') else
         'the inventory of Dec. 8 (notes/proposals/drive-additions.md)')
    pages = ''
    basis = ''
    kindname = 'work'
    year = ''
    if kind == 'card':
        c = cards.get(k)
        if c:
            row['title'] = c.get('title', '')
            row['author'] = '; '.join(c.get('author') or [])
            year = str(c.get('year') or '')
            row['card'] = k
            row['card_match'] = 'sure'
        else:
            row['title'] = clean(fs[0]['name'])[:120]
            row['card_match'] = 'none'
        bpp = BPP_CJK if CJK.search(fs[0]['name']) else BPP_BOOK
        pages = max(1, round(rbytes / bpp)) if real else 0
        basis = 'estimated from bytes (%d bytes a page, the median of the plan\'s counted rows)' % bpp
        if dups:
            basis += '; %d copy of a held file counted once' % len(dups)
        n = cites.get(k, 0)
        row['rating'] = 'not read' if not n else 'cited (not yet rated)'
        if n:
            row['what_was_read'] = '%d files of the lists cite the card; pins not counted' % n
        if k in plan_cards:
            row['revision'] = 'More files of a work the plan already rows (%s); fold into that row when the batch is made.' % plan_cards[k][:60]
    elif kind == 'cq':
        row['title'] = k
        year = k[10:14]
        kindname = 'periodical issue'
        pages = max(1, round(rbytes / BPP_CQ))
        basis = 'estimated from bytes (%d bytes a page, the median of the plan\'s counted CQ issues)' % BPP_CQ
        row['rating'] = 'not read'
        row['card_match'] = ''
        batch = batch or 'U3'
        if k in plan_titles:
            row['revision'] = 'A second file of the same date (a supplement or a copy); the plan already has a row for this date.'
    elif kind == 'nyt':
        row['title'] = '%s (day folder, %d pages as images)' % (k, len(fs))
        m = re.search(r'(\d{4})-\d\d-\d\d', k)
        year = m.group(1) if m else ''
        kindname = 'newspaper day folder'
        pages = len(fs)
        basis = 'counted (one image a page)'
        row['rating'] = 'not read'
        batch = ''
        if any(t.startswith(k) for t in plan_titles):
            row['revision'] = 'More page images of a day the plan already rows (added after its count); read with that day.'
    elif kind == 'cia':
        row['title'] = k
        year = k[-10:-6]
        kindname = 'periodical issue'
        basis = 'not counted (a PDF of the bulletin; no pages taken from the listing)'
        row['rating'] = 'not read'
    elif kind == 'fbis':
        row['title'] = k
        m = re.search(r'(\d{4})-\d\d-\d\d', k)
        year = m.group(1) if m else ''
        kindname = 'periodical issue'
        basis = 'not counted (a ZIP of page texts: 46 to 962 page files a ZIP, by the check of Dec. 17)'
        row['rating'] = 'not read'
    elif kind == 'group':
        row['title'] = k
        pages = max(len(real), round(rbytes / BPP_DOC)) if real else 0
        basis = 'estimated from bytes (%d bytes a page, the plan\'s Russian archive row)' % BPP_DOC
        row['rating'] = 'not read'
        row['what_was_read'] = ''
    else:  # one
        f = fs[0]
        row['title'] = clean(f['name'])[:120]
        pages = max(1, round(rbytes / BPP_BOOK))
        basis = 'estimated from bytes (%d bytes a page)' % BPP_BOOK
        row['rating'] = 'not read'
        row['revision'] = 'Recorded by Drive id in a note, not in the plan; check the note before it is read.'
    by_date = batch in ('P1', 'P2', 'S2', 'F1', 'K1') or kind in ('cq', 'group') or \
        bool(re.search(r'documents|wenjian|huibian|ziliao|dokument', (row['title'] + row['card']).lower()))
    row['kind'] = kindname
    row['n_files'] = str(len(fs))
    row['formats'] = '/'.join(types)
    row['files_name_id_bytes'] = '; '.join(fmt_file(f) for f in fs)
    row['bytes'] = str(nbytes)
    row['pages'] = str(pages)
    row['pages_basis'] = basis
    if pages == '' or pages == 0:
        row['pages'] = ''
    if row['pages']:
        row['pages_whole'] = row['pages']
        if kindname in ('periodical issue', 'newspaper day folder'):
            row['readers'] = '%.3f' % (int(row['pages']) / 150)
        else:
            row['readers'] = str(math.ceil(int(row['pages']) / (150 if by_date else 70)))
    row['proposed_batch'] = batch
    row['batch_name'] = batch_name.get(batch, '')
    row['queue_item'] = qi if len(qi) < 200 else qi[:200]
    row['new_since_nov25'] = 'yes'
    row['evidence_files'] = src.split('(')[1].rstrip(')')
    row['year'] = year
    row['order_year'] = year
    row['year_basis'] = 'card' if kind == 'card' and k in cards else 'inventory'
    if not row['revision']:
        row['revision'] = 'New: from ' + src + '. No page was counted; the pages are an estimate from the bytes.'
    elif 'New' not in row['revision']:
        row['revision'] += ' From ' + src + '.'
    out.append(row)

print(len(rows), 'files not in the plan;', len(out), 'rows;', collections.Counter(g[0] for g in groups))
if '--write' in sys.argv:
    with open(PLAN, 'a', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=header, delimiter='\t', lineterminator='\n')
        for row in out:
            w.writerow(row)
    print('written', len(out))
