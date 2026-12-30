"""tools/indicators/make_foreign.py: gaps stay gaps, a bank rate is held to the page read, and only a table's newest month is 'first'."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'indicators'))
argv, sys.argv = sys.argv, ['make_foreign.py']            # make_indicators reads its arguments as it loads
import make_foreign as mf                                 # noqa: E402
sys.argv = argv


def full(v=100.0, **other):
    d = {p: v for p in mf.months('1959-01', mf.LAST)}
    d.update({k.replace('_', '-').lstrip('m'): x for k, x in other.items()})
    return d


def test_changes_on_the_month_and_the_year():
    d = mf.make('uk-cpi', lambda _: full(m1961_08=102.0))
    r = {x['p']: x for x in d['rows']}
    assert len(r) == 121
    assert r['1961-08'] == {'p': '1961-08', 'now': 102.0, 'chg_now': 2.0, 'yoy_now': 2.0}
    assert r['1961-09']['chg_now'] == -2.0
    assert not any('first' in x for x in d['rows'])


def test_a_declared_gap_has_no_row_and_no_change_across_it():
    d = mf.make('france-unemployment', lambda _: full(200000.0, m1968_05=None))
    r = {x['p']: x for x in d['rows']}
    assert '1968-05' not in r and 'chg_now' not in r['1968-06'] and d['gaps'] == ['1968-05']
    assert isinstance(r['1968-06']['now'], int)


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
    assert d['now'] is None and [(x['p'], x['first']) for x in d['rows']] == [('1961-09', 3.0)]


def test_the_files_kept_are_whole():
    data = mf.load()
    assert len(data) == 29
    for sid, d in data.items():
        ps = [r['p'] for r in d['rows']]
        assert d['id'] == sid and ps == sorted(set(ps)) and mf.FIRST <= ps[0] and ps[-1] <= mf.LAST
        assert all(r.get('source') and r.get('released') for r in d['rows'] if 'first' in r)
