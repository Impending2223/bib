"""merge.resolve (Dec. 18, 2026): a conflict on `c` settled to another line renews the map's hash where every part
its rows name is still in the line (cuts.py, STYLE 12), as op_edit does on a clean merge; tools/threeway.py settles
through it, and had left 41 maps stale."""
from bib import claims, merge, store


class Sec:
    def __init__(self, entries):
        self.entries = entries


class Series:
    def __init__(self, sec):
        self.sec, self.saved = sec, 0

    def get(self, eid):
        for e in self.sec.entries:
            if e["id"] == eid:
                return None, self.sec, e

    def save_section(self, sec):
        self.saved += 1


def entry(theirs):
    ours = "Rusk to Dobrynin: the talks resume Monday.{1} Moscow will send Zorin.{2}"
    e = store.normalize_entry({
        "id": "cal.1961-04-29.fx", "when": "Apr. 29", "date": "1961-04-29", "thread": "cuba", "c": ours, "n": "A note.",
        "src": {"c": "", "rows": ["w.x 12: 1", "w.y 13: 2"]},
        "conflict": [{"field": "c", "ours": ours, "theirs": theirs, "base": ours, "from": "fx"}]})
    e["src"]["c"] = claims.chash(e["c"])
    return e


def test_settled_line_renews_the_hash():
    e = entry("Rusk to Dobrynin: the talks resume on Monday.{1} Moscow will send Zorin.{2}")
    s = Series(Sec([e]))
    assert merge.resolve(s, e["id"], "theirs") == "resolved"
    new = s.sec.entries[0]
    assert new["c"].startswith("Rusk to Dobrynin: the talks resume on Monday.")
    assert new["src"]["c"] == claims.chash(new["c"])


def test_a_lost_part_leaves_the_map_stale():
    e = entry("Rusk to Dobrynin: the talks resume on Monday.{1}")
    s = Series(Sec([e]))
    merge.resolve(s, e["id"], "theirs")
    new = s.sec.entries[0]
    assert new["src"]["c"] != claims.chash(new["c"])
