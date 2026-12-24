"""./bib links: a link to a page only the site's own build makes (patches.html) is not a missing page; another is."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from bib import build, cli


def test_the_patch_viewer_is_not_missing(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(build, "OUT", str(tmp_path))
    page = tmp_path / "series.html"
    page.write_text('<a href="patches.html">Patches</a>', encoding="utf-8")
    assert cli.cmd_links(None, None) == 0
    page.write_text('<a href="patches.html">Patches</a> <a href="nowhere.html">x</a>', encoding="utf-8")
    assert cli.cmd_links(None, None) == 1
    assert "nowhere.html: no such page" in capsys.readouterr().out
