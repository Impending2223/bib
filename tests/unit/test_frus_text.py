"""tools/daybook/frus_text.py: a FRUS document's HTML as plain text, its notes kept under their printed numbers."""
from tools.daybook import frus_text


def test_plain_keeps_the_notes_and_their_numbers():
    src = ('<h3>1. Message<sup class="nr"><a id="r1" href="#d1n1" epub:type="noteref">2</a></sup></h3>'
           '<p><i>Saigon</i>, 1964 &amp; on.</p><ul class="tl"><li><p>One</p></li><li>Two</li></ul>'
           '<table><tr><td>a</td><td>b</td></tr></table>'
           '<div class="fns"><aside id="d1n1" class="fn"><p><a class="nb" href="#r1">2</a> Source: Library.</p></aside></div>')
    assert frus_text.plain(src) == ("1. Message [n.2]\nSaigon, 1964 & on.\n- One\n- Two\na | b\n-- notes --\n"
                                    "n.2 Source: Library.")


def test_persons_by_document():
    got = frus_text.persons(["frus:frus1961-63v25/d87"])["frus:frus1961-63v25/d87"]
    assert "land-edwin-h (Member, Ad Hoc Committee on Space)" in got
