"""splitlong.py SPEC.yaml: split over-long calendar lines into parts (C8) as a reader has chosen them.

The spec is a list: {id, parts: [[unit numbers], ...], sub: {unit: [old, new]}}. Units are claims.units() of the line,
from 1. Which sentences go and how a part is to stand alone are read and written in the spec; this only moves the words,
their cuts, claim rows, cites and name tags, and gives each part "See [[parent]]". Run once on a spec."""
import copy, re, sys, yaml
sys.path.insert(0, __file__.rsplit('/', 2)[0])
from bib import claims, cuts, store

FIELDS = ('when', 'date', 'at', 'time', 'time_range', 'time_band', 'time_zone', 'range_basis', 'place', 'thread', 'also')
S = store.Series()
taken = set(S.index())


def fold(s):
    return re.sub(r"['’]", '', store.fold(s)).lower()


def join(seq):
    """seq: [(original unit index, text)] -> the units' texts, mended where neighbours were parted."""
    out = []
    for k, (i, t) in enumerate(seq):
        nxt = seq[k + 1][0] if k + 1 < len(seq) else None
        if t.endswith(';') and nxt != i + 1:
            t = t[:-1] + '.'
        if (not out or out[-1].endswith(('.', '."', '?', '?"'))) and t[:1].islower():
            t = t[0].upper() + t[1:]
        out.append(t)
    return out


def line(texts, marks):
    """texts and [(last position, number)] -> (plain line, cuts)."""
    c, ends = '', []
    for t in texts:
        c += (' ' if c else '') + t
        ends.append(len(c))
    return c, [[ends[k], str(n)] for k, n in marks]


def new_id(e):
    base = f"cal.{e['date']}.{e['thread']}"
    i, x = 2, base
    while x in taken:
        x, i = f'{base}-{i}', i + 1
    taken.add(x)
    return x


def drop_item(n, it):
    for a, b in ((it + '; ', ''), ('; ' + it, ''), (it + '. ', ''), (it + '.', '')):
        if a in n:
            return n.replace(a, b, 1).strip()
    print('  ?? item not removed:', it[:60])
    return n


def names_in(text):
    return fold(text)


def split(spec):
    lst, sec, e = S.get(spec['id'])
    c = e['c']
    us = claims.units(c)
    subs = {int(k): v for k, v in (spec.get('sub') or {}).items()}
    text = list(us)
    for k, pairs in subs.items():
        old, new = pairs
        assert old in text[k - 1], (e['id'], k, old, text[k - 1])
        text[k - 1] = text[k - 1].replace(old, new, 1)
    res = claims.resolve(e)
    rows = []                                        # (row key, unit set or None, item)
    for r, kind, key, pin, note, u, item in res:
        us_set = None if u == "?" or any(x not in claims.LETTERS for x in u) else {claims.LETTERS.index(x) for x in u}
        rows.append((r, r.rsplit(': ', 1)[0], us_set, item))
    moved = [[k - 1 for k in g] for g in spec['parts']]
    gone = {k for g in moved for k in g}
    keep = [k for k in range(len(us)) if k not in gone]
    assert keep
    parent_note = e.get('n') or ''
    _, others = claims.note_parts(parent_note)
    made = [s for s in others if s.startswith('Made public:')]
    named = []
    for s in others:
        if s.startswith('Names: '):
            named = [x.strip() for x in s[7:].rstrip('.').split(',')]
    parent_id = e.get('part_of') or e['id']
    old_tags = list(e.get('tags') or [])
    have_src = bool(e.get('src'))
    parts = []
    for g in moved:
        texts = join([(k, text[k]) for k in g])
        sig = [tuple(j for j, (_, _, u, _) in enumerate(rows) if u is not None and k in u) for k in g]
        marks, num = [], 0
        for p in range(len(g)):
            if p + 1 == len(g) or sig[p] != sig[p + 1]:
                num += 1
                marks.append((p, num))
        if num == 1:
            marks = []
        pc, pcuts = line(texts, marks)
        mine, prow = [], []
        for _, key, u, item in rows:
            if u is None or not (u & set(g)) or item is None:
                continue
            if item not in mine and item in parent_note:
                mine.append(item)
            covered = [n for p, n in marks if any(g[q] in u for q in range(
                max([m + 1 for m, x in marks if x < n], default=0), p + 1))]
            spec_ = 'all' if not marks or u >= set(g) else ', '.join(map(str, covered))
            row = f'{key}: {spec_}'
            if row not in prow:
                prow.append(row)
        if not mine:
            print('  ?? no cite for part of', e['id'], texts[0][:60])
        note = '; '.join(mine) + ('.' if mine and not mine[-1].endswith('.') else '')
        for s in made:
            note += ' ' + s
        note += f" See [[{e['id']}]]."
        ft = names_in(pc)
        nm = [x for x in named if fold(x.split()[-1]) in ft]
        if nm:
            note += ' Names: ' + ', '.join(nm) + '.'
        new = {}
        new['when'] = e['when']
        for f in FIELDS:
            if f in e:
                new[f] = copy.deepcopy(e[f])
        new['id'] = new_id(e)
        new['part_of'] = parent_id
        new['c'] = pc
        if pcuts:
            new['cuts'] = pcuts
        new['n'] = note.strip()
        if have_src and prow:
            new['src'] = {'c': claims.chash(pc), 'rows': prow}
        tags = [t for t in old_tags if t.startswith(('ok:', 'vis:')) or
                (t.startswith('name:') and fold(t[5:].split('-')[0]) in ft)]
        if tags:
            new['tags'] = tags
        parts.append({'id': new['id'], **{k: v for k, v in new.items() if k != 'id'}})

    # the parent
    texts = join([(k, text[k]) for k in keep])
    old_cuts = sorted(e.get('cuts') or [])
    marks, live = [], set()
    if old_cuts:
        ends = cuts.unit_ends(c)
        lo = 0
        for place, num in old_cuts:
            hi = ends.index(place)
            inside = [p for p, k in enumerate(keep) if lo <= k <= hi]
            if inside:
                marks.append((inside[-1], num))
                live.add(str(num))
            lo = hi + 1
    pc, pcuts = line(texts, marks)
    n = parent_note
    used = [item for _, _, u, item in rows if item and (u is None or u & set(keep))]
    for _, _, u, item in rows:
        if item and u is not None and not (u & set(keep)) and item not in used and item in n:
            n = drop_item(n, item)
    ft, gt = names_in(pc), names_in(' '.join(p['c'] for p in parts))
    lost = [x for x in named if fold(x.split()[-1]) not in ft and fold(x.split()[-1]) in gt]
    for s in others:
        if s.startswith('Names: ') and lost:
            left = [x for x in named if x not in lost]
            n = n.replace(s, 'Names: ' + ', '.join(left) + '.' if left else '').replace('  ', ' ').strip()
    if e.get('src'):
        newrows = []
        for r, key, u, item in rows:
            if u is not None and not (u & set(keep)):
                continue
            spec_ = r.rsplit(': ', 1)[1]
            if re.fullmatch(r'[\d, -]+', spec_) and old_cuts:
                nums = [x for x in re.split(r', *', spec_) if x in live or '-' in x]
                spec_ = ', '.join(nums) or '?'
            newrows.append(f'{key}: {spec_}')
        e['src'] = {'c': claims.chash(pc), 'rows': newrows}
    e['c'] = pc
    if pcuts:
        e['cuts'] = pcuts
    else:
        e.pop('cuts', None)
    e.pop('cut_from', None)
    e['n'] = n
    if old_tags:
        e['tags'] = [t for t in old_tags if not (t.startswith('name:') and fold(t[5:].split('-')[0]) not in ft
                                                and fold(t[5:].split('-')[0]) in gt)]
    at = sec.entries.index(e) + 1
    while at < len(sec.entries) and sec.entries[at].get('part_of') == e['id']:
        at += 1
    sec.entries[at:at] = parts
    S.save_section(sec)
    S.invalidate()
    w = lambda x: len(x.split())
    print(e['id'], w(pc), '+', ' '.join(f"{p['id'][4:]}:{w(p['c'])}" for p in parts))


for spec in yaml.safe_load(open(sys.argv[1])):
    split(spec)
