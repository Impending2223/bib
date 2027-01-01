"""perhaps.py: two calendar entries that may tell one unit (C8). The op, the check, the printed line both ways, and the
pair left alone by `./bib dupes`, the merge's duplicate flag and `combine`."""
import pytest

from bib import addops, dupes, merge, perhaps, store


class Lst:
    kind = "calendar"
    key = "cal"

    def __init__(self, entries):
        self._e = entries

    def entries(self):
        return [(None, e) for e in self._e]


class Series:
    def __init__(self, entries):
        self.lists = {"cal": Lst(entries)}


A = {"id": "cal.1961-03-04.congo", "date": "1961-03-04", "thread": "congo",
     "c": "Kennedy meets Stevenson and Bunche on the Congo at the White House."}
B = {"id": "cal.1961-03-05.congo", "date": "1961-03-05", "thread": "congo",
     "c": "Stevenson and Bunche talk with Kennedy about the Congo.", "perhaps": ["cal.1961-03-04.congo"]}


def test_links_hold_both_ways():
    lst = Lst([dict(A), dict(B)])
    assert perhaps.links(lst) == {B["id"]: [A["id"]], A["id"]: [B["id"]]}
    assert perhaps.line(lst, A) == f"Perhaps [[{B['id']}]]."
    assert perhaps.line(lst, B) == f"Perhaps [[{A['id']}]]."
    assert perhaps.linked(A, B) and perhaps.linked(B, A)


@pytest.mark.parametrize("note,want", [
    ("Smith, 12. Names: Nixon. Check: the month.", "Smith, 12. Names: Nixon. Check: the month. P"),      # the owner's example
    ("Smith, 12. Check: the month. Names: Nixon.", "Smith, 12. Check: the month. P Names: Nixon."),
    ("Smith, 12. Names: Nixon.", "Smith, 12. P Names: Nixon."),
    ("Smith, 12.", "Smith, 12. P"),
    ("", "P"),
])
def test_the_line_in_the_note(note, want):
    lst = Lst([dict(A), dict(B)])
    p = f"Perhaps [[{B['id']}]]."
    assert perhaps.with_line(lst, A, note) == want.replace("P", p)
    assert perhaps.with_line(lst, {"id": "none"}, note) == note


def test_line_names_several():
    c = {"id": "cal.1961-03-06.congo", "date": "1961-03-06", "perhaps": [A["id"], B["id"], "x"]}
    lst = Lst([dict(A), dict(B, perhaps=[]), c])
    assert perhaps.line(lst, c) == f"Perhaps [[{A['id']}]], [[{B['id']}]] and [[x]]."
    assert perhaps.line(lst, {"id": "none"}) == ""


def test_problems():
    a = dict(A, follows=[])
    bad = [dict(B, id="self", perhaps=["self"]), dict(B, id="gone", perhaps=["cal.nothing"]),
           dict(B, id="fol", follows=[A["id"]], perhaps=[A["id"]]), dict(B, id="part", part_of=A["id"], perhaps=[A["id"]])]
    got = perhaps.problems(Series([a, dict(B)] + bad))
    assert [w for w, _ in got] == ["self", "gone", "fol", "part"]
    assert "itself" in got[0][1] and "no calendar entry" in got[1][1] and "follows" in got[2][1] and "part_of" in got[3][1]


def test_the_op():
    new, err = addops.FNS["perhaps"](dict(A), {"id": A["id"], "add": [B["id"]]})
    assert err is None and new["perhaps"] == [B["id"]]
    again, err = addops.FNS["perhaps"](new, {"id": A["id"], "add": [B["id"]]})
    assert err is None and again["perhaps"] == [B["id"]]
    gone, err = addops.FNS["perhaps"](new, {"id": A["id"], "remove": [B["id"]]})
    assert err is None and "perhaps" not in gone
    assert addops.FNS["perhaps"](dict(A), {"id": A["id"], "remove": [B["id"]]})[1]
    assert addops.FNS["perhaps"](dict(A), {"id": A["id"], "add": [A["id"]]})[1]
    assert addops.FNS["perhaps"](dict(A), {"id": A["id"]})[1]


def test_merge_flag_leaves_the_pair_alone():
    twin = dict(A, id="cal.1961-03-04.congo-2", c="Kennedy meets Stevenson and Bunche on the Congo.")
    assert merge.find_duplicates(None, Lst([dict(A)]), twin) == [A["id"]]
    assert merge.find_duplicates(None, Lst([dict(A)]), dict(twin, perhaps=[A["id"]])) == []
    assert merge.find_duplicates(None, Lst([dict(A, perhaps=[twin["id"]])]), twin) == []


def test_dupes_leaves_the_pair_alone():
    new = dupes.item(dict(B))
    pool = dupes.Pool([dupes.item(dict(A))])
    assert dupes.rank(new, pool) == []
    assert [x["id"] for _, x, _ in dupes.rank(dupes.item(dict(B, perhaps=[])), pool)] == [A["id"]]


def test_fields_order():
    assert store.ENTRY_FIELDS.index("perhaps") == store.ENTRY_FIELDS.index("part_of") + 1


@pytest.fixture
def root(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "ROOT", str(tmp_path))
    (tmp_path / "lists" / "cal").mkdir(parents=True)
    (tmp_path / "series.yaml").write_text("lists:\n  - {key: cal, abbr: Cal.}\n", encoding="utf-8")
    (tmp_path / "lists" / "cal" / "list.yaml").write_text(
        "kind: calendar\nsections:\n  - {id: '196103', title: March 1961, file: 196103.yaml}\n", encoding="utf-8")
    other = {"id": "cal.1961-03-06.congo", "date": "1961-03-06", "thread": "congo", "c": "Event.", "perhaps": [B["id"]]}
    store.dump_yaml({"list": "cal", "section": "196103", "entries": [dict(A), dict(B), other]},
                    str(tmp_path / "lists" / "cal" / "196103.yaml"))
    return tmp_path


def test_combine_settles_the_link(root):
    series = store.Series(str(root))
    rep, touched = merge.Report(), set()
    merge.combine(series, A["id"], B["id"], "combine", rep, touched)
    for s in touched:
        series.save_section(s)
    after = store.Series(str(root))
    keep = after.get(A["id"])[2]
    assert "perhaps" not in keep
    assert after.get("cal.1961-03-06.congo")[2]["perhaps"] == [A["id"]]
