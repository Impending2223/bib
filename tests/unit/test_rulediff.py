"""tools/workflow/rulediff.py: a rule change shown sentence by sentence, in Markdown that wraps."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
import rulediff  # noqa: E402

OLD = "# Rules\n\n**C1 [abcd]. The rule.** First sentence. Second sentence; only this. Third sentence.\n\n**C2 [ef01]. Other.** Stays.\n"
NEW = "# Rules\n\n**C1 [abcd]. The rule.** First sentence. Second sentence; but that. Third sentence. Added one.\n\n**C2 [ef01]. Other.** Stays.\n"


def test_sentences_keep_rule_number_with_title():
    s = rulediff.sentences("**C1 [abcd]. The rule.** First. Second.")
    assert s[0].startswith("**C1 [abcd]. The rule.**")
    assert s[-1] == "Second."


def test_diff_names_rule_marks_clauses_and_has_no_code_block():
    out = "\n".join(rulediff.diff_file(OLD, NEW, "rules/x.md"))
    assert "### C1 [abcd], The rule" in out
    assert "*Out:* ~~only this.~~" in out
    assert "*In:* but that." in out
    assert "*In:* Added one." in out
    assert "Second sentence;" in out
    assert "```" not in out
    assert "C2 [ef01]" not in out


def test_unchanged_file_gives_nothing():
    assert rulediff.diff_file(OLD, OLD, "rules/x.md") == []
