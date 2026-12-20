"""tools/threads/turkey_parent.py: Turkey takes the old Turkish thread's entries outside the coup's months."""
import importlib.util
import os

P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "tools", "threads",
                 "turkey_parent.py")
spec = importlib.util.spec_from_file_location("turkey_parent", P)
tp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tp)


def test_outside_the_coups_months_to_turkey():
    assert tp.refile({"date": "1960-05-27", "thread": "turkey-1960-coup"}) is None
    assert tp.refile({"date": "1961-11-20", "thread": "turkey-1960-coup", "also": ["europe-and-the-alliance"]}) == (
        "turkey", ["europe-and-the-alliance"])
    assert tp.refile({"date": "1960-10", "thread": "cento", "also": ["turkey-1960-coup"]}) == ("cento", ["turkey"])
    assert tp.refile({"date": "1961", "thread": "turkey-1960-coup", "also": ["turkey"]}) == ("turkey", [])
    assert tp.refile({"date": "1961-02-03", "thread": "britain"}) is None
