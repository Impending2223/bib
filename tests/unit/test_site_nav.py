"""The site's navigation and Names links (the owner, Dec. 16, 2026): a contents link to the year, month or day first on
its page goes to the page's top (contents.py, STYLE 9); a "Names:" link holds the name's characters with the name
(build.Linker.names_markup; cjk.py, STYLE 3). The unread counts' links (readmarks.js, target) are checked in a
browser, not here. On the fixture."""
from bib import build, contents, store

P1 = ('<nav class="toc" aria-label="Contents"><div id="tocCal" class="tocc">'
      '<a href="#th-cal1962H1" data-id="th-cal1962H1">Threads</a>'
      '<a class="yo" href="#y1962" data-id="y1962">1962</a>'
      '<a href="#196201" data-id="196201">Jan</a><a href="#196202" data-id="196202">Feb</a>'
      '<a href="#d1962-01-01" data-id="d1962-01-01">1</a><a href="#d1962-01-02" data-id="d1962-01-02">2</a>'
      '<a class="oth" href="cal1962H2.html#196207" data-id="196207">Jul</a>'
      '<a class="oth" href="cal1962H2.html#196208" data-id="196208">Aug</a>'
      '<a href="#tb-election-1962">Election</a></div></nav>'
      '<h2 id="th-cal1962H1">Threads</h2><h2 class="yh" id="y1962" data-short="1962">1962</h2>'
      '<div class="day mo"><ol class="e"></ol></div><h2 id="196201">January 1962</h2>'
      '<div class="day ix" id="ix-1962-01-01-before" data-h="4"></div>'
      '<div class="day" id="d1962-01-01" data-h="4"></div><div class="day sun" id="d1962-01-02" data-h="4"></div>'
      '<h2 id="196202">February 1962</h2><p><a href="#196201">January</a></p>')
P2 = ('<h2 id="th-cal1962H2">Threads</h2><h2 id="196207">July 1962</h2><div class="day sun" id="d1962-07-01" '
      'data-h="4"></div><h2 class="yh" id="y1963">1963</h2><h2 id="196301">January 1963</h2>')


def test_tops_are_the_first_year_month_and_day():
    assert contents.tops(P1) == {"y1962", "196201", "d1962-01-01"}
    assert contents.tops(P2) == {"y1963", "196207", "d1962-07-01"}      # its first year heading, wherever it is
    assert contents.tops("<h2>No calendar</h2>") == set()


def test_the_contents_links_to_a_first_go_to_the_top():
    firsts = {"cal1962H1.html": contents.tops(P1), "cal1962H2.html": contents.tops(P2)}
    out = contents.to_top(P1, firsts, "cal1962H1.html")
    nav = out[:out.index("</nav>")]
    assert 'href="#" data-id="y1962"' in nav and 'href="#" data-id="196201"' in nav
    assert 'href="#" data-id="d1962-01-01"' in nav
    assert 'href="#196202"' in nav and 'href="#d1962-01-02"' in nav      # not first: to its anchor
    assert 'href="cal1962H2.html" data-id="196207"' in nav               # another page's first: its top
    assert 'href="cal1962H2.html#196208"' in nav
    assert 'href="#th-cal1962H1"' in nav and 'href="#tb-election-1962"' in nav   # not a year, month or day
    assert out[out.index("</nav>"):] == P1[P1.index("</nav>"):]          # nothing outside the contents
    ix = contents.to_top(P1, firsts, "cal.html")                         # the index: every first by its page
    assert 'href="#196201"' in ix and 'href="cal1962H2.html" data-id="196207"' in ix
    assert contents.to_top(P1, firsts, "cal1962H1.html") == contents.to_top(out, firsts, "cal1962H1.html")


def test_a_names_link_holds_the_characters():
    lk = build.Linker(store.Series())
    got = lk.names_markup("Names: Mao Zedong 毛泽东, Wang Dongxing 汪东兴, Nitze.", "cal")
    assert "[[§nmx:names-m.html#mao-zedong|Mao Zedong 毛泽东]]" in got
    assert "Wang Dongxing 汪东兴," in got and "[[§nmx:" in got.split("汪东兴")[1]     # unlinked: as before
