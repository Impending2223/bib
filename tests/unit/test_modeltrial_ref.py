import os
import sys

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
import modeltrial_ref as ref  # noqa: E402

DOC = "frus:frus1961-63v01/d127"
LINK = "[FRUS 1961–63, I, doc. 127](https://history.state.gov/historicaldocuments/frus1961-63v01/d127)"


TEXT = ("<h3>127. Telegram From the Embassy in Vietnam</h3><p><i>Saigon, September 5, 1961.</i></p><p>322. More than "
        "1,000 Viet Cong (two battalions) regular troops attacked and occupied two GVN posts at Poko and Dakha "
        "approximately 50 kilometers north of Kontum on September 1, announced Minister Hieu at biweekly press "
        "conference September 4.</p>")


def entry(eid, date, c, n=LINK, tags=None, thread="vietnam"):
    return {"add": {"entry": {"id": eid, "date": date, "when": "x", "thread": thread, "c": c, "n": n,
                              "tags": tags or []}}}


def save(tmp_path, reader, lst, stage, ops):
    d = tmp_path / reader / lst / stage
    d.mkdir(parents=True)
    code = {"hs": "k", "so": "v"}[reader]
    (d / ("2026-12-16-frus-1961-09-%s-%s.yaml" % (lst, code))).write_text(
        yaml.safe_dump({"patch": "x", "by": "x", "ops": ops}, allow_unicode=True))


def test_pool_checks_and_groups(tmp_path, monkeypatch):
    monkeypatch.setattr(ref, "OUT", str(tmp_path))
    monkeypatch.setattr(ref, "list_docs", lambda lst: {DOC: "1961-09-05"})
    monkeypatch.setattr(ref, "_TEXT", {DOC: TEXT})
    save(tmp_path, "hs", "5", "reader", [
        entry("cal.1961-09-01.vietnam", "1961-09-01",
              "More than 1,000 Viet Cong attack and occupy two posts north of Kontum.",
              n=LINK + ' "two battalions" and "approximately 50 kilometers north of Kontum".'),
        entry("cal.1961-09-04.vietnam", "1961-09-04", "Hieu at his press conference.",
              n=LINK + ' "this sentence is not in the telegram at all".'),
        entry("cal.1961-09-20.vietnam", "1961-09-20", "Something on another day.", n="No link."),
        {"cite": {"id": "cal.1961-09-05.vietnam", "item": LINK}},
    ])
    save(tmp_path, "so", "5", "reader", [
        entry("cal.1961-09-01.vietnam-2", "1961-09-01",
              "Viet Cong regulars attack two posts north of Kontum and occupy them.", thread="vietnam"),
    ])
    rows = ref.pool_rows()
    assert [r["kind"] for r in rows] == ["add", "add", "add", "cite", "add"]
    assert rows[3]["docs"] == DOC and rows[3]["id"] == "cal.1961-09-05.vietnam"
    f = {r["id"]: ref.flags(r) for r in rows if r["kind"] == "add"}
    # Sept. 1 is named in the telegram's text ("on September 1"): no date flag; the quotes stand in it
    assert f["cal.1961-09-01.vietnam"] == ""
    assert "quote:1" in f["cal.1961-09-04.vietnam"]
    assert "date" not in f["cal.1961-09-04.vietnam"]  # "September 4" is in the text
    assert f["cal.1961-09-20.vietnam"] == "nodoc"
    gs = ref.groups(rows)
    joined = [g for g in gs if len(g) > 1]
    assert len(joined) == 1
    assert {r["id"] for r in joined[0]} >= {"cal.1961-09-01.vietnam", "cal.1961-09-01.vietnam-2"}
    # two entries of one run never join each other directly
    assert all(len({(r["reader"], r["stage"]) for r in g}) == len(g) or len(g) > 2 for g in gs)


def test_day_forms():
    assert ref.day_forms("1961-09-15") == ["september 15", "sept 15", "15 september"]
