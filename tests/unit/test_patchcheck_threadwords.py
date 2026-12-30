"""patchcheck.py STYLE 23: the threads an added entry's words call for are suggested, and nothing is written."""
import copy

from bib import patchcheck, store


def test_suggested_and_never_written():
    series = store.Series()
    lst = series.lists["cal"]
    e = next(x for _, x in lst.entries() if not x["id"].startswith("cal.thread.") and x.get("thread") in lst.threads())
    e["c"] = "Steelworkers and the steel companies sign; steel prices hold. The steel strike ends."
    e.pop("also", None)
    was = copy.deepcopy(e)
    got = patchcheck.thread_words(series, [{"add": {"entry": e}}], lst)
    assert all("[thread-words]" in m for m in got)
    if "iron-and-steel" in lst.threads() and e["thread"] != "iron-and-steel":
        assert len(got) == 1
    assert e == was
    assert patchcheck.thread_words(series, [{"edit": {"id": e["id"], "base": "x"}}], lst) == []
