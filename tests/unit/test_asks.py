"""./bib asks (tools/bib/asks.py): the owner's requests, done or not, and the proof."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from bib import asks  # noqa: E402
import pytest  # noqa: E402

WORDS = """# Words

## Dec. 31, 2026: before the start

> Old request.

## Jan. 2, 2027, about noon: two kinds

Asked about it:

> # citations
>
> - mend the first kind
> https://example.org/a
>
> - mend the second,
> wherever it is
>
> Yes, please do.
"""


@pytest.fixture(autouse=True)
def tree(tmp_path, monkeypatch):
    monkeypatch.setattr(asks, "ROOT", str(tmp_path))
    (tmp_path / "rules" / "owner-words").mkdir(parents=True)
    (tmp_path / "work").mkdir()
    (tmp_path / "rules" / "owner-words" / "2027-01.md").write_text(WORDS, encoding="utf-8")


def test_each_bullet_and_paragraph_is_a_request_and_headings_are_not():
    got = [w for _, w in asks.requests(WORDS)]
    assert got == ["Old request.", "mend the first kind https://example.org/a", "mend the second, wherever it is",
                   "Yes, please do."]


def test_a_request_without_a_row_is_an_error_until_new_is_run():
    assert len(asks.check()) == 3
    assert asks.new() == 3
    assert asks.check() == []
    assert asks.new() == 0
    assert asks.new("2026-12-01") == 1


def test_done_needs_a_proof():
    asks.new()
    k = asks.load()[0]["key"]
    assert asks.set_row(k, "Y") == 1
    assert asks.set_row(k, "part") == 1
    assert asks.load()[0]["done"] == "N"
    assert asks.set_row(k, "Y", proof="899b589ed") == 0
    assert asks.set_row(k, "part", proof="75 left") == 0


def test_a_test_that_finds_a_case_fails():
    asks.new()
    a, b = [r["key"] for r in asks.load()][:2]
    asks.set_row(a, "Y", test="echo 0")
    assert asks.test() == 0
    asks.set_row(b, "Y", test="echo 3")
    assert asks.test() == 1
    assert asks.test([a]) == 0


def test_a_key_twice_after_a_union_merge_is_settled_by_new():
    asks.new()
    k = asks.load()[0]["key"]
    asks.set_row(k, "Y", proof="899b589ed")
    fresh = dict(asks.load()[0], done="N", proof="")
    asks.save([fresh] + asks.load())
    assert any("twice" in x for x in asks.check())
    asks.new()
    assert asks.check() == [] and [r for r in asks.load() if r["key"] == k][0]["done"] == "Y"
