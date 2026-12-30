"""check.ids_twice: an id two entries hold is an error; merge._prefetch_bases keeps the entry an op will change."""
from types import SimpleNamespace as NS

from bib import basefind, check, merge, store


def series(*files):
    lst = NS(entries=lambda: [(NS(file=f, id=f), {"id": i}) for f, ids in files for i in ids])
    return NS(lists={"cal": lst})


def test_an_id_held_twice_is_an_error():
    got = check.ids_twice(series(("196401.yaml", ["cal.a", "cal.b"]), ("196411.yaml", ["cal.a"])))
    assert [(g[0], g[1]) for g in got] == [(check.ERROR, "cal.a")]
    assert "196401.yaml, 196411.yaml" in got[0][3]


def test_ids_held_once_give_nothing():
    assert check.ids_twice(series(("196401.yaml", ["cal.a"]), ("196411.yaml", ["cal.b"]))) == []


def test_the_base_an_op_changes_is_kept_as_it_stood():
    e = {"id": "cal.1964.zz-kept", "date": "1964", "c": "One."}
    rev = store.rev(e)
    merge._prefetch_bases(NS(get=lambda i: (None, None, e)), [{"edit": {"id": e["id"], "base": rev}}])
    e["c"] = "Two."
    assert basefind.history_base(e["id"], rev)["c"] == "One."
