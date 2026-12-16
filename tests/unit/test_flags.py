import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import flags  # noqa: E402

TEXT = """cal.1961-02-04.burma-2   lists/cal/196102.yaml:10
  duplicate from 2026-12-16-frus-1961-02-1: of cal.1961-02-04.burma
cal.1961-02-04.burma-3   lists/cal/196102.yaml:20
  duplicate from 2026-12-16-frus-1961-02-1: of cal.1961-02-04.burma, cal.1961-02-04.burma-2
89 conflicts
"""


def test_parse():
    f = flags.parse(TEXT)
    assert f == {"cal.1961-02-04.burma-2": ["cal.1961-02-04.burma"],
                 "cal.1961-02-04.burma-3": ["cal.1961-02-04.burma", "cal.1961-02-04.burma-2"]}


def test_high_level():
    assert flags.high_level([3, 3, 4, 5, 8] * 20) == 3
    assert flags.high_level([10] * 19 + [1]) == 10
    assert flags.high_level([]) == 0


def test_old_flag():
    from bib import merge
    a = {"date": "1961-02-04", "thread": "burma", "c": "One thing."}
    assert flags.old_flag(a, {"date": "1961-02-04", "thread": "burma", "c": "Another."}, merge)
    assert not flags.old_flag(a, {"date": "1961-02-05", "thread": "burma", "c": "One thing."}, merge)
    assert not flags.old_flag(a, {"date": "1961-02-04", "thread": "laos", "c": "Quite different words here."}, merge)


def test_new_flag():
    from bib import merge
    a = {"date": "1961-02-04", "thread": "burma", "c": "One thing happened in Rangoon today."}
    b = dict(a, c="Something else entirely, in another city.")
    assert flags.old_flag(a, b, merge) and not flags.new_flag(a, b, merge)
    assert flags.new_flag(a, dict(a, thread="laos"), merge)
