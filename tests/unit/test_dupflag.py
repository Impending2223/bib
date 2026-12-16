"""merge.find_duplicates on calendar entries: the same date and the same matter (half the proper nouns shared, or a
number; tools/bib/nouns.py) flags; a shared thread alone does not (the owner, Dec. 16, 2026; notes/workflow-trial.md)."""
from bib import merge, nouns


class Lst:
    kind = 'calendar'
    key = 'cal'

    def __init__(self, entries):
        self._e = entries

    def entries(self):
        return [(None, e) for e in self._e]


OLD = {'id': 'cal.1961-02-08.cuba', 'date': '1961-02-08', 'thread': 'cuba',
       'c': 'Kennedy meets Bissell, Rusk and Berle on the plan to land exiles in Cuba; no decision is taken.'}


def flags(e):
    return merge.find_duplicates(None, Lst([OLD]), e)


def test_same_names_other_words_flags():
    e = dict(OLD, id='cal.1961-02-08.cuba-2', thread='cold-war', c='Bissell puts the Cuba plan to Kennedy; Rusk and Berle object.')
    assert flags(e) == [OLD['id']]


def test_shared_number_flags():
    a = dict(OLD, c='The Harris Survey: 71 percent of the American people ready to fight on.')
    b = dict(OLD, id='cal.1961-02-08.cuba-2', c='A poll: 71 percent agree on the need to hold the line.')
    assert merge.find_duplicates(None, Lst([a]), b) == [a['id']]


def test_same_thread_other_matter_does_not_flag():
    e = dict(OLD, id='cal.1961-02-08.cuba-2', c='Castro speaks in Havana on the sugar harvest and the militia.')
    assert flags(e) == []


def test_other_day_never_flags():
    e = dict(OLD, id='cal.1961-02-09.cuba', date='1961-02-09')
    assert flags(e) == []


def test_nouns_and_numbers():
    assert nouns.nouns("The Committee met; Unruh's motion failed in Léopoldville.") == {'committee', 'unruh', 'leopoldville'}
    assert nouns.numbers("Feb. 14: 71 percent; 1,500 men; 1961; Mar. 5–8") == {'71', '1500'}
    assert nouns.overlap(frozenset(), frozenset({'a'})) == 0.0
