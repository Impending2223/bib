"""tools/docreads/doc_repeats.py: a parenthesis repeats a citation only where every word of it stands there."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "docreads"))
import doc_repeats as p  # noqa: E402

from bib import documents as D  # noqa: E402


def test_said_is_strict():
    r = D.row("frus1961-63v23/d66")
    assert not p.said("Kennedy to Sihanouk", r) and p.said("telegram 726", r)
    m = D.row("frus1964-68v09/d151")                       # Bundy to Johnson, Mar. 11, 1964
    assert p.said("Bundy to Johnson, Mar. 11".split(",")[0], m) and not p.said("Johnson to Bundy", m)
    assert not p.said("the memorandum", m) and not p.said("letter", m) and p.said("memorandum", m)
    c = D.row("frus1961-63v05/d85")                        # Kennedy–Khrushchev conversation
    assert not p.said("Khrushchev", c) and p.said("memorandum of conversation", c)


def test_what_is_taken_out():
    r = D.row("frus1961-63v23/d66")                        # telegram 726
    for old, new in (("telegram 726", ""), ("telegram 726, 11 a.m.", "11 a.m."), ("Telegram 726; Secret; received 4:33 p.m.", "Secret; received 4:33 p.m."),
                     ("drafted by Kohler; telegram 726, 7 p.m.", "drafted by Kohler; 7 p.m."), ("telegram 726; drafted by Kohler; telegram 726, drafted by Kohler", "drafted by Kohler"),
                     ("telegram 726, 6 p.m.; Secret, Priority; signed Rusk", "6 p.m.; Secret, Priority; signed Rusk"),
                     ("telegram 726; Sihanouk asks for more", None), ("Secret; 7 p.m.", None), ("11:05 a.m.", None)):
        assert p.without(old, r) == (old if new is None else new), old
        assert p.without(p.without(old, r), r) == p.without(old, r)
