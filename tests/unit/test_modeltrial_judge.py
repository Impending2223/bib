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
    del b[("E0001", "date")]
    rows = {(r["item"], r["q"]): r for r in judge.compare(a, b, items)}
    assert rows[("E0001", "act")]["agree"] == "yes"
    assert rows[("E0001", "facts")]["agree"] == "no"
    assert rows[("E0001", "date")]["agree"] == "no" and rows[("E0001", "date")]["missing"] == "opus"
    assert ("E0001", "one") not in rows  # dropped by the owner: an old answer to it is not compared
    assert rows[("S0002", "same")]["agree"] == "yes"


def test_rules_text():
    t = judge.rules_text("HEAD")
    assert t.startswith("**C5 [") and "**C9 [" in t and "**C10 [" not in t


def test_check_answers(tmp_path, monkeypatch):
    monkeypatch.setattr(judge, "BATCHES", str(tmp_path))
    items = [{"item": "E1", "kind": "entry"},
             {"item": "S1", "kind": "same", "versions": [{"letter": "A"}, {"letter": "B"}, {"letter": "C"}]}]
    (tmp_path / "batch-01.md").write_text("# Items\n\n## E1\n\nx\n\n## S1\n\ny\n")
    head = "item\tq\tanswer\tnote\n"
    rows = "E1\tact\tyes\t\nE1\tdate\tlooser\t\nE1\tfacts\tpartly\tsome\nE1\tone\tyes\t\n"
    (tmp_path / "answers-opus-01.tsv").write_text(head + rows + "S1\tsame\tA C | B\t\n")
    assert judge.check("opus", 1, items) == []
    (tmp_path / "answers-opus-01.tsv").write_text(head + rows.replace("looser", "maybe") + "S1\tsame\tA | B\t\n")
    faults = judge.check("opus", 1, items)
    assert any("maybe" in f for f in faults) and any("S1 same" in f for f in faults)
    assert judge.check("sonnet", 1, items) == ["no file " + str(tmp_path / "answers-sonnet-01.tsv")]


def test_questionnaire_draw():
    def item(i, lst, docs=("frus:x/d1",)):
        return {"item": i, "kind": "entry", "group": "%s.g%s" % (lst, i), "facts": {"docs": list(docs)}}
    items = [item("E%d" % n, "2") for n in range(40)] + [item("Ebare", "2", ())] + [item("E%d" % n, "5") for n in range(40, 80)]
    rows = [{"item": "E%d" % n, "q": "act", "agree": "no" if n % 3 == 0 else "yes"} for n in range(80)]
    chosen, key = judge.questionnaire(items, rows)
    pools = [(k["list"], k["pool"]) for k in key]
    assert pools.count(("2", "no FRUS document")) == 1
    assert pools.count(("2", "judges agree")) == judge.OWNER_AGREE - 1
    assert pools.count(("5", "judges differ")) == judge.OWNER_DIFFER
    differ = {r["item"] for r in rows if r["agree"] == "no"}
    assert all((k["item"] in differ) == (k["pool"] == "judges differ") for k in key if k["pool"] != "no FRUS document")
    assert judge.questionnaire(items, rows)[1] == key
    # drawn again with an item no longer differing: the rest of the draw stands, and the list is made up again
    gone = next(k["item"] for k in key if k["pool"] == "judges differ" and k["list"] == "5")
    rows2 = [dict(r, agree="yes") if r["item"] == gone else r for r in rows]
    key2 = judge.questionnaire(items, rows2, key)[1]
    kept = {k["item"] for k in key if k["item"] != gone}
    assert kept <= {k["item"] for k in key2} and gone not in {k["item"] for k in key2 if k["pool"] == "judges differ"}
    assert [(k["list"], k["pool"]) for k in key2].count(("5", "judges differ")) == judge.OWNER_DIFFER


def test_owner_rows():
    lines = ['{"id": "E1", "data": {"item": "E1", "act": "Yes", "date": "report", "facts": "yes", "one": "no", "note": " two acts "}}',
             '{"id": "S1", "data": {"item": "S1", "same": "a c | b"}}']
    rows = judge.owner_rows(lines)
    assert [(r["item"], r["q"], r["answer"]) for r in rows] == [("E1", "act", "yes"), ("E1", "date", "report"),
           ("E1", "facts", "yes"), ("S1", "same", "A C | B")]
    assert rows[2]["note"] == "two acts"
