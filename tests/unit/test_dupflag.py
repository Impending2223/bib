"""merge.find_duplicates on calendar entries: near-identical wording on one day flags; a shared thread alone does not
(the owner, Dec. 16, 2026; notes/workflow-trial.md)."""
from bib import merge


class Lst:
    kind = 'calendar'
    key = 'cal'

    def __init__(self, entries):
        self._e = entries

    def entries(self):
        return [(None, e) for e in self._e]


OLD = {'id': 'cal.1961-02-08.cuba', 'date': '1961-02-08', 'thread': 'cuba',
       'c': 'Kennedy meets his advisers on the plan to land exiles in Cuba; no decision is taken.'}


def flags(e):
    return merge.find_duplicates(None, Lst([OLD]), e)


def test_same_wording_same_day_flags():
    e = dict(OLD, id='cal.1961-02-08.cuba-2', c='Kennedy meets his advisers on the plan to land exiles in Cuba; no decision taken.')
    assert flags(e) == [OLD['id']]


def test_same_wording_other_thread_flags():
    e = dict(OLD, id='cal.1961-02-08.cold-war', thread='cold-war')
    assert flags(e) == [OLD['id']]


def test_same_thread_different_act_does_not_flag():
    e = dict(OLD, id='cal.1961-02-08.cuba-2', c='Castro speaks in Havana on the sugar harvest and the militia.')
    assert flags(e) == []


def test_other_day_never_flags():
    e = dict(OLD, id='cal.1961-02-09.cuba', date='1961-02-09')
    assert flags(e) == []
