"""merge.py: three_way's branches and merge_entry_lists.

Generated once from the code's behaviour on Nov. 19, 2026 (tests/README.md): each row pins what the function returned
then. A row that fails is a change of behaviour: a regression, or a fix to be read and the row rewritten with it.
"""
import pytest

from bib import cuts, merge, store

THREE_WAY = [
    ('same both', {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}),
    ('only theirs changed', {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'theirs', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'theirs', 'n': 'N', 'tags': ['a']}),
    ('only ours changed', {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'ours', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'ours', 'n': 'N', 'tags': ['a']}),
    ('both changed alike', {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'x', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'x', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'x', 'n': 'N', 'tags': ['a']}),
    ('both changed apart', {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'ours', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'theirs', 'n': 'N', 'tags': ['a']}, {'id': 'e',
 'c': 'ours',
 'n': 'N',
 'tags': ['a'],
 'conflict': [{'field': 'c', 'ours': 'ours', 'theirs': 'theirs', 'base': 'base', 'from': 'p'}]}),
    ('no base, theirs adds', None, {'id': 'e', 'c': 'x'}, {'id': 'e', 'c': 'x', 'r': 'R'}, {'id': 'e', 'c': 'x', 'r': 'R'}),
    ('no base, ours adds', None, {'id': 'e', 'c': 'x', 'r': 'R'}, {'id': 'e', 'c': 'x'}, {'id': 'e', 'c': 'x', 'r': 'R'}),
    ('no base, differ', None, {'id': 'e', 'c': 'x'}, {'id': 'e', 'c': 'y'}, {'id': 'e', 'c': 'x', 'conflict': [{'field': 'c', 'ours': 'x', 'theirs': 'y', 'base': None, 'from': 'p'}]}),
    ('theirs removes', {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'tags': ['a']}),
    ('tags union', {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a', 'b']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a', 'c']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a', 'b', 'c']}),
    ('tags removed by theirs', {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': []}, {'id': 'e', 'c': 'base', 'n': 'N'}),
    ('conflicts carried', {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a'], 'conflict': [{'field': 'n', 'from': 'p'}]}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a'], 'conflict': [{'field': 'n', 'from': 'p'}]}),
    ('unknown field', {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a']}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a'], 'zz': 1}, {'id': 'e', 'c': 'base', 'n': 'N', 'tags': ['a'], 'zz': 2}, {'id': 'e',
 'c': 'base',
 'n': 'N',
 'tags': ['a'],
 'conflict': [{'field': 'zz', 'ours': 1, 'theirs': 2, 'base': None, 'from': 'p'},
              {'field': 'zz', 'ours': 1, 'theirs': 2, 'base': None, 'from': 'p'}],
 'zz': 1}),
]
ENTRY_LISTS = [
    ('theirs adds after', [{'id': 'a'}, {'id': 'b'}], [{'id': 'a'}, {'id': 'b'}], [{'id': 'a'}, {'id': 't'}, {'id': 'b'}], [{'id': 'a'}, {'id': 't'}, {'id': 'b'}]),
    ('ours deletes unchanged', [{'id': 'a'}, {'id': 'b'}], [{'id': 'a'}], [{'id': 'a'}, {'id': 'b'}], [{'id': 'a'}]),
    ('theirs deletes changed', [{'id': 'a', 'c': '1'}], [{'id': 'a', 'c': '2'}], [], [{'id': 'a', 'c': '2', 'conflict': [{'kind': 'deleted-by-theirs', 'from': 'p'}]}]),
    ('ours deletes, theirs changed', [{'id': 'a', 'c': '1'}], [], [{'id': 'a', 'c': '2'}], [{'id': 'a', 'c': '2', 'conflict': [{'kind': 'deleted-by-ours', 'from': 'p'}]}]),
    ('both add', [], [{'id': 'o'}], [{'id': 't'}], [{'id': 't'}, {'id': 'o'}]),
]


@pytest.mark.parametrize("name,base,ours,theirs,want", THREE_WAY)
def test_three_way(name, base, ours, theirs, want):
    assert merge.three_way(base, ours, theirs, "p") == want


@pytest.mark.parametrize("name,base,ours,theirs,want", ENTRY_LISTS)
def test_merge_entry_lists(name, base, ours, theirs, want):
    assert merge.merge_entry_lists(base, ours, theirs, "p") == want


# cut_from goes with the cuts it was made with (cuts.py, STYLE 4): 53 entries had a number live and said to be cut
CUT_BASE = {"id": "cal.1961-01-01.x", "date": "1961-01-01", "c": "One. Two."}
WHOLE = {**CUT_BASE, "c": "One. Two.{1} Ours.{2}", "src": {"c": "a", "rows": ["w.a 1: 1"]}}
HALVES = {**CUT_BASE, "c": "One.{3} Two.{4}", "cut_from": {"3": "1", "4": "1"}, "src": {"c": "b", "rows": ["w.b 2: 3"]}}


def _three(ours, theirs, base=CUT_BASE):
    return merge.three_way(*(store.normalize_entry(dict(x)) for x in (base, ours, theirs)), "p")


@pytest.mark.parametrize("ours,theirs", [(WHOLE, HALVES), (HALVES, WHOLE)])
def test_a_line_cut_on_one_side_keeps_its_own_cut_from(ours, theirs):
    e = _three(ours, theirs)
    assert e.get("cut_from") == ours.get("cut_from") and not cuts.live_olds(e)
    c = next(c for c in e["conflict"] if c["field"] == "cut_from")
    assert (c["ours"], c["theirs"]) == (ours.get("cut_from"), theirs.get("cut_from"))


def test_cut_from_alone_joins_with_no_conflict():
    e = _three(CUT_BASE, HALVES)
    assert e["cut_from"] == {"3": "1", "4": "1"} and "conflict" not in e


class _Series:
    """One entry, for merge.resolve and op_edit."""
    def __init__(self, e):
        self.sec = type("Sec", (), {"entries": [e]})()
        self.lst = type("Lst", (), {"kind": "calendar"})()

    def get(self, eid):
        return self.lst, self.sec, self.sec.entries[0]

    def save_section(self, sec):
        pass


@pytest.mark.parametrize("take,want", [("ours", None), ("theirs", {"3": "1", "4": "1"})])
def test_resolve_takes_the_line_with_its_cut_from(take, want):
    s = _Series(_three(WHOLE, HALVES))
    merge.resolve(s, "cal.1961-01-01.x", take)
    e = s.sec.entries[0]
    assert "conflict" not in e and e.get("cut_from") == want and not cuts.live_olds(e)


def test_a_line_put_back_without_a_base_drops_the_cut_from_it_undoes():
    s = _Series(store.normalize_entry(dict(HALVES)))
    merge.op_edit(s, {"id": "cal.1961-01-01.x", "set": {"c": "One. Two.{1}"}}, "p", merge.Report(), set())
    e = s.sec.entries[0]
    assert e["cuts"] == [[9, "1"]] and "cut_from" not in e
