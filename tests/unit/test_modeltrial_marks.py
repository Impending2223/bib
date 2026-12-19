import os
import sys

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
import modeltrial_marks as mk  # noqa: E402
import modeltrial_ref as ref  # noqa: E402

A, B, C = "frus:frus1961-63v01/d127", "frus:frus1961-63v01/d128", "frus:frus1961-63v01/d129"
TEXT = {
    A: ("<h3>127. Telegram From the Embassy in Vietnam</h3><p>Saigon, September 5, 1961.</p>"
        "<p>Viet Cong attacked two posts near Kontum on September 1, announced Minister Hieu at his press "
        "conference September 4.</p><p>Later Diem told Nolting and Lansdale that Thuan would go to Paris.</p>"
        "<p>1 Source: Department of State, Central Files.</p>"),
    B: "<h3>128. Editorial Note</h3><p>On September 6 Rusk spoke with Gromyko.</p>",
    C: "<h3>129. Memorandum</h3><p>Nothing much.</p>",
}
ROWS = [{"key": A, "number": "127", "date": "1961-09-05", "heading": "Telegram",
         "entries of its days that may record it": "cal.1961-09-05.vietnam [nolting-frederick-e-jr]"},
        {"key": B, "number": "128", "date": "1961-09-06", "heading": "Editorial Note",
         "entries of its days that may record it": ""},
        {"key": C, "number": "129", "date": "1961-09-06", "heading": "Memorandum",
         "entries of its days that may record it": ""}]


def link(k):
    v, d = k.split(":")[1].split("/")
    return "[doc](https://history.state.gov/historicaldocuments/%s/%s)" % (v, d)


def test_marks(tmp_path, monkeypatch):
    monkeypatch.setattr(ref, "_TEXT", dict(TEXT))
    monkeypatch.setattr(mk, "list_rows", lambda lst: ROWS)
    monkeypatch.setattr(ref, "list_docs", lambda lst: {r["key"]: r["date"] for r in ROWS})
    d = tmp_path / "hs" / "5" / "reader"
    d.mkdir(parents=True)
    ops = [{"add": {"entry": {"id": "cal.1961-09-01.vietnam", "date": "1961-09-01", "thread": "vietnam",
                              "c": "Viet Cong attack two posts near Kontum; Hieu announces it.",
                              "n": link(A) + ' "not a word of this is there"', "tags": ["name:nolting-frederick-e-jr"]}}},
           {"add": {"entry": {"id": "cal.1961-09-06.soviet-union", "date": "1961-09-06", "thread": "soviet-union",
                              "c": "Rusk with Gromyko.", "n": link(B), "tags": []}}}]
    (d / "2026-12-16-frus-1961-09-5-k.yaml").write_text(yaml.safe_dump({"patch": "x", "ops": ops}))
    (d / "frus-1961-09-5-k.md").write_text("# x\n\n## Passed over\n\n| doc. 129 | nothing within the span |\n")
    lst, rows, ms = mk.marks(str(d))
    got = {(m[0], m[1], m[2]) for m in ms}
    assert lst == "5"
    assert (C, -1, 1) not in got          # passed over with its number
    assert (B, -1, 2) in got              # an editorial note with one entry
    assert (A, 2, 3) in got               # September 4 has no entry citing A
    assert (A, 1, 3) not in got or all(m[3] != "1961-09-01" for m in ms if m[:3] == (A, 1, 3))
    assert (A, 3, 4) in got               # Diem, Nolting, Lansdale, Thuan, Paris: in no entry
    assert (A, -1, 5) in got              # the quotation is not in the text
    assert (A, -1, 6) in got              # the tree's entry shares Nolting's tag and is not cited
    total, marked = mk.share(rows, ms)
    assert total > 0 and 0 < marked[2] <= total
