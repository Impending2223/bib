"""store.kept and store.for_tables: what a build makes once (Jan. 2, 2027: the publish had gone from 24 minutes to 79)."""
import glob
import os
import re

from bib import store


class _List:
    def __init__(self, entries):
        self.es = entries

    def entries(self):
        return [(None, e) for e in self.es]


def test_kept_once_in_a_build_and_afresh_outside(monkeypatch):
    made = []
    make = lambda: made.append(1) or len(made)
    monkeypatch.setattr(store, "MEMO", None)
    assert [store.kept("k", make), store.kept("k", make)] == [1, 2]
    monkeypatch.setattr(store, "MEMO", {})
    assert [store.kept("k", make), store.kept("k", make)] == [3, 3]


def test_for_tables_leaves_out_only_the_common_families():
    es = [{"id": "a", "tags": ["name:x", "a:place:cuba", "vis:frame"]}, {"id": "b"},
          {"id": "c", "tags": ["name:x", "bill:hr-1"]}]
    assert [e["id"] for _, e in store.for_tables(_List(es))] == ["c"]


def test_no_table_is_called_for_by_a_common_family():
    """A tag an injector reads from for_tables() must not begin as a common family's does, or its table is lost."""
    here = os.path.dirname(store.__file__)
    found = set()
    for p in glob.glob(os.path.join(here, "*.py")):
        text = open(p, encoding="utf-8").read()
        for f in re.findall(r"^def \w+\(.*?(?=^def |\Z)", text, re.M | re.S):
            if "store.for_tables(" in f:
                found |= set(re.findall(r"\^\(?([a-z|]+)\)?:", f)) | set(re.findall(r'startswith\("([a-z]+:)', f))
    fams = {x.rstrip(":") for f in found for x in f.split("|")}
    assert {"bill", "special", "primary", "scores", "oilprice"} <= fams
    assert not [f for f in fams if (f + ":").startswith(store.COMMON_TAGS)]
