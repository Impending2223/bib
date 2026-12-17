"""tools/workflow/dupetrial.py STYLE 3: a pair is judged once by its two texts, whichever stage or order it comes in;
a sheet line holds the id, the thread with its `also`, the `when`, the `c` and the start of the note."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
import dupetrial  # noqa: E402

X = {"id": "cal.1961-03-02.testing", "thread": "testing", "also": ["arms"], "when": "Mar. 2", "c": "The Fisk panel\nreports.",
     "n": "FRUS " * 100}
Y = {"id": "cal.1961-03-02.testing-2", "thread": "testing", "when": "Mar. 2", "c": "The Principals meet.", "n": "Bundy."}
Z = {"id": "cal.1961-03-02.testing-2", "thread": "testing", "when": "Mar. 2", "c": "The Principals meet again.", "n": "x"}


def test_line():
    got = dupetrial.line("A", X).split("\t")
    assert got[:5] == ["A", "cal.1961-03-02.testing", "testing+arms", "Mar. 2", "The Fisk panel reports."]
    assert got[5].startswith("source: FRUS") and len(got[5]) == len("source: ") + 300


def test_group_once_by_texts():
    ents = {"x": X, "y": Y, "z": Z}
    rows = [["A-1-reader", "x", "y"], ["A-1-audit", "x", "y"], ["B-1-reader", "y", "x"], ["A-1-audit", "x", "z"],
            ["A-1-audit", "x", "missing"]]
    got = dupetrial.group(rows, lambda r: (ents[r[1]], ents[r[2]]) if r[2] in ents else None)
    assert [len(g[2]) for g in got] == [3, 1]
    assert [r[0] for r in got[0][2]] == ["A-1-reader", "A-1-audit", "B-1-reader"]


def test_choose_takes_raised_and_a_fixed_sample():
    keyed = [("s1", i) for i in range(1, 11)]
    verdict = {("s1", i): "distinct" for i in range(1, 9)}
    verdict[("s1", 9)] = "part"                          # pair 10 has no verdict: judged
    got = dupetrial.choose(keyed, verdict, 3)
    assert [g[1] for g in got[:2]] == [9, 10] and all(g[3] == "raised" for g in got[:2])
    assert len(got) == 5 and all(g[2] == "distinct" and g[3] == "sample" for g in got[2:])
    assert got == dupetrial.choose(keyed, verdict, 3)


def test_block_has_no_id_and_wraps():
    got = dupetrial.block("A", dict(X, n="FRUS " * 300))
    assert not any("cal.1961" in g for g in got)
    assert got[0] == "A thread: testing+arms" and got[2] == "A line: The Fisk panel reports."
    assert all(len(g) <= dupetrial.WRAP + 20 for g in got) and any(g.startswith("A note (cont.): ") for g in got)
