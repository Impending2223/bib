"""The public laws of 1935-1974: each one's page and file in the Statutes at Large, and what the cited ones were codified as.
# Usage: python3 tools/statutes/make_laws.py --cache DIR
#   Writes sources/public-laws.json. Needs the network (DIR keeps what is fetched); the build does not.
#   Run it again when entries cite laws it has no Code rows for (tools/statutes/cite_laws.py lists them).
#
#   laws: "86-592": [date, volume, first page, last page, govinfo file, title, bill], every public law of volumes 49-88 (the
#         records of volumes 56 and 66 stop short: 77-851 to 77-894 and 82-595 to 82-921 are not in them),
#         from each volume's package record on govinfo. The record's dates are not always the approval's: a cited law
#         takes Table III's, and a law Table III has no page for, the day in PRINTED, read on the act's own page.
#   code: "86-592": [[act section, Stat. page, title, sections, status], ...], the laws the series cites, from Table III of
#         the United States Code (uscode.house.gov/table3), rows with a Stat. page only: a row without one is mostly a
#         section a later act added. Null: the act has rows, none with a page (it has been rewritten whole since).
#   thin: "89-329": how many of the act's own numbered sections have lost their page to a later text, where it is over a
#         quarter: its rows are not the whole of it (publaw.py, STYLE 5).
#   moved: "52:10101": "42:1971": Table III prints today's numbers for sections the Law Revision Counsel has moved; the
#         Office's charts of Titles 2, 50 Appendix and 52 put them back. Its charts of 7, 19, 20, 25, 34, 43 and 50 were not
#         to be had (Dec. 2026); publaw.py leaves out a section the edition of the day has no chapter for, so none is
#         cited by a number it did not have.
"""
import glob, html, json, os, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
OUT = os.path.join(ROOT, 'sources', 'public-laws.json')
HOUSE = 'https://uscode.house.gov/'
CHARTS = ('t2/Reclassifications_t2_ch4', 't50a-elim/Title50aERT', 't52/Reclassifications_Title_52')
VOLS = range(49, 89)          # Table III has the laws of volumes 72 on; an earlier one's sections are read by hand (publaw.py, STYLE 9)
# Read on the page in the Statutes ("Approved June 12, 1960."), Jan. 1, 2027: the record gives each the day of the act above it.
PRINTED = {'86-515': '1960-06-12', '87-17': '1961-04-07', '87-18': '1961-04-07', '88-194': '1963-12-11'}
# An act whose file opens on the last page of the act before it: the page it begins on, read there, Jan. 1, 2027.
FIRST = {'88-423': 397}
MONTHS = 'Jan Feb Mar Apr May June July Aug Sept Oct Nov Dec'.split()
PL = re.compile(r'(?:Pub\. ?L\.(?: No\.)?|P\. ?L\.|Public Laws?|\bPL) (\d{2})[-–](\d{1,3})\b(?: (?:to|through) (?:\d{2}[-–])?(\d{1,3})\b)?')
STAT = re.compile(r'\b(\d{2}) Stat\. (\d+)')


def fetch(url, cache):
    path = os.path.join(cache, re.sub(r'[^\w.-]', '_', url.split('//')[1]))
    if os.path.exists(path):
        return open(path, encoding='utf-8').read()
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bib-roster/1.0'}), timeout=90) as r:
                t = r.read().decode('utf-8', 'replace')
            if t.strip():
                open(path, 'w', encoding='utf-8').write(t)
                return t
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return ''
        except OSError:
            pass
        time.sleep(3 * (i + 1))
    raise SystemExit('failed: ' + url)


def cells(row):
    return [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', c))).strip() for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', row, re.S)]


def volume(xml):
    """{number: [date, volume, first, last, file, title, bill]} of a volume's package record."""
    out = {}
    for b in re.split(r'<relatedItem type="constituent"', xml)[1:]:
        if '<granuleClass>PUBLICLAW<' not in b:
            continue
        n = re.search(r'<law congress="(\d+)" isPrivate="false" number="(\d+)"', b)
        g, d = re.search(r'<accessId>([^<]+)', b), re.search(r'<granuleDate>([^<]+)', b)
        p, v = re.search(r'<start>(\d+)</start>\s*<end>(\d+)', b), re.search(r'<volume>(\d+)', b)
        if not (n and g and p and v):
            continue
        t = re.search(r'<title>(.*?)</title>', b, re.S)
        bill = re.search(r'<associatedBills>([^<]+)', b)
        out[f'{n[1]}-{int(n[2])}'] = [d[1] if d else '', int(v[1]), int(p[1]), int(p[2]), g[1],
                                      re.sub(r'\s+', ' ', html.unescape(t[1])).strip() if t else '', bill[1].strip() if bill else '']
    return out


def table3(page):
    """(date approved, rows with a Stat. page) of a law's page of Table III."""
    d = re.search(r'class="textdate">\s*([A-Z][a-z]+)\.? (\d+),(?:\s|<[^>]+>)*(\d{4})', page)
    day = f'{d[3]}-{next(i for i, m in enumerate(MONTHS, 1) if m[:3] == d[1][:3]):02}-{int(d[2]):02}' if d else ''
    rows = [cells(r) for r in re.findall(r'<tr class="table3row.*?</tr>', page, re.S)]
    kept = [r for r in rows if len(r) == 5 and r[1]]
    num = lambda r: [int(x) for x in re.findall(r'(?:^|[ -])(\d+)(?=$|[-,(])', r[0])]
    top = max((n for r in kept for n in num(r)), default=0)
    lost = sum(1 for r in rows if len(r) == 5 and not r[1] and any(n <= top for n in num(r)))
    return day, None if rows and not kept else kept, lost


def moved(page):
    out = {}
    for r in re.findall(r'<tr.*?</tr>', page, re.S):
        c = cells(r)
        if len(c) >= 2 and re.match(r'\d+A?:', c[0]) and re.match(r'\d+A?:', c[1]) and 'note' not in c[0] + c[1]:
            out.setdefault(c[1], c[0])
    return out


def cited(laws):
    """The laws the lists cite: by number, alone or in a run, and by volume and page."""
    at = {}
    for n, a in laws.items():
        at.setdefault((a[1], a[2]), []).append(n)
    out = set()
    for f in glob.glob(os.path.join(ROOT, 'lists', '**', '*.yaml'), recursive=True) + glob.glob(os.path.join(ROOT, 'congress', '**', '*.yaml'), recursive=True):
        t = open(f, encoding='utf-8').read()
        for m in PL.finditer(t):
            a, b = int(m[2]), int(m[3] or m[2])
            out |= {f'{m[1]}-{i}' for i in range(a, b + 1 if a <= b < a + 60 else a + 1)}
        out |= set(re.findall(r'\bpl: \'?(\d+-\d+)', t)) | set(re.findall(r"^ +'?(\d\d-\d{1,3})'?: \S", t, re.M))    # an entry's `us_laws`
        for m in STAT.finditer(t):
            out |= set(at.get((int(m[1]), int(m[2])), ()))
    return out & set(laws)


def main():
    cache = sys.argv[sys.argv.index('--cache') + 1]
    os.makedirs(cache, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        laws = {}
        for x in ex.map(lambda v: volume(fetch(f'https://www.govinfo.gov/metadata/pkg/STATUTE-{v}/mods.xml', cache)), VOLS):
            laws.update(x)
        want = sorted((n for n in cited(laws) if laws[n][1] >= 72), key=lambda n: [int(x) for x in n.split('-')])
        pages = list(ex.map(lambda n: fetch(f"{HOUSE}table3/{n.replace('-', '_')}.html", cache), want))
        back = {}
        for p in ex.map(lambda c: fetch(f'{HOUSE}editorialreclassification/{c}.html', cache), CHARTS):
            back.update(moved(p))
    code, thin = {}, {}
    for n, p in zip(want, pages):
        if p:
            day, code[n], gone = table3(p)
            if code[n] and gone > 0.25 * (len(code[n]) + gone):
                thin[n] = gone
            laws[n][0] = day or laws[n][0]
        else:
            code[n] = []
    for n, day in PRINTED.items():
        laws[n][0] = day
    for n, page in FIRST.items():
        laws[n][2] = page
    key = lambda n: [int(x) for x in n.split('-')]
    row = lambda k, v: f'{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}'
    parts = [f'"{name}": {{\n' + ',\n'.join(row(k, d[k]) for k in sorted(d, key=order)) + '\n}'
             for name, d, order in (('laws', laws, key), ('code', code, key), ('thin', thin, key), ('moved', back, str))]
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('{\n' + ',\n'.join(parts) + '\n}\n')
    print(f'{len(laws)} laws, {len(code)} cited, {sum(v == [] for v in code.values())} of them with no Code rows, {sum(v is None for v in code.values())} rewritten since, {len(back)} moved sections')


if __name__ == '__main__':
    main()
