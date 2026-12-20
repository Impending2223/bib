"""tools/works/war_history_internal.py (C28 [a230]; the owner's answer of Dec. 15, 2026, old-rulings short list item 12):
the war history's first edition noted as printed for internal circulation."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
spec = importlib.util.spec_from_file_location("war_history_internal",
                                              os.path.join(ROOT, "tools", "works", "war_history_internal.py"))
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)

YEARS = {"w.lich-su-khang-chien-chong-my": "2013", "w.other-2013": "2013", "w.other-1999": "1999"}


def test_the_sentence_follows_made_public():
    n = "[[w.lich-su-khang-chien-chong-my]], II, 339. Made public: 2013. Names: Lê Duẩn."
    new, why = W.change_note(n, YEARS)
    assert why == "changed"
    assert new == ("[[w.lich-su-khang-chien-chong-my]], II, 339. Made public: 2013. Printed for internal circulation: "
                   "the first edition of [[w.lich-su-khang-chien-chong-my]] (1995–2012). Names: Lê Duẩn.")
    assert W.change_note(new, YEARS) == (new, None)          # twice is once


def test_the_alias_counts_and_other_years_do_not_block():
    n = "[[w.nam-lich-su-khang-chien]], III, 35; [[w.other-1999]], 4. Made public: 2013."
    assert W.change_note(n, YEARS)[1] == "changed"


def test_left_alone():
    assert W.change_note("[[w.other-1999]], 4. Made public: 2013.", YEARS)[1] is None       # not the history
    assert W.change_note("[[w.lich-su-khang-chien-chong-my]], 4. Made public: 2004.", YEARS)[1] is None
    n = "[[w.lich-su-khang-chien-chong-my]], 4; [[w.other-2013]], 9. Made public: 2013."
    assert W.change_note(n, YEARS) == (n, "skipped")                                        # the 2013 may be the other's


def test_the_file_text_changes_only_the_note_line():
    text = ("entries:\n  - id: cal.1960-01-06.vietnam-hanoi\n    c: Hanoi. Lê Duẩn's letter.\n"
            "    n: '[[w.lich-su-khang-chien-chong-my]], II, 339 (the Party''s letter). Made public: 2013.'\n"
            "    tags: [polity:drv]\n")
    new, log = W.change_text(text, YEARS)
    assert log == [("cal.1960-01-06.vietnam-hanoi", "changed")]
    assert new.splitlines()[:3] == text.splitlines()[:3] and new.splitlines()[4] == text.splitlines()[4]
    assert "Party''s letter). Made public: 2013. Printed for internal circulation" in new
