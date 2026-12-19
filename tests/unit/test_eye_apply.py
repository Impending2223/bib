"""tools/places/eye_apply.py: yes rows add the tag once, no rows nothing, a second run changes nothing."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from tools.places import eye_apply  # noqa: E402


def test_read_and_add(tmp_path):
    p = tmp_path / "e.tsv"
    p.write_text("id\tname\ttag\tdecision\tbasis\n"
                 "a\tX\ta:place:x\tyes\tb\nb\tY\ta:polity:y\tno\tb\nc\tZ\ta:place:z\tyes\tb\n", encoding="utf-8")
    rows = eye_apply.read_rows([str(p)])
    assert rows == [("a", "a:place:x"), ("c", "a:place:z")]
    ents = {"a": {"tags": ["topic:t"]}, "b": {}, "c": {"tags": ["a:place:z"]}}
    assert eye_apply.add_tags(ents, rows) == ["a"]
    assert ents["a"]["tags"] == ["topic:t", "a:place:x"] and "tags" not in ents["b"]
    assert eye_apply.add_tags(ents, rows) == []


def test_bad_decision(tmp_path):
    p = tmp_path / "e.tsv"
    p.write_text("id\tname\ttag\tdecision\tbasis\na\tX\ta:place:x\tmaybe\tb\n", encoding="utf-8")
    with pytest.raises(ValueError):
        eye_apply.read_rows([str(p)])
