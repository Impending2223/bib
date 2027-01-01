"""Typographer's marks at the build (tools/bib/smart.py)."""
import pytest

from bib.smart import smarten


@pytest.mark.parametrize("page, want", [
    ('<li><a href="#a">3</a>&ensp;"PL 480": Pub. L.</li>', '<li><a href="#a">3</a>&ensp;“PL 480”: Pub. L.</li>'),     # a footnote's first words
    ('a&nbsp;"b"', 'a&nbsp;“b”'),
    ('He said "no"; "yes", too.', 'He said “no”; “yes”, too.'),
    ('<i>Times</i>\'s "first"', '<i>Times</i>’s “first”'),
])
def test_the_marks_open_and_close(page, want):
    assert smarten(page) == want
