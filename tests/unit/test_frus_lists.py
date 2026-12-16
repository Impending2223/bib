import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "daybook"))
import frus_lists  # noqa: E402


def rows(counts):
    out = []
    for day, k in counts:
        out += [{"date": day, "key": "%s-%d" % (day, i)} for i in range(k)]
    return out


def test_whole_days_and_all_rows():
    r = rows([("1961-02-%02d" % d, k) for d, k in [(1, 9), (2, 8), (3, 7), (4, 8), (5, 2), (6, 13), (7, 9), (8, 9)]])
    lists = frus_lists.split(r, 3)
    assert len(lists) == 3
    assert sum(len(x) for x in lists) == len(r)
    days = [{x["date"] for x in l} for l in lists]
    assert not (days[0] & days[1]) and not (days[1] & days[2])


def test_never_fewer_lists_than_asked_when_days_allow():
    r = rows([("1961-02-01", 30), ("1961-02-02", 1), ("1961-02-03", 1)])
    assert len(frus_lists.split(r, 3)) == 3


def test_sizes_near_equal():
    r = rows([("1961-02-%02d" % d, 7) for d in range(1, 29)])
    sizes = [len(x) for x in frus_lists.split(r, 6)]
    assert max(sizes) - min(sizes) <= 7
