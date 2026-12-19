"""merge.combine and `follows:`. The two entries' links are joined, never left naming KEEP or DROP on KEEP (an entry
that follows itself), and another entry's link to DROP is rewritten to KEEP: the day's order (dayorder._links) reads
ids only, not aliases. (Dec. 18, 2026: combining cal.1961-09-07.china-2 into cal.1961-09-07.china left
`follows: [cal.1961-09-07.china]` on the kept entry.)"""
import pytest

from bib import merge, store

KEEP = "cal.1961-09-07.x"
DROP = "cal.1961-09-07.x-2"
EARLY = "cal.1961-09-07.y"
EARLIER = "cal.1961-09-07.z"
LATER = "cal.1961-09-07.w"


def _entry(eid, c, **kw):
    return dict({"id": eid, "date": "1961-09-07", "thread": "x", "c": c}, **kw)


@pytest.fixture
def root(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "ROOT", str(tmp_path))
    (tmp_path / "lists" / "cal").mkdir(parents=True)
    (tmp_path / "series.yaml").write_text("lists:\n  - {key: cal, abbr: Cal.}\n", encoding="utf-8")
    (tmp_path / "lists" / "cal" / "list.yaml").write_text(
        "kind: calendar\nsections:\n  - {id: '196109', title: September 1961, file: 196109.yaml}\n", encoding="utf-8")
    return tmp_path


def _combine(root, entries):
    store.dump_yaml({"list": "cal", "section": "196109", "entries": entries},
                    str(root / "lists" / "cal" / "196109.yaml"))
    series = store.Series(str(root))
    rep, touched = merge.Report(), set()
    merge.combine(series, KEEP, DROP, "combine", rep, touched)
    for s in touched:
        series.save_section(s)
    return store.Series(str(root))


def test_drop_follows_keep(root):
    now = _combine(root, [_entry(KEEP, "Event."), _entry(DROP, "Event.", follows=[KEEP])])
    assert "follows" not in now.get(KEEP)[2]


def test_keep_follows_drop(root):
    now = _combine(root, [_entry(KEEP, "Event.", follows=[DROP]), _entry(DROP, "Event.")])
    assert "follows" not in now.get(KEEP)[2]


def test_links_joined_not_a_conflict(root):
    now = _combine(root, [_entry(EARLY, "Early."), _entry(EARLIER, "Earlier."),
                          _entry(KEEP, "Event.", follows=[EARLY]), _entry(DROP, "Event.", follows=[KEEP, EARLIER])])
    e = now.get(KEEP)[2]
    assert e["follows"] == [EARLY, EARLIER]
    assert not e.get("conflict")


def test_others_links_to_drop_rewritten(root):
    now = _combine(root, [_entry(KEEP, "Event."), _entry(DROP, "Event."),
                          _entry(LATER, "Later.", follows=[DROP, KEEP])])
    assert now.get(LATER)[2]["follows"] == [KEEP]
