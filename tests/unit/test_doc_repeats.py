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
