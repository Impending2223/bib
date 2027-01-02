"""The monthly figures of the United Kingdom, West Germany, France, Japan, Italy and Canada, Jan. 1960-Jan. 1970.
# Usage: python3 tools/indicators/make_foreign.py [--only ID,ID]     writes sources/foreign-indicators/<id>.yaml
#        python3 tools/indicators/make_foreign.py --show 1961-08     prints that month from the files (no network)

STYLE (keep it):
 1. The rows have the form of indicators/<id>.yaml (notes/guide/indicators.md): p, first, released, source, chg; now, chg_now,
    yoy_now. They are kept in sources/foreign-indicators/, a file a country and measure; tools/bib/abroad.py makes of them the
    calendar's "Economic indicators abroad", a series a measure (the owner's choice of layout, Dec. 30, 2026).
 2. 'now' is what FRED gives today (its public CSV downloads: no key). ALFRED's first copy of these series is of 2011 or later, so
    it cannot give a figure as first reported: 'first' is left out until it has been read from a page.
 3. A gap is never filled. A month FRED leaves blank has no row, and no change is worked out across it. A gap not
    declared below (GAPS) stops the script, as does a series that begins later than declared (STARTS).
 4. A bank rate from FRED is held against the page read (READ, below) month by month, and one that differs stops the
    script. WITHHELD names the FRED series left out for that reason. Those countries have only the figure read.
 5. 'first' is a table's newest month only: the earlier months it prints were first printed in earlier issues.
    A bank rate it prints for such a month, where FRED has none, is kept as `printed`, with its `issue`: a rate is not revised.
 6. Changes: prices and production, percent on the month and on the year; unemployment rates, points on the month and on
    the year; bank rates, points; reserves, the difference in the series' own unit.
 7. Bases (the owner, Jan. 2, 2027): consumer prices 1957–59=100, the American base of the day; production 1963=100, since
    the West German series begins in 1958 and the Canadian in 1961. Each is FRED's index divided by its own mean over the
    base years (BASE); the changes are not touched by it.
 8. Unemployment (the owner, Jan. 2, 2027). `registered`: the month's registered unemployed as a share of the labor force,
    the OECD's yearly averages set at mid-year and joined by straight lines; `count` keeps the persons. `survey`: France's
    yearly rate from the surveys (unemployed over labor force), spread over the months by the registered rate: the ratio
    of the two moves as little as it can from month to month while each year's months average to the year's rate (the
    proportional Denton method); a month with no registered figure has none. `yearly`: Italy, which has no monthly series.
 9. Months of imports (the owner, Jan. 2, 2027): `cover`, the month's reserves over the average month's imports of the twelve
    months it ends (the OECD's monthly series, FRED). France has no monthly series before 1970: its yearly imports, the World
    Bank's, stand in, a span across two years taking each by its share (`cover_est`, but not in December, when the span is the
    year); so none before Dec. 1960. `<country>_gold-reserves`: each December, all reserves, gold at the official $35 an
    ounce (the World Bank's series), and their months of imports.
"""
import json
import os
import sys
import urllib.request

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_indicators import FRED_CSV, change, csv_get, num      # noqa: E402  (the same reader and the same changes)

OUT = os.path.join(HERE, '..', '..', 'sources', 'foreign-indicators')
FIRST, LAST = '1960-01', '1970-01'
COUNTRY = {'uk': 'United Kingdom', 'frg': 'West Germany', 'france': 'France', 'japan': 'Japan', 'italy': 'Italy',
           'canada': 'Canada'}
ISO = {'uk': 'GBR', 'frg': 'DEU', 'france': 'FRA', 'japan': 'JPN', 'italy': 'ITA', 'canada': 'CAN'}
ISO2 = {'uk': 'GB', 'frg': 'DE', 'france': 'FR', 'japan': 'JP', 'italy': 'IT', 'canada': 'CA'}
MEASURE = {'cpi': 'Consumer prices', 'industrial-production': 'Industrial production', 'unemployment': 'Unemployment',
           'reserves': 'Reserves other than gold', 'discount-rate': 'Central bank rate'}

# Each checked on FRED, Dec. 30, 2026: that it exists, its unit, its base year, its seasonal adjustment, its first month.
# id: (FRED series, unit, change, label)
SERIES = {}
for _c in COUNTRY:
    SERIES[f'{_c}-cpi'] = (f'{ISO[_c]}CPIALLMINMEI', '1957–59=100', 'pct', 'OECD, consumer price index, all items, not seasonally adjusted')
    SERIES[f'{_c}-industrial-production'] = (f'{ISO[_c]}PROINDMISMEI', '1963=100', 'pct',
                                             'OECD, production in industry except construction, seasonally adjusted')
    SERIES[f'{_c}-reserves'] = (f'TRESEG{ISO2[_c]}M052N', 'millions of dollars', 'diff',
                                'IMF, reserves excluding gold, not seasonally adjusted')
SERIES.update({f'{_c}_gold-reserves': (f'WB:FI.RES.TOTL.CD:{ISO[_c]}', 'millions of dollars', 'diff',
                                       'IMF, by way of the World Bank: total reserves with the gold, at the year\'s end') for _c in COUNTRY})
SERIES.update({
    'uk-unemployment': ('AURUKM', 'percent', 'pts', 'Bank of England, Three Centuries of Macroeconomic Data, unemployment rate, seasonally adjusted'),
    'frg-unemployment': ('LMUNRLTTDEM647S', 'percent', 'pts', 'OECD, registered unemployed, seasonally adjusted, as a share of the labor force'),
    'france-unemployment': ('LMUNRLTTFRM647S', 'percent', 'pts', 'OECD, registered unemployed, seasonally adjusted, as a share of the labor force'),
    'france_survey-unemployment': ('LFUNTTTTFRA647N', 'percent', 'pts', 'Estimate: the yearly survey rate, spread over the months by the registered rate'),
    'italy-unemployment': ('LFUNTTTTITA647N', 'percent', 'pts', 'OECD, unemployed as a share of the labor force, the year\'s average'),
    'japan-unemployment': ('LRUNTTTTJPM156S', 'percent', 'pts', 'OECD, unemployment rate, ages 15 and over, seasonally adjusted'),
    'canada-unemployment': ('LRUNTTTTCAM156S', 'percent', 'pts', 'OECD, unemployment rate, ages 15 and over, seasonally adjusted'),
    'uk-discount-rate': ('INTDSRGBM193N', 'percent', 'pts', 'IMF, discount rate'),
    'japan-discount-rate': ('INTDSRJPM193N', 'percent', 'pts', 'IMF, discount rate'),
    'italy-discount-rate': ('INTDSRITM193N', 'percent', 'pts', 'IMF, discount rate'),
    'frg-discount-rate': (None, 'percent', 'pts', None),
    'france-discount-rate': (None, 'percent', 'pts', None),        # FRED has no discount rate for France after 1940
    'canada-discount-rate': (None, 'percent', 'pts', None),
})
HOW = {'frg-unemployment': 'registered', 'france-unemployment': 'registered', 'france_survey-unemployment': 'survey',
       'italy-unemployment': 'yearly'}
FORCE = {'frg': 'LFACTTTTDEA647N', 'france': 'LFACTTTTFRA647N', 'france_survey': 'LFACTTTTFRA647N', 'italy': 'LFACTTTTITA647N'}
BASE = {'cpi': ('1957-01', '1959-12'), 'industrial-production': ('1963-01', '1963-12')}
STARTS = {'canada-industrial-production': '1961-01', 'italy-discount-rate': '1964-01'}      # the rest hold Jan. 1960
GAPS = {'france-unemployment': ['1968-05'], 'france_survey-unemployment': ['1968-05']}
WITHHELD = {
    'INTDSRDEM193N': 'FRED calls it the discount rate for Germany, but in each of the 13 months read it stands exactly one '
                     'point over the rate the Bulletin prints.',
    'IRSTCB01CAM156N': 'FRED calls it the central bank rate for Canada, but it differs from the Bulletin\'s end-of-month '
                       'rate in 10 of the 13 months read.',
}

# The one table read from the page image (Dec. 30, 2026): Federal Reserve Bulletin, Oct. 1961, p. 1266, Central bank
# rates for discounts and advances to commercial banks: the rate in effect at the end of each month, Sept. 1960-Sept. 1961.
READ = {'issue': '1961-10', 'newest': '1961-09',
        'source': 'Federal Reserve Bulletin, Oct. 1961, p. 1266, Central bank rates for discounts and advances to '
                  'commercial banks; https://fraser.stlouisfed.org/files/docs/publications/FRB/1960s/frb_101961.pdf#page=135',
        # the rate of Sept. 30, 1960, then each change by its month
        'uk': {'1960-09': 6.0, '1960-10': 5.5, '1960-12': 5.0, '1961-07': 7.0},
        'frg': {'1960-09': 5.0, '1960-11': 4.0, '1961-01': 3.5, '1961-05': 3.0},
        'france': {'1960-09': 4.0, '1960-10': 3.5},
        'japan': {'1960-09': 6.94, '1961-01': 6.57, '1961-07': 6.94, '1961-09': 7.3},
        'italy': {'1960-09': 3.5},
        'canada': {'1960-09': 1.95, '1960-10': 3.28, '1960-11': 4.02, '1960-12': 3.5, '1961-01': 3.29, '1961-02': 3.46,
                   '1961-04': 3.53, '1961-05': 3.42, '1961-06': 2.82, '1961-07': 2.80, '1961-08': 2.51, '1961-09': 2.84}}


def months(a, b):
    y, m = int(a[:4]), int(a[5:7])
    while f'{y}-{m:02d}' <= b:
        yield f'{y}-{m:02d}'
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def before(p, n=1):
    k = int(p[:4]) * 12 + int(p[5:7]) - 1 - n
    return f'{k // 12}-{k % 12 + 1:02d}'


def read_rates(country):
    """The page's rate at each month's end, a change carried on until the next."""
    out, v = {}, None
    for p in months('1960-09', READ['newest']):
        v = READ[country].get(p, v)
        out[p] = v
    return out


def disagree(country, cur):
    """The months in which a FRED bank rate differs from the page: [(period, page, FRED)]; a month FRED lacks is not counted."""
    return [(p, v, round(cur[p], 2)) for p, v in read_rates(country).items()
            if cur.get(p) is not None and round(cur[p], 2) != v]


def rows_now(sid, cur, unit, kind):
    """The rows of today's values. A blank month has no row; a blank not declared, or a late start, stops the script."""
    start = STARTS.get(sid, FIRST)
    blank = [p for p in months(FIRST, LAST) if p >= start and cur.get(p) is None]
    early = [p for p in months(FIRST, LAST) if p < start and cur.get(p) is not None]
    if blank != GAPS.get(sid, []) or early:
        raise SystemExit(f'{sid}: FRED is not as declared (blank {blank}, before its start {early})')
    nd = 0 if unit == 'persons' else 1 if unit == 'millions of dollars' else 2 if unit == 'percent' else 3
    rows = []
    for p in months(start, LAST):
        v = cur.get(p)
        if v is None:
            continue
        r = {'p': p, 'now': round(v, nd) if nd else int(round(v))}
        w = cur.get(before(p))
        if w is not None:
            r['chg_now'] = (change(kind, v, w) if kind == 'pct' else round(v - w, nd) if nd else int(round(v - w)))
        if (kind == 'pct' or sid.endswith('-unemployment')) and cur.get(before(p, 12)) is not None:
            r['yoy_now'] = change('pct', v, cur[before(p, 12)]) if kind == 'pct' else round(v - cur[before(p, 12)], nd)
        rows.append(r)
    return rows


def add_read(country, rows):
    """The newest month of the table read, as first printed."""
    p, rate = READ['newest'], read_rates(country)
    r = next((x for x in rows if x['p'] == p), None)
    if r is None:
        r = {'p': p}
        rows.append(r)
        rows.sort(key=lambda x: x['p'])
    have = {x['p'] for x in rows}
    rows += [{'p': q, 'printed': rate[q], 'issue': READ['issue'], 'chg_printed': round(rate[q] - rate[before(q)], 2)
              if before(q) in rate else None, 'unit': 'percent', 'source': READ['source']} for q in rate if q not in have]
    rows.sort(key=lambda x: x['p'])
    now = {k: r.pop(k) for k in ('now', 'chg_now') if k in r}
    r.update(first=rate[p], released=READ['issue'], chg=round(rate[p] - rate[before(p)], 2), unit='percent',
             source=READ['source'], **now)
    return rows


def rebased(sid, cur, span):
    """The index on the mean of its base years (STYLE 7); a base year with a month missing stops the script."""
    b = [cur.get(p) for p in months(*span)]
    if None in b:
        raise SystemExit(f'{sid}: a month of the base years is missing')
    mean = sum(b) / len(b)
    return {p: None if v is None else 100 * v / mean for p, v in cur.items()}


def force(year, p):
    """The labor force in a month: the yearly averages at mid-year, joined by straight lines (STYLE 8)."""
    y, m = int(p[:4]), int(p[5:7]) - 6.5
    a, b = (y, y + 1) if m > 0 else (y - 1, y)
    a, b = year[f'{a}-01'], year[f'{b}-01']
    return a + (b - a) * (m if m > 0 else m + 12) / 12


def registered(count, lf):
    """{month: registered unemployed as a percent of the labor force}, where there is a count and a year on either side."""
    out = {}
    for p, v in count.items():
        try:
            out[p] = None if v is None else 100 * v / force(lf, p)
        except KeyError:
            pass
    return out


def solve(a, b):
    """x in a x = b, by elimination with the largest pivot (the build's machine has no numpy)."""
    m = [row + [v] for row, v in zip(a, b)]
    n = len(m)
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        m[c], m[p] = m[p], m[c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            if f:
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    x = [0.0] * n
    for c in range(n - 1, -1, -1):
        x[c] = (m[c][n] - sum(m[c][k] * x[k] for k in range(c + 1, n))) / m[c][c]
    return x


def spread(monthly, yearly):
    """{month: rate}: the yearly rates spread by the monthly series, proportional Denton (STYLE 8). Over the years that
    have both; the unknowns are the ratios r, least (r[i]-r[i-1])^2 in sum, each year's mean of monthly*r the year's rate."""
    ps = sorted(p for p, v in monthly.items() if v is not None and yearly.get(p[:4] + '-01') is not None)
    ys = sorted({p[:4] for p in ps})
    n, k = len(ps), len(ys)
    a, b = [[0.0] * (n + k) for _ in range(n + k)], [0.0] * (n + k)
    for i in range(1, n):
        a[i][i] += 2
        a[i - 1][i - 1] += 2
        a[i][i - 1] -= 2
        a[i - 1][i] -= 2
    for j, y in enumerate(ys):
        of = [i for i, p in enumerate(ps) if p[:4] == y]
        for i in of:
            a[n + j][i] = a[i][n + j] = monthly[ps[i]] / len(of)
        b[n + j] = yearly[y + '-01']
    r = solve(a, b)
    return {p: monthly[p] * r[i] for i, p in enumerate(ps)}


def unemployment(sid, get):
    """(monthly or yearly rates, the month's persons or None, the FRED series used) by STYLE 8."""
    c, how = sid.split('-')[0], HOW[sid]
    lf = get(FORCE[c])
    if how == 'registered':
        n = get(SERIES[sid][0])
        return registered(n, lf), n, [SERIES[sid][0], FORCE[c]]
    un = get(SERIES[sid][0])
    year = {p: 100 * v / lf[p] for p, v in un.items() if v is not None and lf.get(p)}
    if how == 'yearly':
        return year, None, [SERIES[sid][0], FORCE[c]]
    reg = SERIES['france-unemployment'][0]
    return spread(registered(get(reg), lf), year), None, [SERIES[sid][0], FORCE[c], reg]


IMPORTS = {c: f'XTIMVA01{ISO2[c]}M667S' for c in COUNTRY if c != 'france'}
IMPORTS['france'] = 'WB:TM.VAL.MRCH.CD.WT:FRA'


def mean_imports(c, get):
    """{month: (the average month's imports of the twelve months it ends, $, whether an estimate)} (STYLE 9)."""
    m, out = get(IMPORTS[c]), {}
    for p in months(FIRST, LAST):
        if c == 'france':                      # the span has k months of this year, 12-k of the last
            k, a, b = int(p[5:7]), m.get(p[:4] + '-01'), m.get(f'{int(p[:4]) - 1}-01')
            if a and (b or k == 12):
                out[p] = ((a * k + (b or 0) * (12 - k)) / 144, k != 12)
        else:
            span = [m.get(before(p, n)) for n in range(12)]
            if None not in span:
                out[p] = (sum(span) / 12, False)
    return out


def add_cover(rows, imports):
    """The months of imports the row's reserves ($m) would pay for."""
    for r in rows:
        if r['p'] in imports:
            m, est = imports[r['p']]
            r['cover'] = round(r['now'] * 1e6 / m, 2)
            if est:
                r['cover_est'] = True
    return rows


def rows_gold(total):
    """All reserves with the gold, $m, each December."""
    return [{'p': f'{y}-12', 'now': round(total[f'{y}-01'] / 1e6, 1)} for y in range(int(FIRST[:4]), int(LAST[:4]))]


def rows_yearly(cur):
    """A row a year, 1960-70: the rate, and its change on the year before."""
    out = []
    for y in range(int(FIRST[:4]), int(LAST[:4]) + 1):
        v, w = cur[f'{y}-01'], cur[f'{y - 1}-01']
        out.append({'p': str(y), 'now': round(v, 2), 'yoy_now': round(v - w, 2) + 0.0})
    return out


def fetch(fred):
    """A series by its month. WB:<indicator>:<country>: the World Bank's yearly one, each year at its January."""
    if fred.startswith('WB:'):
        _, ind, iso = fred.split(':')
        u = f'https://api.worldbank.org/v2/country/{iso}/indicator/{ind}?format=json&date=1959:1971&per_page=100'
        with urllib.request.urlopen(u, timeout=60) as f:
            return {r['date'] + '-01': r['value'] for r in json.load(f)[1] if r['value'] is not None}
    _, rows = csv_get(f'{FRED_CSV}id={fred}&cosd=1956-01-01&coed=1971-12-01')
    return {r[0][:7]: num(r[1]) for r in rows}


def make(sid, get=fetch):
    country, measure = sid.split('-', 1)
    fred, unit, kind, label = SERIES[sid]
    rows, now = [], None
    if sid in HOW:
        cur, count, used = unemployment(sid, get)
        if HOW[sid] == 'yearly':
            rows = rows_yearly(cur)
        else:
            rows = rows_now(sid, {p: None if v is None else round(v, 4) for p, v in cur.items()}, unit, kind)
        for r in rows if count else []:
            r['count'] = int(count[r['p']])
        now = {'label': label, 'unit': unit, 'source': 'FRED ' + ', '.join(used),
               'url': f'https://fred.stlouisfed.org/series/{fred}'}
    elif country.endswith('_gold'):
        rows = add_cover(rows_gold(get(fred)), mean_imports(country[:-5], get))
        now = {'label': label, 'unit': unit, 'source': 'World Bank FI.RES.TOTL.CD',
               'url': f'https://data.worldbank.org/indicator/FI.RES.TOTL.CD?locations={ISO2[country[:-5]]}'}
    elif fred:
        cur = get(fred)
        if measure in BASE:
            cur = rebased(sid, cur, BASE[measure])
        if measure == 'discount-rate' and disagree(country, cur):
            raise SystemExit(f'{sid}: {fred} differs from the page read: {disagree(country, cur)}')
        rows = rows_now(sid, cur, unit, kind)
        if measure == 'reserves':
            add_cover(rows, mean_imports(country, get))
        now = {'label': label, 'unit': unit, 'source': f'FRED {fred}',
               'url': f'https://fred.stlouisfed.org/series/{fred}'}
    d = {'id': sid, 'name': f'{MEASURE[measure]}, {COUNTRY[country.split("_")[0]]}', 'freq': 'A' if HOW.get(sid) == 'yearly' else 'M', 'change': kind, 'then': None, 'now': now}
    if sid in HOW:
        d['how'] = HOW[sid]
    if country.endswith('_gold'):
        d.update(freq='Y', how='gold')
    if measure == 'discount-rate':
        rows = add_read(country, rows)
        d['kind'] = 'rate'
        d['then'] = {'label': 'Federal Reserve Bulletin: central bank rate for discounts and advances to commercial banks, '
                              'in effect at the end of the month', 'unit': 'percent'}
    if sid in GAPS:
        d['gaps'] = GAPS[sid]
    d['rows'] = rows
    return d


HEAD = ('# Generated by tools/indicators/make_foreign.py. Edit the script, not this file.\n'
        '# p: month; first: as first printed (released: the issue; source: table and page), absent where not yet read;\n'
        '# printed (issue): a bank rate a later issue prints, where today\'s series has none;\n'
        '# now, chg_now, yoy_now: as given today; count: the persons registered. gaps: months the source leaves blank.\n')


def main(only=None):
    os.makedirs(OUT, exist_ok=True)
    for sid in only or SERIES:
        d = make(sid)
        body = yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=200, default_flow_style=None)
        with open(os.path.join(OUT, sid + '.yaml'), 'w', encoding='utf-8') as f:
            f.write(HEAD + body)
        print(sid, len(d['rows']))


# ---------------------------------------------------------------- one month, to read (--show)

def load():
    out = {}
    for sid in SERIES:
        with open(os.path.join(OUT, sid + '.yaml'), encoding='utf-8') as f:
            out[sid] = yaml.safe_load(f)
    return out


def text(d, r):
    """Today's figure and its change, in the words of the calendar's table."""
    if not r or 'now' not in r:
        return '—'
    v, c, y, unit = r['now'], r.get('chg_now'), r.get('yoy_now'), d['now']['unit']

    def s(x, nd):
        return ('+' if x > 0 else '−' if x < 0 else '±') + f'{abs(x):,.{nd}f}'
    if unit.endswith('=100'):
        return f'{v:.1f}' + (f', {s(c, 1)}%' if c is not None else '') + (f' ({s(y, 1)}% y/y)' if y is not None else '')
    if unit == 'percent':
        nd = 2 if d.get('kind') == 'rate' else 1
        return f'{v:.{nd}f}%' + (f', {s(round(c, nd), nd)} pt' if c is not None else '')
    if unit == 'persons':
        return f'{v:,}' + (f', {s(c, 0)}' if c is not None else '')
    return f'${v:,.0f}m' + (f', {s(round(c), 0)}' if c is not None else '')


def month(p):
    """[(measure, [(country, today's text)])] for one month. A bank rate absent from FRED but on the page read says so."""
    data, out = load(), []
    for m in MEASURE:
        line = []
        for c in COUNTRY:
            d = data.get(f'{c}-{m}')
            t = text(d, next((r for r in d['rows'] if r['p'] in (p, p[:4])), None)) if d else '—'
            if t == '—' and m == 'discount-rate' and p in read_rates(c):
                t = f'{read_rates(c)[p]:.2f}% (the page read)'
            line.append((c, t))
        out.append((m, line))
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--show' in a:
        for m_, line_ in month(a[a.index('--show') + 1]):
            print(MEASURE[m_])
            for c_, t_ in line_:
                print('   ', COUNTRY[c_] + ':', t_)
    else:
        main(a[a.index('--only') + 1].split(',') if '--only' in a else None)
