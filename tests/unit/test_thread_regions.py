"""A nation's thread is filed under its region and shows its own name (the owner, Jan. 1, 2027)."""
import importlib.util
import os

import pytest
from bib import build, check, store

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class Lst:
    key, kind = "cal", "calendar"

    def __init__(self):
        rows = store.load_yaml(os.path.join(ROOT, "lists", "cal", "th.yaml"))["entries"]
        self.t = {r["id"].split(".", 2)[2]: r for r in rows}

    def threads(self):
        return self.t


@pytest.fixture(scope="module")
def lst():
    return Lst()


@pytest.mark.parametrize("slug,name,title", [
    ("congo", "Congo", "Africa: Congo"),
    ("ghana", "Ghana", "Africa: Ghana"),
    ("egypt", "Egypt", "Middle East and North Africa: Egypt"),
    ("yugoslavia", "Yugoslavia", "Comecon: Yugoslavia"),
    ("finland", "Finland", "Europe and the alliance: Finland"),
    ("taiwan", "Taiwan", "Japan, Korea, Taiwan: Taiwan"),
    ("cuba", "Cuba", "Latin America: Central America and the Caribbean: Cuba"),
    ("latin-america-brazil", "Brazil", "Latin America: South America: Brazil"),
    ("congo-lumumba", "Congo: Plot against Lumumba", "Africa: Congo: Plot against Lumumba"),
    ("elections-1960", "1960 elections", "U.S.: Elections of 1960"),
    ("defense", "Defense", "U.S.: Defense"),
    ("trade", "U.S.: Trade", None),
    ("trade-world", "Trade", None),
    ("soviet-union", "Soviet Union", None),
    ("middle-east-six-day-war", "Middle East: Six-Day War", "Middle East and North Africa: Six-Day War"),
])
def test_name_and_title(lst, slug, name, title):
    assert build.thread_name(lst, slug) == name
    assert build.sort_title(lst, slug) == title


def test_the_file_is_in_order_with_regions_together(lst):
    keys = [check.thread_key(lst, s) for s in lst.t]
    assert keys == sorted(keys)
    regions = [(r.get("region") or "").split(": ")[0] for s, r in lst.t.items() if r.get("region")]
    runs = [r for i, r in enumerate(regions) if i == 0 or regions[i - 1] != r]
    assert len(runs) == len(set(runs))


def test_the_script_and_the_file_agree(lst):
    spec = importlib.util.spec_from_file_location("regions", os.path.join(ROOT, "tools", "threads", "regions.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    assert {s: r["region"] for s, r in lst.t.items() if r.get("region")} == m.OF


def test_the_brackets_are_grey_and_bare_names_have_none(lst):
    assert build.sort_title_html(lst, "congo") == ' <span class="srt">[Africa: Congo]</span>'
    assert build.sort_title_html(lst, "soviet-union") == ""
    from bib import calsplit
    assert calsplit.SRT in calsplit.STYLE and ".srt{color:var(--muted)" in calsplit.SRT


def test_the_united_states_comes_first(lst):
    us = [build.sort_title(lst, s) or build.thread_name(lst, s) for s, r in lst.t.items() if not r.get("see")]
    n = sum(t.startswith("U.S.: ") for t in us)
    assert n > 150 and all(t.startswith("U.S.: ") for t in us[:n])
    assert us[n].startswith("Afghanistan") is False and store.fold(check.thread_key(lst, "welfare")) < store.fold(
        check.thread_key(lst, "africa"))


def test_a_subthread_that_stands_alone_is_filed_under_its_parent():
    """`whole:` in th.yaml: "NSA at home" (the owner, Jan. 1, 2027); the calendar pages' lists: tests/golden."""
    import types
    from bib import build
    rows = {"di": {"id": "cal.thread.di", "s": "U.S.: Domestic intelligence", "c": "x"},
            "di-nsa": {"id": "cal.thread.di-nsa", "s": "NSA", "whole": "NSA at home", "parent": "di", "c": "x"}}
    lst = types.SimpleNamespace(threads=lambda: rows)
    assert build.thread_name(lst, "di-nsa") == "NSA at home"
    assert build.sort_title_html(lst, "di-nsa") == ' <span class="srt">[U.S.: Domestic intelligence: NSA]</span>'
