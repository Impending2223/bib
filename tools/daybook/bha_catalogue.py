#!/usr/bin/env python3
"""Catalogue of the Banned Historical Archives, one row per book.

The archive keeps one small config file (.ts) per book.  The Hugging Face copy is out of date: the
real configs are the `config` branch of the GitHub repos banned-historical-archives/banned-historical-archivesN
(N = 0..30).  The script has two steps; it reads downloaded files as data and never runs them.

  python3 -I tools/daybook/bha_catalogue.py fetch DIR
      git-clones the 31 `config` branches (configs only, no scans) into DIR/gh/aN, and, for Song Yongyi's
      databases (archives9, CCRD/0..3), reads each document's title and date from the Hugging Face copy into
      DIR/ccrd/docsK.jsonl (K = 0 Cultural Revolution, 1 anti-rightist, 2 Great Leap Forward and famine,
      3 campaigns of the 1950s).  The document text is read and dropped, not kept.
  python3 -I tools/daybook/bha_catalogue.py build DIR [OUT.tsv]
      writes the catalogue (default notes/archives/bha-catalogue-2026-12-02.tsv) and, beside it,
      bha-ccrd-by-year-2026-12-02.tsv: the databases' documents by year.

Article dates: a config article has `dates`, a list of {year, month, day}; a range has two.  A date with no month or
day counts as the first of the month or year; a month or day outside its range counts as missing.  The span is
Jan. 1, 1960 to Jan. 20, 1970, taken on an article's first date.  Books of type `db` carry no article list in their
config (the database holds the articles); the four Song Yongyi databases are counted from their document files.

Card matching: titles and authors on works/*.yaml, compared as toneless pinyin (so simplified and traditional
characters and the cards' romanization meet).  Exact match of the title with a card's title or script is a match;
one title inside the other (the shorter at least 14 letters, or at least 10 and three fifths of the longer) is marked "?".  Parenthetical groups (volume, year, printing) are left out of the comparison; a title and card that both name years which do not overlap are different volumes; a title with a year range matching a card without one, or the reverse, is marked "?".
"""
import sys, os, re, json, glob, time, subprocess, collections, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HF = 'banned-historical-archives/banned-historical-archives'
CCRD_NAMES = {'0': 'GPCRv3', '1': 'CCRD-fanyou', '2': 'CCRD-dayuejin', '3': 'CCRD-shzygz'}
SPAN = ((1960, 1, 1), (1970, 1, 20))


# ---------------------------------------------------------------- fetch
def fetch(d):
    os.makedirs(d + '/gh', exist_ok=True)
    os.makedirs(d + '/ccrd', exist_ok=True)

    def clone(n):
        dst = f'{d}/gh/a{n}'
        if not os.path.isdir(dst):
            subprocess.run(['git', '-c', 'core.hooksPath=/dev/null', 'clone', '-q', '--depth', '1',
                            '--single-branch', '-b', 'config',
                            f'https://github.com/banned-historical-archives/banned-historical-archives{n}', dst],
                           check=False)
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(clone, range(31)))
    base = f'https://huggingface.co/api/datasets/{HF}/tree/main/'
    raw = f'https://huggingface.co/datasets/{HF}/resolve/main/'
    for k in CCRD_NAMES:
        url = base + f'banned-historical-archives.github.io/raw/archives9/CCRD/{k}?recursive=true&limit=1000'
        files = []
        while url:
            r = urllib.request.urlopen(url)
            files += [x['path'] for x in json.load(r) if x['type'] == 'file' and x['path'].endswith('.json')]
            m = re.search(r'<([^>]+)>;\s*rel="next"', r.headers.get('Link') or '')
            url = m.group(1) if m else None

        path = f'{d}/ccrd/docs{k}.jsonl'
        done = {}
        if os.path.exists(path):
            for line in open(path, encoding='utf8'):
                r = json.loads(line)
                if 'err' not in r:
                    done[r['p']] = r
        todo = [p for p in files if p.split('/CCRD/')[1] not in done]

        def one(p):
            err = ''
            for i in range(8):
                try:
                    j = json.loads(urllib.request.urlopen(raw + urllib.parse.quote(p), timeout=60).read())
                    return {'p': p.split('/CCRD/')[1], 'title': j.get('title'), 'date': j.get('date')}
                except Exception as e:
                    err = str(e)
                    time.sleep(2 * (i + 1))
            return {'p': p, 'err': err}
        with ThreadPoolExecutor(8) as ex:
            res = list(ex.map(one, todo))
        res += list(done.values())
        with open(path, 'w', encoding='utf8') as f:
            for r in res:
                f.write(json.dumps(r, ensure_ascii=False) + '\n')
        print('ccrd', k, len(res), 'errors', sum('err' in r for r in res))


# ---------------------------------------------------------------- JS-literal reader
class JS:
    """Reads the object literal after `export default`: JSON, or JS with bare keys, single quotes,
    trailing commas and comments.  Data only; nothing is evaluated."""
    def __init__(self, s):
        self.s, self.i = s, 0

    def ws(self):
        s = self.s
        while self.i < len(s):
            if s[self.i] in ' \t\r\n﻿':
                self.i += 1
            elif s.startswith('//', self.i):
                j = s.find('\n', self.i)
                self.i = len(s) if j < 0 else j
            elif s.startswith('/*', self.i):
                j = s.find('*/', self.i)
                self.i = len(s) if j < 0 else j + 2
            else:
                break

    def value(self):
        self.ws()
        s, c = self.s, self.s[self.i]
        if c == '{':
            self.i += 1
            o = {}
            while True:
                self.ws()
                if s[self.i] == '}':
                    self.i += 1
                    return o
                k = self.key()
                self.ws()
                assert s[self.i] == ':', 'colon'
                self.i += 1
                o[k] = self.value()
                self.ws()
                if s[self.i] == ',':
                    self.i += 1
        if c == '[':
            self.i += 1
            a = []
            while True:
                self.ws()
                if s[self.i] == ']':
                    self.i += 1
                    return a
                a.append(self.value())
                self.ws()
                if s[self.i] == ',':
                    self.i += 1
        if c in '"\'`':
            return self.string()
        m = re.compile(r'-?\d+(\.\d+)?([eE][-+]?\d+)?|true|false|null|undefined').match(s, self.i)
        assert m, 'value at %d' % self.i
        self.i = m.end()
        t = m.group(0)
        lit = {'true': True, 'false': False, 'null': None, 'undefined': None}
        if t in lit:
            return lit[t]
        return float(t) if re.search(r'[.eE]', t) else int(t)

    def key(self):
        if self.s[self.i] in '"\'':
            return self.string()
        m = re.compile(r'[A-Za-z_$][\w$]*|\d+').match(self.s, self.i)
        assert m, 'key at %d' % self.i
        self.i = m.end()
        return m.group(0)

    def string(self):
        s, q = self.s, self.s[self.i]
        self.i += 1
        out = []
        esc = {'n': '\n', 't': '\t', 'r': '\r', 'b': '\b', 'f': '\f', '0': '\0'}
        while s[self.i] != q:
            c = s[self.i]
            if c == '\\':
                self.i += 1
                c = s[self.i]
                if c == 'u':
                    out.append(chr(int(s[self.i + 1:self.i + 5], 16)))
                    self.i += 4
                elif c == 'x':
                    out.append(chr(int(s[self.i + 1:self.i + 3], 16)))
                    self.i += 2
                elif c == '\n':
                    pass
                else:
                    out.append(esc.get(c, c))
            else:
                out.append(c)
            self.i += 1
        self.i += 1
        return ''.join(out)


def read_config(path):
    s = open(path, encoding='utf8').read()
    m = re.search(r'export\s+default', s)
    return JS(s[m.end():]).value()


# ---------------------------------------------------------------- dates
def ok_int(v, lo, hi):
    return v if isinstance(v, int) and lo <= v <= hi else None


def first_date(a):
    ds = a.get('dates') or []
    if not ds or not isinstance(ds[0], dict):
        return None
    d = ds[0]
    y = ok_int(d.get('year'), 1000, 2100)
    if not y:
        return None
    mo = ok_int(d.get('month'), 1, 12)
    da = ok_int(d.get('day'), 1, 31) if mo else None
    return (y, mo, da)


def iso(t):
    y, m, d = t
    return f'{y:04d}' + (f'-{m:02d}' if m else '') + (f'-{d:02d}' if d else '')


def key(t):
    return (t[0], t[1] or 1, t[2] or 1)


def in_span(t):
    return SPAN[0] <= key(t) <= SPAN[1]


def parse_ccrd_date(s):
    m = re.match(r'\s*(\d{3,4})(?:-(\d{1,2}))?(?:-(\d{1,2}))?', s or '')
    if not m:
        return None
    y = int(m.group(1))
    mo = ok_int(int(m.group(2)), 1, 12) if m.group(2) else None
    da = ok_int(int(m.group(3)), 1, 31) if (m.group(3) and mo) else None
    return (y, mo, da)


# ---------------------------------------------------------------- cards
def pykey(s):
    try:
        from pypinyin import lazy_pinyin
        s = ''.join(lazy_pinyin(s or '', errors=lambda x: list(x)))
    except Exception:
        pass
    s = s.lower().replace('ü', 'v').replace('u:', 'v')
    return re.sub(r'[^a-z0-9]', '', s)


PAREN = re.compile(r'[（(\[【][^）)\]】]*[）)\]】]')


def base_title(t):
    """The title without its parenthetical groups (volume, year, printing)."""
    return PAREN.sub('', t or '').strip()


def year_range(t):
    ys = [int(y) for g in PAREN.findall(t or '') for y in re.findall(r'(?<!\d)(19\d\d|20\d\d)(?!\d)', g)]
    return (min(ys), max(ys)) if ys else None


def load_cards():
    import yaml
    cards = []
    for f in sorted(glob.glob(ROOT + '/works/*.yaml')):
        d = yaml.safe_load(open(f, encoding='utf8'))
        for c in d.get('cards', []):
            keys = set()
            for t in (c.get('title'), c.get('script')):
                if isinstance(t, str) and len(pykey(base_title(t))) >= 6:
                    keys.add(pykey(base_title(t)))
            if keys:
                cards.append((c['id'], keys, year_range(c.get('title')) or year_range(c.get('script'))))
    return cards


def overlap(a, b):
    return a[0] <= b[1] and b[0] <= a[1]


def match(book_title, cards):
    """Card ids matching the title; "?" first where the match is doubtful."""
    t = pykey(base_title(book_title))
    if len(t) < 6:
        return ''
    yr = year_range(book_title)
    sure, doubt = [], []
    for cid, keys, cyr in cards:
        for k in keys:
            exact = k == t
            lo, hi = min(len(k), len(t)), max(len(k), len(t))
            loose = (k in t or t in k) and (lo >= 14 or (lo >= 10 and lo / hi >= 0.6))
            if not (exact or loose):
                continue
            if yr and cyr and not overlap(yr, cyr):
                break                      # both name years and they differ: another volume
            (sure if exact and not (yr or cyr) else doubt).append(cid)
            break
    if sure:
        return ' '.join(sorted(set(sure)))
    if doubt:
        return '? ' + ' '.join(sorted(set(doubt)))
    return ''


# ---------------------------------------------------------------- build
def build(d, out):
    cards = load_cards()
    ccrd = {}
    for k, bid in CCRD_NAMES.items():
        p = f'{d}/ccrd/docs{k}.jsonl'
        if os.path.exists(p):
            ccrd[bid] = [json.loads(l) for l in open(p, encoding='utf8')]
    rows, seen, bad = [], collections.Counter(), []
    for n in range(31):
        for p in sorted(glob.glob(f'{d}/gh/a{n}/*.ts')):
            try:
                c = read_config(p)
                e = c['entity']
            except Exception as ex:
                bad.append((p, str(ex)))
                continue
            bid = e.get('id') or os.path.basename(p)[:-3]
            seen[bid] += 1
            if seen[bid] > 1:
                print('duplicate id (second config file skipped)', bid, os.path.basename(p), file=sys.stderr)
                continue
            arts = (c.get('parser_option') or {}).get('articles') or []
            dates = [first_date(a) for a in arts]
            counted, note = len(arts), ''
            if bid in ccrd:
                dates = [parse_ccrd_date(x.get('date')) for x in ccrd[bid]]
                counted, note = len(dates), 'documents counted from the database files'
            elif e.get('type') == 'db':
                note = 'database; no article list in the config'
            dd = [t for t in dates if t]
            auth = e.get('author') or ''
            if not auth:
                ca = collections.Counter(a_ for a in arts for a_ in (a.get('authors') or []))
                if ca:
                    auth = '~' + '; '.join(x for x, _ in ca.most_common(3))
            title = e.get('name') or ''
            rows.append([
                bid, title, auth, f'archives{n}', 'internal' if e.get('internal') else '',
                'official' if e.get('official') else '', counted,
                iso(min(dd, key=key)) if dd else '', iso(max(dd, key=key)) if dd else '',
                sum(1 for t in dd if in_span(t)), match(title, cards),
                e.get('type') or '', note])
    hdr = ['id', 'title', 'authors_or_editor', 'folder', 'internal', 'official', 'articles', 'first_date',
           'last_date', 'articles_1960-01-01_to_1970-01-20', 'card', 'type', 'note']
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf8') as f:
        f.write('\t'.join(hdr) + '\n')
        for r in rows:
            f.write('\t'.join(re.sub(r'[\t\r\n]+', ' ', str(x)) for x in r) + '\n')
    print(len(rows), 'books;', len(bad), 'configs unreadable')
    for b in bad:
        print('unreadable', b, file=sys.stderr)
    # the databases, by year
    ypath = os.path.join(os.path.dirname(out), 'bha-ccrd-by-year-2026-12-02.tsv')
    with open(ypath, 'w', encoding='utf8') as f:
        f.write('database\tyear\tdocuments\n')
        for bid, docs in ccrd.items():
            cnt = collections.Counter()
            for x in docs:
                t = parse_ccrd_date(x.get('date'))
                cnt[t[0] if t else 'undated'] += 1
            for y in sorted(cnt, key=lambda v: (v == 'undated', v)):
                f.write(f'{bid}\t{y}\t{cnt[y]}\n')


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'fetch':
        fetch(sys.argv[2])
    elif len(sys.argv) >= 3 and sys.argv[1] == 'build':
        build(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else
              os.path.join(ROOT, 'notes/archives/bha-catalogue-2026-12-02.tsv'))
    else:
        print(__doc__)
