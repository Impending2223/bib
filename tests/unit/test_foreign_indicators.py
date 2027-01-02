"""tools/indicators/make_foreign.py: gaps stay gaps, a bank rate is held to the page read, and only a table's newest month is 'first'."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'indicators'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools'))
argv, sys.argv = sys.argv, ['make_foreign.py']            # make_indicators reads its arguments as it loads
import make_foreign as mf                                 # noqa: E402
sys.argv = argv


def full(v=100.0, **other):
    d = {p: v for p in mf.months('1956-01', '1971-12')}
    d.update({k.replace('_', '-').lstrip('m'): x for k, x in other.items()})
    return d


def test_changes_on_the_month_and_the_year():
    d = mf.make('uk-cpi', lambda _: {p: v / 4 for p, v in full(m1961_08=102.0).items()})      # on its base years' mean
    r = {x['p']: x for x in d['rows']}
    assert len(r) == 121
    assert r['1961-08'] == {'p': '1961-08', 'now': 102.0, 'chg_now': 2.0, 'yoy_now': 2.0}
    assert r['1961-09']['chg_now'] == -2.0
    assert not any('first' in x for x in d['rows'])


def test_a_declared_gap_has_no_row_and_no_change_across_it():
    d = mf.make('france-unemployment', fred(m1968_05=None))
    r = {x['p']: x for x in d['rows']}
    assert '1968-05' not in r and 'chg_now' not in r['1968-06'] and d['gaps'] == ['1968-05']
    assert r['1968-06']['now'] == 1.0 and r['1968-06']['count'] == 200000 and r['1969-04']['yoy_now'] == 0.0


def fred(**other):
    """FRED's series for unemployment: 200,000 registered of a labor force of 20m, 300,000 out of work by the survey."""
    year = lambda v: {f'{y}-01': v for y in range(1956, 1972)}
    return lambda sid: (full(200000.0, **other) if sid.startswith('LMUN') else
                        {**year(300000.0), '1967-01': 360000.0} if sid.startswith('LFUN') else year(20000000.0))


def test_the_labor_force_stands_at_mid_year_and_runs_straight_between():
    lf = {'1962-01': 100.0, '1963-01': 112.0, '1964-01': 124.0}
    assert mf.force(lf, '1962-12') == 105.5 and mf.force(lf, '1963-01') == 106.5
    assert sum(mf.force(lf, f'1963-{m:02d}') for m in range(1, 13)) / 12 == 112.0


def test_the_survey_rate_is_spread_so_each_year_averages_to_its_own():
    d = mf.make('france_survey-unemployment', fred(m1968_05=None, m1967_12=260000.0))
    r = {x['p']: x['now'] for x in d['rows']}
    of = lambda y: [v for p, v in r.items() if p[:4] == y]
    assert abs(sum(of('1967')) / 12 - 1.8) < 0.01 and abs(sum(of('1966')) / 12 - 1.5) < 0.01 and '1968-05' not in r
    assert abs(r['1967-01'] - r['1966-12']) < 0.1                                # no step at the new year
    assert r['1967-12'] > r['1967-11'] * 1.2                                     # the registered rate's own movement kept


def test_reserves_in_months_of_imports():
    def get(sid):
        if sid.startswith('WB:TM'):
            return {'1960-01': 12e9, '1961-01': 24e9, **{f'{y}-01': 24e9 for y in range(1962, 1972)}}
        if sid.startswith('WB:FI'):
            return {f'{y}-01': 6e9 for y in range(1960, 1971)}
        return full(1e9) if sid.startswith('XTIM') else full(3000.0)
    uk = {x['p']: x for x in mf.make('uk-reserves', get)['rows']}
    assert uk['1960-01']['cover'] == 3.0 and 'cover_est' not in uk['1960-01']
    fr = {x['p']: x for x in mf.make('france-reserves', get)['rows']}
    assert 'cover' not in fr['1960-11'] and fr['1960-12']['cover'] == 3.0                     # no yearly figure for 1959
    assert fr['1961-06']['cover'] == 2.0 and fr['1961-06']['cover_est'] and 'cover_est' not in fr['1961-12']
    gold = mf.make('france_gold-reserves', get)
    assert len(gold['rows']) == 10 and gold['rows'][1] == {'p': '1961-12', 'now': 6000.0, 'cover': 3.0}


def test_december_has_a_line_with_the_gold():
    june, dec = (_month(p).split('>Reserves')[1].split('>Rate<')[0] for p in ('1963-06', '1963-12'))
    assert 'with gold' not in june and '3.2 <span class="u">mo.</span>' in june and '2.8 <span class="u">mo. est.</span>' in june
    assert dec.count('with gold') == 6 == dec.count('<tr class="on">') and dec.count('France') == 1


def test_italy_has_a_rate_a_year():
    d = mf.make('italy-unemployment', fred())
    assert d['freq'] == 'A' and len(d['rows']) == 11 and d['rows'][7] == {'p': '1967', 'now': 1.8, 'yoy_now': 0.3}


def test_an_undeclared_gap_or_a_late_start_stops_the_script():
    with pytest.raises(SystemExit, match='1963-04'):
        mf.make('uk-cpi', lambda _: full(m1963_04=None))
    with pytest.raises(SystemExit):
        mf.make('canada-industrial-production', lambda _: full())     # declared to begin in Jan. 1961


def test_a_bank_rate_that_differs_from_the_page_stops_the_script():
    page = mf.read_rates('japan')
    good = {**full(7.3), **page}
    d = mf.make('japan-discount-rate', lambda _: good)
    r = {x['p']: x for x in d['rows']}
    assert r['1961-09']['first'] == 7.3 and r['1961-09']['chg'] == 0.36 and r['1961-09']['released'] == '1961-10'
    assert [p for p in r if 'first' in r[p]] == ['1961-09']
    with pytest.raises(SystemExit, match='differs from the page'):
        mf.make('japan-discount-rate', lambda _: {**good, '1961-03': 7.57})


def test_a_country_without_a_series_has_only_the_figure_read():
    d = mf.make('frg-discount-rate', lambda _: pytest.fail('no FRED series to ask'))
    r = {x['p']: x for x in d['rows']}
    assert d['now'] is None and [(p, r[p]['first']) for p in r if 'first' in r[p]] == [('1961-09', 3.0)]
    assert r['1960-11']['printed'] == 4.0 and r['1960-11']['chg_printed'] == -1.0 and 'printed' not in r['1961-09']


# ---------------------------------------------------------------- tools/bib/abroad.py: the calendar's table

@pytest.fixture(autouse=True)
def _the_files(monkeypatch):
    from bib import abroad
    monkeypatch.setattr(abroad, 'DIR', mf.OUT)


def _month(p, change=None):
    from bib import abroad
    data = abroad.load()
    if change:
        change(data)
    rows = [(sid, data[sid], r) for sid in abroad.SERIES for r in data[sid]['rows'] if r['p'] == p]
    return abroad.table(rows, int(p[:4]), lambda sid: '#' + sid)


def test_the_table_leaves_out_what_there_is_no_figure_for():
    h = _month('1961-08')
    assert 'As first reported' not in h and 'Released' not in h                 # no vacant columns
    assert h.count('>Italy<') == 4 and h.count('>Canada<') == 5
    assert 'Aug. 1961 (1957–59=100)' in h and 'Aug. 1961 (1963=100)' in h and '>3.00%<' in h     # the Bulletin's rate, no change
    u = h.split('>Unemployment<')[1].split('>Reserves')[0]
    assert [x in u for x in ('France <span class="u">registered</span>', '</button><span class="u">survey (est.)</span>',
                             'Italy <span class="u">1961 average</span>')] == [True] * 3
    assert u.count('France') == 1 and u.count('<tr class="on">') == 1             # named once, no rule between its lines
    assert '185,000 registered">0.69%</span></td><td class="abn">+0.01 pt</td>' in u and 'persons' not in h
    assert 'data-p="1961"' in u                                               # Italy's chart marks the year
    assert '>Canada<' not in _month('1960-08').split('Industrial production')[1].split('Unemployment')[0]


def test_a_figure_first_reported_brings_its_columns():
    def add(data):
        r = next(x for x in data['abroad-reserves']['rows'] if x['p'] == '1961-08')['by']['uk']
        r.update(first=1400.0, unit='millions of dollars', released='1961-10', source='a page')
    h = _month('1961-08', add)
    assert h.count('As first reported') == 1 and '$1.40bn' in h and 'Oct. 1961' in h


def test_a_first_figure_needs_its_issue():
    from bib import abroad
    data = abroad.load()
    assert abroad.problems(data) == []
    data['abroad-cpi']['rows'][0]['by']['uk']['first'] = 1.0
    assert len(abroad.problems(data)) == 1


def test_the_files_kept_are_whole():
    data = mf.load()
    assert len(data) == 37
    for sid, d in data.items():
        ps = [r['p'] for r in d['rows']]
        assert d['id'] == sid and ps == sorted(set(ps)) and mf.FIRST[:len(ps[0])] <= ps[0] and ps[-1] <= mf.LAST
        assert all(r.get('source') and r.get('released') for r in d['rows'] if 'first' in r)
