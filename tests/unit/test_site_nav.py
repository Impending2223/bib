"""The site's navigation and Names links (the owner, Dec. 16, 2026): a contents link to the year, month or day first on
its page goes to the page's top (contents.py, STYLE 9); a "Names:" link holds the name's characters with the name
(build.Linker.names_markup; cjk.py, STYLE 3). The unread counts' links (readmarks.js, first, target and the
panel's summary) are run in node where node is there, as test_maps.py runs vnmap.js. On the fixture."""
import json
import os
import shutil
import subprocess

import pytest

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


# ---------------------------------------------------------------- the unread counts' links (readmarks.js, run in node)
JS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "tools", "bib",
                  "readmarks.js")


def _slice(js, start, end):
    a = js.index(start)
    return js[a:js.index(end, a)]


def _run(tmp_path, body):
    js = open(JS, encoding="utf-8").read()
    code = ("var SRC, UNREAD, sum={}, total=null, PAGE=new Map();\n"
            "function unread(id){ return UNREAD.has(id); }\n"
            "function fmt(n){ return n.toLocaleString('en-US'); }\n"
            "function root(src){ SRC=src; var document={querySelector:function(){ return src===null?null:"
            "{getAttribute:function(){ return SRC; }}; }};\n"
            + _slice(js, "var me=", "function eid") + " return ROOT; }\n"
            "var ROOT='../';\n"
            + _slice(js, "function first(h)", "// ----") + _slice(js, "function summary()", "// ----")
            + "function A(attrs){ return {getAttribute:function(k){ return k in attrs?attrs[k]:null; }}; }\n"
            "function H(ids,o){ o=o||{}; return {ids:new Set(ids), lis:new Map(o.lis||[]), via:new Map(o.via||[]),"
            " rg:o.rg||null, el:o.el||null, n:o.n||0, ch:0}; }\n" + body)
    p = tmp_path / "rm.js"
    p.write_text(code, encoding="utf-8")
    out = subprocess.run([shutil.which("node"), str(p)], capture_output=True, text=True, timeout=60)
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)


@pytest.mark.skipif(not shutil.which("node"), reason="node is not installed: the unread counts' links are not run")
def test_unread_count_links_to_the_first_unread_entry(tmp_path):
    """A count links to the first unread entry it counts: on this page by its li's id; else on the page its link goes
    to, a person's ('key~id') or a thread's or place's ('t-id'); else the permalink resolver at the site's root."""
    got = _run(tmp_path, r"""
UNREAD=new Set(['b','c']);
var nm=A({'data-rg':'nm:kennedy-jf','href':'names-k.html#kennedy-jf'}), th=A({'data-rg':'th:cuba','href':'th-cuba.html'});
console.log(JSON.stringify([
  target(H(['a','b','c'],{lis:[['b',{id:'kennedy-jf~b',classList:{contains:()=>false}}]]})),
  target(H(['a','b'],{rg:'nm:kennedy-jf',el:nm})),
  target(H(['a','c'],{rg:'th:cuba',el:th})),
  target(H(['a','b'],{via:[['b',nm]]})),
  target(H(['a','b'])),
  target(H(['a'])),
  root('../read/readmarks-abc.js'), root('read/readmarks-abc.js'), root(null)
]));""")
    assert got == ["#kennedy-jf~b", "names-k.html#kennedy-jf~b", "th-cuba.html#t-c", "names-k.html#kennedy-jf~b",
                   "../e.html#b", "", "../", "", ""]


@pytest.mark.skipif(not shutil.which("node"), reason="node is not installed: the unread counts' links are not run")
def test_the_panels_link_is_escaped(tmp_path):
    """The panel's count links to the first unread entry, the link's '&' and '"' escaped; none when none is unread."""
    got = _run(tmp_path, r"""
UNREAD=new Set(['x"&y']);
total=H(['a','x"&y'],{n:1}); summary(); var one=sum.innerHTML;
UNREAD=new Set(); total=H(['a'],{n:0}); summary();
console.log(JSON.stringify([one, sum.innerHTML]));""")
    assert got == ['Unread in the calendar: <a href="../e.html#x&quot;&amp;y"><b>1</b></a> of 2 entries.',
                   "Unread in the calendar: <b>0</b> of 1 entries."]
