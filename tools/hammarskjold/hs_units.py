"""STYLE: lists the entries of lists/cal/ that cite the Hammarskjold papers at weburn.kb.se and that the
small-readings-y patches (inbox/merged/*small-readings-y*.yaml and inbox/2026-12-10-small-readings-y18.yaml) added or
changed, for the held Hammarskjold pass. Reads only; it changes no data and writes only what you name.

    python3 -I tools/hammarskjold/hs_units.py                 summary: pinned pages by KB file, then the units
    python3 -I tools/hammarskjold/hs_units.py --tsv OUT.tsv   also write one row for each entry
    python3 -I tools/hammarskjold/hs_units.py --json OUT.json also write the units, with their entry ids
    --rev REV                                             read lists/cal/ as of this git revision (default HEAD)
    --root DIR                                            another tree (the test's)

1. An entry is listed if its text holds a link to weburn.kb.se/handskrifter/BOX/ID,FILE.pdf, or the words
   "Hammarskjöld papers" or "tuomioja-letter". Of these, the ones a Y patch names in an `id:` field are the Y entries.
2. Pinned pages: a link's `#page=N`, and the "file p. N", "file pp. N-M" of the link's text or of the parenthesis after
   it (a span over 39 pages is not counted). A KB file is written BOX/FILE, as in 552/7000048.
3. An entry's home file is the file with most pinned pages for it (else the first of its links), ties to the lower box
   and file, box 559 last.
4. The units (UNITS): boxes 552-554; box 555 files 1-14, 15-22, 23-31, 32-39, 40-53; box 559 but files 4 and 5; 559/4
   pp. 1-105 and pp. 106 on (an entry goes to the first if its lowest page in the file is 105 or less); 559/5.
5. Words are counted in `c` by whitespace; "over" is the entries with more than 100.

The figures of Dec. 17, 2026: 1,369 entries; tests in tools/hammarskjold/hs_units_test.py.
"""
import argparse
import collections
import glob
import json
import re
import subprocess

import yaml

ROOT = '/home/user/bib'
KB = re.compile(r'weburn\.kb\.se/handskrifter/(\d+)/(\d+),(\d+)\.pdf(?:#page=(\d+))?')
LINK = re.compile(r'\[([^\]]*)\]\((https://weburn\.kb\.se/handskrifter/(\d+)/\d+,(\d+)\.pdf)(?:#page=(\d+))?\)'
                  r'(\s*\(([^)]*)\))?')
NUM = re.compile(r'(\d+)(?:\s*[–-]\s*(\d+))?')

# (name, test on box and the two last digits of the file)
UNITS = [
    ('A boxes 552-554', lambda b, n: b in (552, 553, 554)),
    ('B 555/1-14', lambda b, n: b == 555 and n <= 14),
    ('C 555/15-22', lambda b, n: b == 555 and 15 <= n <= 22),
    ('D 555/23-31', lambda b, n: b == 555 and 23 <= n <= 31),
    ('E 555/32-39', lambda b, n: b == 555 and 32 <= n <= 39),
    ('E2 555/40-53', lambda b, n: b == 555 and 40 <= n <= 53),
    ('F 559/1-3,6-15', lambda b, n: b == 559 and n not in (4, 5)),
]


def git(root, *args):
    return subprocess.run(['git', '-C', root] + list(args), capture_output=True, text=True).stdout


def file_key(f):
    b, n = f.split('/')
    return (int(b) if b != '559' else 999, int(n))


def pages_of(s):
    m = re.search(r'file pp?\.\s*([\d,–\- and]+)', s)
    res = set()
    if m:
        for a, b in NUM.findall(m.group(1)):
            a = int(a)
            b = int(b) if b else a
            if b < a:
                b = a
            if b - a < 40:
                res.update(range(a, b + 1))
    return res


def y_patches(root):
    """id -> the set of Y patches that name it."""
    yp = collections.defaultdict(set)

    def walk(o, name):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == 'id' and isinstance(v, str) and v.startswith('cal.'):
                    yp[v].add(name)
                walk(v, name)
        elif isinstance(o, list):
            for x in o:
                walk(x, name)
    files = sorted(glob.glob(root + '/inbox/merged/*small-readings-y*.yaml'))
    files += glob.glob(root + '/inbox/2026-12-10-small-readings-y18.yaml')
    for f in files:
        d = yaml.safe_load(open(f))
        walk(d.get('ops'), f.split('/')[-1][:-5])
    return yp


def cal_entries(root, rev='HEAD'):
    for f in git(root, 'ls-tree', '--name-only', rev, 'lists/cal/').split():
        if not re.search(r'/\d{6}\.yaml$', f):
            continue
        d = yaml.safe_load(git(root, 'show', rev + ':' + f))
        items = (d.get('entries') or d.get('items') or []) if isinstance(d, dict) else d
        for e in items or []:
            if isinstance(e, dict) and 'id' in e:
                yield f, e


def scan(root=ROOT, rev='HEAD'):
    """The entries citing the papers: {id: dict(file, date, cw, files, y, pages)}; pages is a set of (file, page)."""
    yp = y_patches(root)
    res = {}
    for f, e in cal_entries(root, rev):
        s = json.dumps(e, ensure_ascii=False)
        hits = KB.findall(s)
        if not hits and not ('Hammarskjöld papers' in s or 'tuomioja-letter' in s):
            continue
        pinned = set()
        txt = ' '.join(str(e.get(k, '')) for k in ('c', 'n', 'src', 'primary')) + ' ' + s
        for m in LINK.finditer(txt):
            key = f'{m.group(3)}/{m.group(4)}'
            pg = set()
            if m.group(5):
                pg.add(int(m.group(5)))
            pg |= pages_of(m.group(1))
            if m.group(7):
                pg |= pages_of(m.group(7))
            pinned.update((key, p) for p in pg)
        res[e['id']] = dict(id=e['id'], file=f, date=str(e.get('date')), cw=len(str(e.get('c', '')).split()),
                            files=sorted(set(f'{b}/{x}' for b, _, x, _ in hits)), pages=pinned,
                            y=sorted(yp.get(e['id'], [])))
    return res


def home_file(x):
    c = collections.Counter(f for f, p in x['pages']) or collections.Counter(x['files'])
    return sorted(c.items(), key=lambda kv: (-kv[1], file_key(kv[0])))[0][0] if c else 'none'


def units(ents):
    """The units over the Y entries of ents: a list of dicts name, files, pages, n, over, words, dates, ids."""
    r = {i: x for i, x in ents.items() if x['y']}
    home = {i: home_file(x) for i, x in r.items()}
    filepages = collections.defaultdict(set)
    for x in r.values():
        for f, p in x['pages']:
            filepages[f].add(p)
    files = sorted(filepages, key=file_key)
    groups = [(name, [f for f in files if t(int(f.split('/')[0]), int(f.split('/')[1][-2:]))])
              for name, t in UNITS]
    groups += [('G 559/4 pp. 4-105', []), ('H 559/4 pp. 106-211', []), ('I 559/5', [])]
    out = []
    for name, fs in groups:
        k = name[0]
        if k in 'GH':
            lo, hi = (0, 105) if k == 'G' else (106, 999)
            pages = {('559/7000004', p) for p in filepages['559/7000004'] if lo <= p <= hi}
            ids = [i for i in r if home[i] == '559/7000004' and
                   (min(p for f, p in r[i]['pages'] if f == '559/7000004') <= 105) == (k == 'G')]
        else:
            if k == 'I':
                fs = ['559/7000005'] if '559/7000005' in filepages else []
            pages = {(f, p) for f in fs for p in filepages[f]}
            ids = [i for i in r if home[i] in (fs if k != 'I' else ['559/7000005'])]
        xs = [r[i] for i in ids]
        d = sorted(x['date'] for x in xs)
        out.append(dict(name=name, files=['559/7000004'] if k in 'GH' else fs, pages=len(pages), n=len(xs),
                        over=sum(x['cw'] > 100 for x in xs), words=sum(x['cw'] for x in xs),
                        dates=(d[0], d[-1]) if d else None,
                        ids=sorted(ids, key=lambda i: (r[i]['date'], i))))
    return out, r, home


def write_tsv(path, out, r, home):
    with open(path, 'w') as fh:
        fh.write('unit\tid\tdate\thome_file\tc_words\tpinned_pages\n')
        for o in out:
            for i in o['ids']:
                pp = ';'.join(f'{f}:{p}' for f, p in sorted(set(r[i]['pages'])))
                fh.write(f"{o['name']}\t{i}\t{r[i]['date']}\t{home[i]}\t{r[i]['cw']}\t{pp}\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rev', default='HEAD')
    ap.add_argument('--root', default=ROOT)
    ap.add_argument('--tsv')
    ap.add_argument('--json')
    a = ap.parse_args()
    ents = scan(a.root, a.rev)
    out, r, home = units(ents)
    byfile = collections.defaultdict(set)
    for x in ents.values():
        for f, p in x['pages']:
            byfile[f].add(p)
    print(len(ents), 'entries cite the papers;', len(r), 'are Y entries;', sum(x['cw'] > 100 for x in r.values()),
          'over 100 words; pinned pages', sum(len(v) for v in byfile.values()))
    for o in out:
        print(o['name'], 'pp', o['pages'], 'entries', o['n'], '>100', o['over'], 'cwords', o['words'], o['dates'])
    print(sum(o['n'] for o in out), 'unassigned', [i for i in r if home[i] == 'none'])
    if a.tsv:
        write_tsv(a.tsv, out, r, home)
    if a.json:
        json.dump(out, open(a.json, 'w'), ensure_ascii=False)


if __name__ == '__main__':
    main()
