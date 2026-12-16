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


def test_numbers_and_words():
    line = "Feb. 14: 71 percent of the people; 1,500 men, 1961; Mar. 5–8"
    assert nounflag.numbers(line, True) == {"14", "71", "1500", "1961"}
    assert nounflag.numbers(line, False) == {"71", "1500"}
    assert nounflag.words("Rolling Thunder pilots strike north of the parallel for the first time.") == \
        {"pilots", "strike", "north", "parallel", "time"}
    assert nounflag.overlap({"a", "b"}, {"a", "c", "d"}) == 0.5
