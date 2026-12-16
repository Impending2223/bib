import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import nounflag  # noqa: E402


def test_nouns():
    assert nounflag.nouns("The convention, Feb. 7: Unruh's motion; *Pravda* attacks Hammarskjöld in Léopoldville.") == \
        {"unruh", "pravda", "hammarskjold", "leopoldville"}


def test_cost():
    a = {"id": "a", "date": "1961-02-07", "thread": "t", "c": "Rusk sees Gromyko."}
    b = {"id": "b", "date": "1961-02-07", "thread": "u", "c": "Gromyko answers."}
    c = {"id": "c", "date": "1961-02-07", "thread": "t", "c": "Nothing named."}
    test = dict(nounflag.tests(set()))["nouns>=1"]
    assert nounflag.cost(test, {"a": a}, {"1961-02-07": [a, b, c]}) == (1, 1)
