"""STYLE: the test of tools/hammarskjold/hs_units.py. Reads only.

    python3 -I tools/hammarskjold/hs_units_test.py                 the checks on made-up entries
    python3 -I tools/hammarskjold/hs_units_test.py TSV             also: the listing of the tree at HEAD must equal TSV
                                                               (the 1,369 entries of Dec. 17, 2026), if the tree is
                                                               still at the state that made it
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hs_units as h


def ent(i, date, cw, pages, y=True):
    return dict(id=i, file='x', date=date, cw=cw, files=sorted({f for f, p in pages}), pages=set(pages),
                y=['p'] if y else [])


def main():
    assert h.pages_of('see file pp. 3-5, 9') == {3, 4, 5, 9}
    assert h.pages_of('file p. 7') == {7}
    assert h.pages_of('file pp. 1-90') == set()
    assert h.pages_of('no pages') == set()
    assert h.file_key('559/7000001') > h.file_key('555/7000053') > h.file_key('552/7000048')
    ents = {
        'a': ent('a', '1960', 10, [('552/7000048', 5)]),
        'b': ent('b', '1960-02', 120, [('555/7000003', 2), ('555/7000003', 3), ('555/7000030', 1)]),
        'c': ent('c', '1960-03', 30, [('559/7000004', 105)]),
        'd': ent('d', '1960-04', 40, [('559/7000004', 106), ('559/7000004', 4)]),
        'e': ent('e', '1960-05', 50, [('559/7000004', 150)]),
        'f': ent('f', '1960-06', 60, [('559/7000005', 8)]),
        'g': ent('g', '1960-07', 70, [('555/7000040', 8)], y=False),
        'h': dict(id='h', file='x', date='1960', cw=5, files=['554/7000001'], pages=set(), y=['p']),
    }
    out, r, home = h.units(ents)
    u = {o['name'][0] if o['name'][1] == ' ' else o['name'][:2]: o for o in out}
    assert u['A']['ids'] == ['a'] and home['h'] == '554/7000001'  # no pinned page: in no unit
    assert u['B']['ids'] == ['b'] and u['B']['over'] == 1 and u['B']['words'] == 120
    assert u['G']['ids'] == ['c', 'd'] and u['H']['ids'] == ['e'] and u['I']['ids'] == ['f']
    assert sum(o['n'] for o in out) == 6
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'o.tsv')
        h.write_tsv(p, out, r, home)
        rows = open(p).read().splitlines()
        assert rows[0].startswith('unit\tid') and len(rows) == 7
    if len(sys.argv) > 1:
        ents = h.scan()
        out, r, home = h.units(ents)
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'o.tsv')
            h.write_tsv(p, out, r, home)
            assert open(p).read() == open(sys.argv[1]).read(), 'listing differs from ' + sys.argv[1]
    print('ok')


main()
