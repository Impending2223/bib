"""tools/keepdups.py: which duplicate flags one patch's merge settles as distinct."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from tools.keepdups import flagged


class Lst:
    def __init__(self, entries):
        self._e = entries

    def entries(self):
        return [(None, e) for e in self._e]


class Series:
    def __init__(self, entries):
        self.lists = {'cal': Lst(entries)}


def test_flags_of_the_patch_only():
    es = [
        {'id': 'a', 'conflict': [{'kind': 'duplicate', 'of': ['x'], 'from': 'small-readings-y9'}]},
        {'id': 'b', 'conflict': [{'kind': 'duplicate', 'of': ['x'], 'from': '2026-12-10-small-readings-y9.yaml'}]},
        {'id': 'c', 'conflict': [{'kind': 'duplicate', 'of': ['x'], 'from': 'small-readings-y10'}]},
        {'id': 'd', 'conflict': [{'kind': 'duplicate', 'of': ['x'], 'from': 'small-readings-y9'},
                                 {'field': 'n', 'ours': 'p', 'theirs': 'q', 'base': 'r', 'from': 'small-readings-y9'}]},
        {'id': 'e'},
    ]
    assert flagged(Series(es), '2026-12-10-small-readings-y9') == ['a', 'b']
