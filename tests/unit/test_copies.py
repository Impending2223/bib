"""The copies whose addresses cannot be worked out from the cite (tools/bib/copies.py, STYLE 1-4)."""
import pytest

from tools.bib import copies, markup

K = "w.keesings-contemporary-archives"
U = "https://web.stanford.edu/group/tomzgroup/pmwiki/uploads/1363-1961-xx-xx-ks-a-JZW.pdf"


@pytest.fixture(autouse=True)
def labels(monkeypatch):
    monkeypatch.setattr(markup, "WORKS", lambda c: "*Keesing's*" if c == K else None)
    monkeypatch.setattr(markup, "WORKS_ID", lambda c: c)


def test_the_page_of_the_copy():
    assert copies.url_for(K, 17975) == U + "#page=1"
    assert copies.url_for(K, 17980) == U + "#page=6"
    assert copies.url_for(K, 17981) is None
    assert copies.url_for("w.other", 17975) is None


def test_the_whole_cite_is_the_link():
    h = markup.to_html(f"[[{K}]], 17976 (the attack).")
    assert h == f'<a href="{U}#page=2"><i>Keesing\'s</i>, 17976</a> (the attack).'


def test_a_span_goes_to_its_first_page():
    assert f'{U}#page=2"><i>Keesing\'s</i>, 17976–77</a>' in markup.to_html(f"[[{K}]], 17976–77.")


def test_a_page_not_listed_stays_a_card():
    h = markup.to_html(f"[[{K}]], 18013.")
    assert "stanford" not in h and "works" in h and h.endswith(", 18013.")


def test_a_cite_already_linked_stays():
    h = markup.to_html(f"[[{K}]], [17976](https://example.org/a.pdf)")
    assert "stanford" not in h and "example.org" in h


def test_a_row_out_of_form_is_refused(tmp_path):
    for i, row in enumerate(("{pages: 5, url: 'https://a.b/c', pdf: 1, seen: x}",
                             "{pages: 9-5, url: 'https://a.b/c', pdf: 1, seen: x}",
                             "{pages: 5-9, url: 'https://a.b/c#page=2', pdf: 1, seen: x}")):
        f = tmp_path / f"r{i}.yaml"
        f.write_text(f"w.x:\n  - {row}\n")
        with pytest.raises(ValueError):
            copies.rows(str(f))
    f = tmp_path / "two.yaml"
    f.write_text("w.x:\n" + "".join(f"  - {{pages: {p}, url: 'https://a.b/c', pdf: 1, seen: x}}\n" for p in ("5-9", "9-12")))
    with pytest.raises(ValueError):
        copies.rows(str(f))
