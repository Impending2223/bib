"""The calendar's ebook made a page at a time (tools/bib/calbook.py, STYLE 4 and 8): the anchors, the inner links and
the files are what they were when every page's tree was kept."""
import zipfile

from bib import calbook, ebooks

PAGE = """<!DOCTYPE html><html><head><style>:root{--ink:#111}.day{color:var(--ink)}</style></head><body><main>%s</main></body></html>"""
JAN = """<h3 class="wk" id="wk-1961-01-01">Week of Jan. 1</h3>
<div class="day" id="d1961-01-02"><ol class="e"><li id="cal.1961-01-02.cuba">One &amp; <a href="cal1961-02.html#cal.1961-02-03.laos">on</a>
<a href="#d1961-01-02">here</a> <a href="names.html#x">a name</a> <a href="#gone">gone</a> <a href="https://a.org/?a=1&amp;b=2">out</a>
<a href="works.html?a=1&amp;b=2#c">odd</a><script>no()</script></li></ol></div>"""
FEB = """<div class="day" id="d1961-02-03"><ol class="e"><li id="cal.1961-02-03.laos">Two<a href="cal1961-01.html#cal.1961-01-02.cuba">back</a></li>
<li id="cal.1961-01-02.cuba">told again</li></ol></div>"""


def test_a_page_at_a_time(tmp_path, monkeypatch):
    (tmp_path / "cal1961-01.html").write_text(PAGE % JAN, encoding="utf-8")
    (tmp_path / "cal1961-02.html").write_text(PAGE % FEB, encoding="utf-8")
    monkeypatch.setattr(calbook, "BUILD", str(tmp_path))
    monkeypatch.setattr(calbook, "page_keys", lambda: ["cal1961-01", "cal1961-02"])
    monkeypatch.setattr(calbook, "thread_lines", lambda series: lambda i, page: "")
    out, raw, n = calbook.build(str(tmp_path / "c.epub"), series=object())
    assert n == 2 and ebooks.validate(out) == []
    z = zipfile.ZipFile(out)
    a, b = (z.read(f"OEBPS/m1961-0{k}.xhtml").decode() for k in (1, 2))
    assert 'href="m1961-02.xhtml#cal.1961-02-03.laos"' in a          # an anchor of a later page
    assert 'href="#d1961-01-02"' in a and 'href="m1961-01.xhtml#cal.1961-01-02.cuba"' in b
    assert f'href="{calbook.SITE}names.html#x"' in a and f'href="{calbook.SITE}#gone"' not in b
    assert f'href="{calbook.SITE}works.html?a=1&amp;b=2#c"' in a and "https://a.org/?a=1&amp;b=2" in a
    assert b.count('id="cal.1961-01-02.cuba"') == 0 and "told again" in b     # a second id of the name dropped
    assert "One &amp; " in a and "no()" not in a and "\ue000" not in a + b and "data-page" not in a + b
    assert raw == sum(len(z.read(i)) for i in z.namelist() if i != "mimetype")
    nav = z.read("OEBPS/nav.xhtml").decode()
    assert '<a href="m1961-01.xhtml#wk-1961-01-01">Week of Jan. 1</a>' in nav
