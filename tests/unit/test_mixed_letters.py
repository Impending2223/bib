"""tools/claims/mixed_letters.py: rows by letter beside a line's numbered parts."""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "tools", "claims")))
import mixed_letters as M  # noqa: E402

LINE = "Mao presides. Zhou speaks. Deng leaves. Liu stays."


def entry(rows):
    e = {"id": "cal.x", "c": LINE, "cuts": [[26, "1"], [len(LINE), "2"]], "n": "[[w.a]], 5; [[w.b]], 7 (Zhou)."}
    e["src"] = {"c": M.claims.chash(LINE), "rows": rows}
    return e


def test_a_letter_becomes_its_part():
    new, why = M.mend(entry(["w.a 5: 2", "w.b 7: B, D"]))
    assert why is None and not M.cuts.stored_letters(new)
    assert M.cuts.state(new) == M.cuts.state(entry(["w.a 5: 2", "w.b 7: B, D"]))


def test_what_is_left():
    assert "does not have" in M.mend(entry(["w.b 7: F"]))[1]
    assert "stale" in M.mend(dict(entry(["w.b 7: B"]), src={"c": "0", "rows": ["w.b 7: B"]}))[1]
