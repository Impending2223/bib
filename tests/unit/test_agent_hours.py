import importlib.util
import os

SPEC = importlib.util.spec_from_file_location('hours', os.path.join(
    os.path.dirname(__file__), '..', '..', 'tools', 'agents', 'hours.py'))
hours = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(hours)


def test_a_long_gap_counts_as_ten_minutes():
    assert hours.worked([0, 1800 + 60, 60]) == (60 + 600) / 3600


def test_kinds():
    assert [hours.kind(w) for w in ('Merge CQ, Nov. 29', 'Re-check FRUS Mar 1961', 'FRUS Sept 1961 list 5')] == [
        'merge', 'check', 'read']
