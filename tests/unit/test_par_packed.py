"""par.Packed: pages kept compressed until they are taken."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from bib import par


def test_a_page_comes_back_as_it_went_in():
    d = par.Packed()
    d["a.html"] = page = "<p>Phạm Hồng 范鸿 “so”</p>" * 500
    d["b.html"] = ""
    assert d["a.html"] == page and d.get("b.html") == "" and d.get("c.html") is None
    assert list(d) == ["a.html", "b.html"] and "a.html" in d
    assert dict(d.items()) == {"a.html": page, "b.html": ""} and list(d.values()) == [page, ""]
    assert len(dict.__getitem__(d, "a.html")) < len(page) / 10
