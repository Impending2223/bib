import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
sys.path.insert(0, os.path.dirname(__file__))
import modeltrial_judge as judge  # noqa: E402
import modeltrial_ref as ref  # noqa: E402
from test_modeltrial_ref import DOC, LINK, TEXT, entry, save  # noqa: E402


def test_items_blind_and_grouped(tmp_path, monkeypatch):
    monkeypatch.setattr(ref, "OUT", str(tmp_path))
    monkeypatch.setattr(ref, "list_docs", lambda lst: {DOC: "1961-09-05"})
    monkeypatch.setattr(ref, "_TEXT", {DOC: TEXT})
    save(tmp_path, "hs", "5", "reader", [
        entry("cal.1961-09-01.vietnam", "1961-09-01", "More than 1,000 Viet Cong attack two posts north of Kontum."),
        entry("cal.1961-09-04.vietnam", "1961-09-04", "Hieu announces the attack at his press conference."),
    ])
    save(tmp_path, "so", "5", "reader", [
        entry("cal.1961-09-01.vietnam-2", "1961-09-01", "Viet Cong regulars attack two posts north of Kontum."),
    ])
    items, key = judge.build()
    # both runs entered Sept. 1 once, on one day, citing one document: settled without a judge (unless drawn)
    assert [i["kind"] for i in items] == ["entry"] or any(i.get("drawn") for i in items)
    assert any(k["kind"] == "settled" for k in key) or any(i.get("drawn") for i in items)
    save(tmp_path, "so", "5", "audit-x", [
        entry("cal.1961-09-01.vietnam-2", "1961-09-01", "Viet Cong regulars attack two posts north of Kontum.",
              n=LINK + " [doc. 128](https://history.state.gov/historicaldocuments/frus1961-63v01/d128)."),
    ])
    items, key = judge.build()
    kinds = sorted(i["kind"] for i in items)
    # a third run cites another document too: the Sept. 1 group, three versions, is judged (three entry items and
    # a same item); Sept. 4, one run's alone: one entry item
    assert kinds == ["entry", "entry", "entry", "entry", "same"]
    text = "\n".join(judge.show(i) for i in items)
    assert "Kontum" in text and "frus:frus1961-63v01/d127" in text
    for secret in ("hs/", "so/", "cal.1961", "reader", "audit", "vietnam-2"):
        assert secret not in text.replace("Viet", "")
    same = [i for i in items if i["kind"] == "same"][0]
    assert sorted(v["letter"] for v in same["versions"]) == ["A", "B", "C"]
    runs = {k["item"]: k["runs"] for k in key}
    assert any("so/reader:cal.1961-09-01.vietnam-2" in v for v in runs.values())


def test_compare():
    items = [{"item": "E0001", "kind": "entry"}, {"item": "S0002", "kind": "same"}]
    a = {("E0001", "act"): ("yes", ""), ("E0001", "date"): ("report", ""), ("E0001", "facts"): ("partly", "x"),
         ("E0001", "one"): ("yes", ""), ("S0002", "same"): ("a b | c", "")}
    b = dict(a)
    b[("E0001", "facts")] = ("yes", "")
    b[("S0002", "same")] = ("C | B A", "")
    del b[("E0001", "one")]
    rows = {(r["item"], r["q"]): r for r in judge.compare(a, b, items)}
    assert rows[("E0001", "act")]["agree"] == "yes"
    assert rows[("E0001", "facts")]["agree"] == "no"
    assert rows[("E0001", "one")]["agree"] == "no" and rows[("E0001", "one")]["missing"] == "opus"
    assert rows[("S0002", "same")]["agree"] == "yes"


def test_rules_text():
    t = judge.rules_text("HEAD")
    assert t.startswith("**C5 [") and "**C9 [" in t and "**C10 [" not in t
