"""./bib find -t: a stored tag is answered without the derived ones; the index of cited works gives the first entry."""
import argparse

from bib import cli
from bib.build import Linker


class Sec:
    code = id = "s"
    file = None


class Lst:
    def __init__(self, entries, kind="calendar"):
        self.key, self.abbr, self.kind, self._e = "cal", "Cal.", kind, entries

    def entries(self):
        return [(Sec, e) for e in self._e]


class Series:
    def __init__(self, entries):
        self.lists = {"cal": Lst(entries)}


def find(entries, tags, monkeypatch, derived):
    calls, seen = [], []

    def d(series, lst, sec, e):
        calls.append(e["id"])
        return derived.get(e["id"], [])
    monkeypatch.setattr(cli, "derived_tags", d)
    monkeypatch.setattr("builtins.print", lambda *a, **k: seen.append(a[0]))
    cli.cmd_find(Series(entries), argparse.Namespace(terms=[], list=None, section=None, thread=None, since=None,
                                                     until=None, tag=tags, limit=99, ids=True))
    return seen, calls


E = [{"id": "a", "tags": ["name:x-y", "todo"]}, {"id": "b", "tags": ["todo"]}, {"id": "c"}]


def test_a_name_never_asks_for_the_derived_tags(monkeypatch):
    assert find(E, ["name:x-y"], monkeypatch, {}) == (["a"], [])


def test_stored_and_derived_tags_combine(monkeypatch):
    assert find(E, ["todo", "check"], monkeypatch, {"b": ["check"], "c": ["check"]})[0] == ["b"]
    assert find(E, ["name:", "check"], monkeypatch, {"a": ["check"], "b": ["check"]}) == (["a"], ["a"])


def test_the_first_calendar_entry_citing_a_work():
    link = Linker.__new__(Linker)
    link._calendar_citing = None
    link.series = Series([{"id": "1", "n": "*Other*"}, {"id": "2", "n": "*The Crisis Years*, 5"},
                          {"id": "3", "n": "*Crisis Years*: x; *Other*"}])

    class Refs:
        @staticmethod
        def work_keys(e):
            return e["keys"]
    link.refs = Refs
    assert link.calendar_entry_citing({"keys": [("k", "crisis years")]})["id"] == "2"
    assert link.calendar_entry_citing({"keys": [("k", "crisis years"), ("k", "other")]})["id"] == "1"
    assert link.calendar_entry_citing({"keys": []}) is None
