"""The monthly figures of the United Kingdom, West Germany, France, Japan, Italy and Canada, Jan. 1960-Jan. 1970.
# Usage: python3 tools/indicators/make_foreign.py [--only ID,ID]     writes sources/foreign-indicators/<id>.yaml
#        python3 tools/indicators/make_foreign.py --show 1961-08     prints that month from the files (no network)
#        python3 tools/indicators/make_foreign.py --size 1961-08     the bytes the two layouts proposed would add to a page

STYLE (keep it):
 1. The rows have the form of indicators/<id>.yaml (notes/guide/indicators.md): p, first, released, source, chg; now, chg_now,
    yoy_now. They are kept in sources/foreign-indicators/ until the owner approves a layout: the build and check read
    every file in indicators/, and check fails on a series without a place and a statement there.
 2. 'now' is what FRED gives today (its public CSV downloads: no key). ALFRED's first copy of these series is of 2011 or later, so
    it cannot give a figure as first reported: 'first' is left out until it has been read from a page.
 3. A gap is never filled. A month FRED leaves blank has no row, and no change is worked out across it. A gap not
    declared below (GAPS) stops the script, as does a series that begins later than declared (STARTS).
 4. A bank rate from FRED is held against the page read (READ, below) month by month, and one that differs stops the
    script. WITHHELD names the FRED series left out for that reason. Those countries have only the figure read.
 5. 'first' is a table's newest month only: the earlier months it prints were first printed in earlier issues.
 6. Changes: prices and production, percent on the month and on the year; unemployment rates and bank rates, points;
    persons out of work and reserves, the difference in the series' own unit.
"""
import os
import sys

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
    SERIES[f'{_c}-cpi'] = (f'{ISO[_c]}CPIALLMINMEI', '2015=100', 'pct', 'OECD, consumer price index, all items, not seasonally adjusted')
    SERIES[f'{_c}-industrial-production'] = (f'{ISO[_c]}PROINDMISMEI', '2015=100', 'pct',
                                             'OECD, production in industry except construction, seasonally adjusted')
    SERIES[f'{_c}-reserves'] = (f'TRESEG{ISO2[_c]}M052N', 'millions of dollars', 'diff',
                                'IMF, reserves excluding gold, not seasonally adjusted')
SERIES.update({
    'uk-unemployment': ('AURUKM', 'percent', 'pts', 'Bank of England, Three Centuries of Macroeconomic Data, unemployment rate, seasonally adjusted'),
    'frg-unemployment': ('LMUNRLTTDEM647S', 'persons', 'diff', 'OECD, registered unemployed, seasonally adjusted'),
    'france-unemployment': ('LMUNRLTTFRM647S', 'persons', 'diff', 'OECD, registered unemployed, seasonally adjusted'),
    'japan-unemployment': ('LRUNTTTTJPM156S', 'percent', 'pts', 'OECD, unemployment rate, ages 15 and over, seasonally adjusted'),
    'canada-unemployment': ('LRUNTTTTCAM156S', 'percent', 'pts', 'OECD, unemployment rate, ages 15 and over, seasonally adjusted'),
    # Italy: FRED has no monthly unemployment series that begins before 1970
    'uk-discount-rate': ('INTDSRGBM193N', 'percent', 'pts', 'IMF, discount rate'),
    'japan-discount-rate': ('INTDSRJPM193N', 'percent', 'pts', 'IMF, discount rate'),
    'italy-discount-rate': ('INTDSRITM193N', 'percent', 'pts', 'IMF, discount rate'),
    'frg-discount-rate': (None, 'percent', 'pts', None),
    'france-discount-rate': (None, 'percent', 'pts', None),        # FRED has no discount rate for France after 1940
    'canada-discount-rate': (None, 'percent', 'pts', None),
})
STARTS = {'canada-industrial-production': '1961-01', 'italy-discount-rate': '1964-01'}      # the rest hold Jan. 1960
GAPS = {'france-unemployment': ['1968-05']}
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
        if kind == 'pct' and cur.get(before(p, 12)) is not None:
            r['yoy_now'] = change('pct', v, cur[before(p, 12)])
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
    now = {k: r.pop(k) for k in ('now', 'chg_now') if k in r}
    r.update(first=rate[p], released=READ['issue'], chg=round(rate[p] - rate[before(p)], 2), unit='percent',
             source=READ['source'], **now)
    return rows


def fetch(fred):
    _, rows = csv_get(f'{FRED_CSV}id={fred}&cosd=1959-01-01&coed={LAST}-01')
    return {r[0][:7]: num(r[1]) for r in rows}


def make(sid, get=fetch):
    country, measure = sid.split('-', 1)
    fred, unit, kind, label = SERIES[sid]
    rows, now = [], None
    if fred:
        cur = get(fred)
        if measure == 'discount-rate' and disagree(country, cur):
            raise SystemExit(f'{sid}: {fred} differs from the page read: {disagree(country, cur)}')
        rows = rows_now(sid, cur, unit, kind)
        now = {'label': label, 'unit': unit, 'source': f'FRED {fred}',
               'url': f'https://fred.stlouisfed.org/series/{fred}'}
    d = {'id': sid, 'name': f'{MEASURE[measure]}, {COUNTRY[country]}', 'freq': 'M', 'change': kind, 'then': None, 'now': now}
    if measure == 'discount-rate':
        rows = add_read(country, rows)
        d['kind'] = 'rate'
        d['then'] = {'label': 'Federal Reserve Bulletin: central bank rate for discounts and advances to commercial banks, '
                              'in effect at the end of the month', 'unit': 'percent'}
    if sid in GAPS:
        d['gaps'] = GAPS[sid]
    d['rows'] = rows
    return d


HEAD = ('# Generated by tools/indicators/make_foreign.py. Edit the script, not this file. Not shown on the site.\n'
        '# p: month; first: as first printed (released: the issue; source: table and page), absent where not yet read;\n'
        '# now, chg_now, yoy_now: as given today. gaps: months the source leaves blank.\n')


def main(only=None):
    os.makedirs(OUT, exist_ok=True)
    for sid in only or SERIES:
        d = make(sid)
        body = yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=200, default_flow_style=None)
        with open(os.path.join(OUT, sid + '.yaml'), 'w', encoding='utf-8') as f:
            f.write(HEAD + body)
        print(sid, len(d['rows']))


# ---------------------------------------------------------------- one month, for the layout proposal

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
    if unit == '2015=100':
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
            t = text(d, next((r for r in d['rows'] if r['p'] == p), None)) if d else '—'
            if t == '—' and m == 'discount-rate' and p in read_rates(c):
                t = f'{read_rates(c)[p]:.2f}% (the page read)'
            line.append((c, t))
        out.append((m, line))
    return out


def layout_full(p):
    """Choice 1: a table by measure, a row a country, in the four columns of the calendar's indicators table."""
    lab = f"{'Jan. Feb. Mar. Apr. May June July Aug. Sept. Oct. Nov. Dec.'.split()[int(p[5:7]) - 1]} {p[:4]}"
    h = ['<table class="ind-mc"><thead><tr><th>Indicator</th><th>As first reported</th><th>Released</th><th>Today</th></tr></thead><tbody>']
    for m, line in month(p):
        h.append(f'<tr class="g"><th colspan="4">{MEASURE[m]}</th></tr>')
        for c, t in line:
            sid = f'{c}-{m}'
            src = SERIES.get(sid, (None,))[0]
            # the cells as the calendar writes them, a figure as long as today's standing for the one as first reported
            h.append(f'<tr><td class="iname"><a href="#ind-cal{p}-{sid}">{COUNTRY[c]}</a> <span class="per" onclick="">{lab}</span></td>'
                     f'<td><span title="Federal Reserve Bulletin, Oct. 1961, p. 1266">{t}</span></td><td class="rel">Sept. 1961</td>'
                     f'<td><span title="FRED {src}">{t}</span></td></tr>')
    return ''.join(h) + '</tbody></table>'


def layout_short(p):
    """Choice 2: a line a country, today's figures alone, no changes."""
    got = {m: dict(line) for m, line in month(p)}
    h = ['<table class="ind-one"><thead><tr><th>Country</th>' + ''.join(f'<th>{x}</th>' for x in MEASURE.values()) + '</tr></thead><tbody>']
    for c in COUNTRY:
        h.append(f'<tr><td class="iname"><a href="#ind-cal{p}-{c}">{COUNTRY[c]}</a></td>'
                 + ''.join(f'<td>{got[m][c].split(", ")[0]}</td>' for m in MEASURE) + '</tr>')
    return ''.join(h) + '</tbody></table>'


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--show' in a:
        for m_, line_ in month(a[a.index('--show') + 1]):
            print(MEASURE[m_])
            for c_, t_ in line_:
                print('   ', COUNTRY[c_] + ':', t_)
    elif '--size' in a:
        for f_ in (layout_full, layout_short):
            print(f_.__name__, len(f_(a[a.index('--size') + 1]).encode()), 'bytes')
    else:
        main(a[a.index('--only') + 1].split(',') if '--only' in a else None)
