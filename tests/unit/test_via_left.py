"""A cite that goes to another entry takes the row that leads to its record: patchcheck.py STYLE 31, and the search of the
history for those left behind, tools/claims/lost_via.py. On the fixture."""
import copy

from bib import patchcheck, store
from tools.claims import lost_via

FROM, CARD = "cal.1961-04-01.soviet-union", "w.fursenko-one-hell-of-a"
ROW = f"via {CARD} 88 n.44: B"


def moved(carried=False, keep=False, tags=()):
    """The error lines after Fursenko, 88, goes from FROM to another entry of the fixture."""
    series = store.Series()
    a = series.get(FROM)[2]
    b = next(e for _, e in series.lists["cal"].entries()
             if e["id"] != FROM and isinstance(e.get("src"), dict) and CARD not in str(e.get("n")))
    before = [copy.deepcopy(a), copy.deepcopy(b)]
    a["src"]["rows"] = [r for r in a["src"]["rows"] if r != ROW]
    if not keep:
        a["n"] = a["n"].replace(f"[[{CARD}]], 88, 90 (Vienna or Stockholm; Cuba); ", "")
    b["n"] = f"[[{CARD}]], 86–88 (Vienna). " + b["n"]
    b["tags"] = [*(b.get("tags") or []), *tags]
    if carried:
        b["src"]["rows"].append(f"via {CARD} 88 n.44: all")
    return b["id"], patchcheck.via_left(series, before, [FROM, b["id"]])


def test_left_behind_is_refused_with_the_op():
    eid, got = moved()
    assert len(got) == 1 and got[0].startswith(eid) and f"row: 'via {CARD} 88 n.44'" in got[0]


def test_carried_kept_or_tagged_passes():
    assert moved(carried=True)[1] == []
    assert moved(keep=True)[1] == []
    assert moved(tags=["ok:via-left"])[1] == []


def test_gone_reads_a_log():
    log = ["@@C aaa 2026-12-30 Two entries made one", "+++ b/lists/cal/196104.yaml",
           "-        - 'via w.a 88 n.44: B'", "-        - 'via w.a 90 n.1: 2'", "+        - 'via w.a 90 n.1: 3'"]
    assert lost_via.gone(log) == [("aaa", "2026-12-30", "lists/cal/196104.yaml", "via w.a 88 n.44: B")]


def test_typed_reads_page_and_chapter():
    def canon(c):
        return c
    for n, want in (("X (cited by [[w.a]], V, ch. 69 n.7)", ("w.a", "69", "7")),
                    ("X (cited by [[w.a]], II, 20–21 n.3)", ("w.a", "20", "3"))):
        assert lost_via.typed(n, canon) == {want}
    assert lost_via._short("w.a", "V, ch.69", "7b") == ("w.a", "69", "7")


def test_had_finds_the_subentry():
    text = "  - id: cal.a\n    src:\n      rows:\n        - 'via w.a 1 n.1: all'\n    parts:\n      - id: cal.b\n        src:\n          rows:\n            - 'via w.a 1 n.2: all'\n"
    assert lost_via.had(text, "via w.a 1 n.2: all") == "cal.b"
    assert lost_via.had(text, "via w.a 1 n.1: all") == "cal.a"
