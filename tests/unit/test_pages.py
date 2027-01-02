"""pages.py: the pages' budget, the splits it directs, and the links that follow them.

Written Nov. 19, 2026 with the pass (tests/README.md): each row pins what the function returned then.
"""
import pytest

from bib import pages


@pytest.fixture
def plan(monkeypatch):
    """A plan as pages.yaml would hold it: M in three ranges, works by letter, the Executive in two parts."""
    c = {"budget": 1000, "budgets": {"cal": 2000}, "fill": 0.5, "exempt": {"series.html": "the reader"},
         "names": {"m": [{"page": "names-ma-mb", "from": "m", "label": "Ma–Mb"},
                         {"page": "names-mc-mn", "from": "mc", "label": "Mc–Mn"},
                         {"page": "names-mo-mz", "from": "mo", "label": "Mo–Mz"}]},
         "works": {"by": "letter"},
         "executive": {"parts": [{"page": "executive-1953", "label": "One", "sections": ["t195301"]},
                                 {"page": "executive-1957", "label": "Two", "sections": ["t195701"]}]}}
    monkeypatch.setitem(pages._CONF, "c", c)
    yield c
    pages.reset()


FAMILY = [
    ("cal1961H1.html", "cal"), ("cal.html", "cal"), ("cal63.html", "cal"), ("calprimaries.html", "cal"),
    ("cal1967-04.html", "cal"), ("names-m.html", "names"), ("names-ma-mb.html", "names"), ("names.html", "names"),
    ("works-a.html", "works"), ("executive-1961.html", "executive"), ("congress.html", "congress"),
    ("kja.html", "kja"), ("series.html", "series"),
]


@pytest.mark.parametrize("name,fam", FAMILY)
def test_family(name, fam):
    assert pages.family(name) == fam


def test_budget(plan):
    assert pages.budget("cal1961H1.html") == 2000
    assert pages.budget("names-m.html") == 1000
    assert pages.exempt("series.html") == "the reader"


NAMES = [
    ("m", "macarthur-douglas", "names-ma-mb"), ("m", "mb-x", "names-ma-mb"), ("m", "mc-x", "names-mc-mn"), ("m", "mccarthy-eugene-j", "names-mc-mn"),
    ("m", "mnu", "names-mc-mn"), ("m", "mo", "names-mo-mz"), ("m", "muskie-edmund-s", "names-mo-mz"),
    ("k", "kennedy-john-f", "names-k"),
]


@pytest.mark.parametrize("letter,key,page", NAMES)
def test_names_page(plan, letter, key, page):
    assert pages.names_page(letter, key) == page
    assert pages.names_href(letter, key) == f"{page}.html#{key}"


def test_names_unsplit():
    pages.reset()
    assert pages.names_href("m", "muskie-edmund-s") == "names-m.html#muskie-edmund-s"


def test_names_ranges():
    sizes = [("mao-zedong", 40), ("macarthur-douglas", 40), ("mccarthy-eugene-j", 40), ("mcnamara-robert-s", 40),
             ("muskie-edmund-s", 40), ("morse-wayne", 40)]
    got = pages.names_ranges("m", sizes, 90)
    assert got == [{"page": "names-ma", "from": "m", "label": "Ma"},
                   {"page": "names-mc", "from": "mc", "label": "Mc"},
                   {"page": "names-mo-mz", "from": "mo", "label": "Mo–Mz"}]
    assert pages.names_ranges("m", sizes, 1000) is None        # under the target: no split


def test_pack():
    assert pages.pack([("a", 3), ("b", 3), ("c", 5), ("d", 1)], 6) == [["a", "b"], ["c", "d"]]
    assert pages.pack([("a", 9), ("b", 1)], 6) == [["a"], ["b"]]


def test_sections_parts():
    secs = [("t195301", "Eisenhower, first term", 5), ("t195701", "Eisenhower, second term", 5),
            ("c87", "87th", 2), ("c88", "88th", 2)]
    got = pages.sections_parts("executive", secs, 6)
    assert [p["page"] for p in got] == ["executive-1953", "executive-1957", "executive-87-88"]
    assert got[2]["label"] == "87th–88th"


def test_compress():
    amap = {"ex195301-state": "executive-1953", "ex195301-war": "executive-1953", "t195301": "executive-1953",
            "sources": "executive-1957", "src-x": "executive-1953", "src-y": "executive-1957"}
    c = pages.compress(amap)
    assert c["t"] == {"ex195301": "executive-1953", "t195301": "executive-1953", "sources": "executive-1957"}
    assert c["x"] == {"src-x": "executive-1953", "src-y": "executive-1957"}


PAGE = ('<html><head><title>Exec</title></head><body><header><div id="crumb"><b>Exec</b></div></header>'
        '<main id="doc"><h1>Exec</h1><p><a href="#sources">sources</a></p>'
        '<h2 id="t195301">One</h2><p id="ex195301-state">S</p><a href="#ex195701-state">later</a>'
        '<h2 id="t195701">Two</h2><p id="ex195701-state">S</p><p id="sources">x</p></main></body></html>')


def test_cut(plan):
    out = pages.cut("executive", PAGE, "Exec")
    assert sorted(out) == ["executive-1953.html", "executive-1957.html", "executive.html"]
    one = out["executive-1953.html"]
    assert "<title>Exec: One</title>" in one and '<div id="crumb"><b>Exec: One</b>' in one
    assert 'href="executive-1957.html#ex195701-state"' in one          # another part's anchor
    assert 'href="executive-1957.html#sources"' in one                 # from the intro, to its part
    assert 'id="ex195701-state"' not in one
    assert pages.MAPS["executive"]["ex195701-state"] == "executive-1957"
    idx = out["executive.html"]
    assert 'href="executive-1953.html#t195301"' in idx and "location.replace" in idx


def test_route(plan):
    pages.cut("executive", PAGE, "Exec")
    pages.WORKS.update({"w.beschloss-crisis-years": "works-b"})
    html = ('<a href="executive.html#ex195701-state">x</a><a href="names-m.html#mccarthy-eugene-j">y</a>'
            '<a href="works.html#w.beschloss-crisis-years">z</a><a href="cal.html#x">c</a>'
            '<a href="https://example.org/works.html#w.beschloss-crisis-years">e</a>')
    got = pages.route(html)
    assert 'href="executive-1957.html#ex195701-state"' in got
    assert 'href="names-mc-mn.html#mccarthy-eugene-j"' in got
    assert 'href="works-b.html#w.beschloss-crisis-years"' in got
    assert 'href="cal.html#x"' in got
    assert 'href="https://example.org/works-b.html#w.beschloss-crisis-years"' in got   # a base url kept (lives.SITE)


def test_route_inactive():
    pages.reset()
    html = '<a href="names-m.html#mccarthy-eugene-j">y</a>'
    assert pages.route(html) == html


def test_part_fields():
    base = {"from": "1967-01-01", "page": "cal1967H1", "title": "Calendar, January–June 1967: the 90th Congress's first session"}
    f, span = pages._part_fields(base, "Q", ["1967-01", "1967-02", "1967-03"], "1967-01-01")
    assert f == {"from": "1967-01-01", "page": "cal1967Q1", "abbr": "Cal. Jan.–Mar. 1967",
                 "called": "the calendar of January–March 1967",
                 "title": "Calendar, January–March 1967: the 90th Congress's first session",
                 "span": "Jan. 1–Mar. 31, 1967", "page_title": "Calendar, January–March 1967",
                 "h1": "1967, January–March", "lede": "Executive, legislative, judicial, and state events of January–March 1967."}
    assert span == ("1967-01-01", "1967-03-31")
    f, span = pages._part_fields(base, "M", ["1967-04"])
    assert (f["page"], f["abbr"], f["span"], f["h1"]) == ("cal1967-04", "Cal. Apr. 1967", "Apr. 1–30, 1967", "1967, April")


BY_RULE = [
    ("cal1964-01.thread.cuba", "cal1964-01"),      # a month's page, its name whole (not cal1964)
    ("th-cal1964-01", "cal1964-01"),
    ("cal1964Q1.thread.cuba", "cal1964Q1"),
    ("cal1964.thread.cuba", "cal1964"),
    ("ind-cal1964-cpi", "cal1964"),
]


@pytest.mark.parametrize("anchor,page", BY_RULE)
def test_by_rule_month_page_whole(monkeypatch, anchor, page):
    """calsplit.by_rule: a part's page named in an anchor, a month's with its hyphen."""
    from bib import calsplit

    class L:
        key = "cal"
    monkeypatch.setattr(calsplit, "parts", lambda lst: [{"page": p} for p in
                                                         ("cal", "cal1964", "cal1964Q1", "cal1964-01")])
    monkeypatch.setattr(calsplit, "years", lambda lst: {})
    assert calsplit.by_rule(L, anchor) == page


def test_index_anchor_of_a_piece():
    """The index links a piece of a section cut by its "continued" heading's id, which its page holds."""
    assert pages._anchor("t196101") == "t196101"
    assert pages._anchor("t196101/t196101-departments") == "pgc-t196101-departments"


# ---------------------------------------------------------------- the audit of Nov. 19 (each fix pinned)

def conf_(monkeypatch, c):
    pages.reset()
    monkeypatch.setitem(pages._CONF, "c", c)


ONE = [{"page": "names-ja-johnsonlynda", "from": "j", "label": "Ja–Johnson, Lynda"},
       {"page": "names-johnsonlyndonb", "from": "johnson-lyndon-b", "only": "johnson-lyndon-b",
        "label": "Johnson, Lyndon B."},
       {"page": "names-johnsonm-jz", "from": "johnson-m", "label": "Johnson, M–Jz"}]


@pytest.mark.parametrize("key,page", [
    ("johnson-lyndon-b", "names-johnsonlyndonb"),
    ("johnson-lyndon-a", "names-ja-johnsonlynda"),          # a later person just before him: the page before
    ("johnson-lyndon-c", "names-johnsonm-jz"),              # just after him: the page after, not his
    ("johnson-lyndon-b-jr", "names-johnsonm-jz"),           # his key's extension is another person
    ("johnson-matthew", "names-johnsonm-jz"),
])
def test_one_person_page_holds_him_alone(monkeypatch, key, page):
    conf_(monkeypatch, {"names": {"j": ONE}})
    assert pages.names_page("j", key) == page
    pages.reset()


def test_names_ranges_one_person_bounded():
    sizes = [("ja-x", 40), ("ja-y", 40), ("johnson-lyndon-b", 500), ("johnson-m", 40), ("jz", 40)]
    got = pages.names_ranges("j", sizes, 90, {"johnson-lyndon-b": "Johnson, Lyndon B."})
    mid = got[1]
    assert mid["label"] == "Johnson, Lyndon B." and mid["from"] == mid["only"] == "johnson-lyndon-b"
    assert "only" not in got[0] and "only" not in got[-1]


def test_names_stub_one_person(monkeypatch):
    conf_(monkeypatch, {"names": {"j": ONE}})
    s = pages.names_stub("j", {})
    assert '["johnson-lyndon-b","names-johnsonlyndonb","johnson-lyndon-b"]' in s
    assert "<noscript>" in s
    pages.reset()


def lv(key, n):
    return f'<section class="lv" id="{key}"><h2 class="lvh">{key}</h2>' + "x" * n + "</section>"


def names_built(tmp_path, page, keys):
    body = "".join(lv(k, n) for k, n in keys)
    (tmp_path / f"{page}.html").write_text(f'<html><body><main id="doc">{body}</main></body></html>', encoding="utf-8")


def test_replan_names_keeps_ranges_within_budget(monkeypatch, tmp_path):
    """A letter in ranges planned again: a range within budget kept as it is; only the one over re-cut, its pieces
    beginning and ending where it did."""
    c = {"budget": 3000, "fill": 1.0, "names": {"m": [
        {"page": "names-ma-mb", "from": "m", "label": "Ma–Mb"},
        {"page": "names-mc-mn", "from": "mc", "label": "Mc–Mn"},
        {"page": "names-mo-mz", "from": "mo", "label": "Mo–Mz"}]}}
    conf_(monkeypatch, c)
    names_built(tmp_path, "names-ma-mb", [("macarthur-douglas", 1000)])
    names_built(tmp_path, "names-mc-mn", [("mccarthy-eugene-j", 1500), ("mcnamara-robert-s", 1500),
                                          ("mills-wilbur", 1500)])
    names_built(tmp_path, "names-mo-mz", [("morse-wayne", 1000)])
    rows = pages.measure(str(tmp_path))
    got = pages.propose(str(tmp_path), rows)["names"]["m"]
    assert got[0] == c["names"]["m"][0] and got[-1] == c["names"]["m"][-1]
    mid = got[1:-1]
    assert len(mid) >= 2 and mid[0]["from"] == "mc"
    assert mid[0]["label"].startswith("Mc–") and mid[-1]["label"].endswith("–Mn")
    assert mid[0]["page"].startswith("names-mc-") and mid[-1]["page"].endswith("-mn")
    pages.reset()


def test_a_plan_cuts_a_page_nearly_at_its_budget_too(monkeypatch, tmp_path):
    """STYLE 8: ./bib pages lets it pass; a plan (measure with ROOM) cuts it, and leaves a page with room alone."""
    c = {"budget": 10000, "fill": 0.7, "names": {"m": [
        {"page": "names-ma-mb", "from": "m", "label": "Ma–Mb"}, {"page": "names-mc-mz", "from": "mc", "label": "Mc–Mz"}]}}
    conf_(monkeypatch, c)
    names_built(tmp_path, "names-ma-mb", [("macarthur-douglas", 3000), ("mansfield-mike", 3000)])
    names_built(tmp_path, "names-mc-mz", [("mccarthy-eugene-j", 3000), ("mcnamara-robert-s", 3000), ("mills-wilbur", 3000)])
    size = {r["page"]: r["bytes"] for r in pages.measure(str(tmp_path))}
    assert 9300 < size["names-mc-mz.html"] <= 10000
    assert not any(r["over"] for r in pages.measure(str(tmp_path)))
    got = pages.propose(str(tmp_path), pages.measure(str(tmp_path), pages.ROOM))["names"]["m"]
    assert got[0] == c["names"]["m"][0] and len(got) > 2
    pages.reset()


EXEC_PIECE = ('<html><head><title>Exec</title></head><body><main id="doc"><h1>E</h1>'
              '<h2 class="pgcont" id="pgc-t196501-departments" data-of="t196501" '
              'data-short="Jan. 20, 1965, Departments">Jan. 20, 1965, continued</h2>'
              '<h3 id="t196501-departments" data-short="Departments">Departments</h3>' + "d" * 800 +
              '<h3 id="t196501-state" data-short="State">State</h3>' + "s" * 800 + '</main></body></html>')
EXEC_HEAD = ('<html><head><title>Exec</title></head><body><main id="doc"><h1>E</h1>'
             '<h2 id="t196501" data-short="Jan. 20, 1965">Jan. 20, 1965</h2><p id="ex-head">h</p></main></body></html>')
EXEC_FULL = ('<html><head><title>Exec</title></head><body><header><div id="crumb"><b>Exec</b></div></header>'
             '<main id="doc"><h1>E</h1><h2 id="t196501" data-short="Jan. 20, 1965">Jan. 20, 1965</h2><p id="ex-head">h</p>'
             '<h3 id="t196501-departments" data-short="Departments">Departments</h3>' + "d" * 800 +
             '<h3 id="t196501-state" data-short="State">State</h3>' + "s" * 800 + '</main></body></html>')


def test_replan_a_continued_piece_alone(monkeypatch, tmp_path):
    """executive-1965-departments, a piece of a term, over budget, planned again alone: its pieces by the h2/h3 ids
    cut() knows, and cut() makes them."""
    c = {"budget": 1500, "fill": 1.0, "executive": {"parts": [
        {"page": "executive-1965", "label": "Jan. 20, 1965", "sections": ["t196501"]},
        {"page": "executive-1965-departments", "label": "Jan. 20, 1965, Departments",
         "sections": ["t196501/t196501-departments"]}]}}
    conf_(monkeypatch, c)
    (tmp_path / "executive-1965.html").write_text(EXEC_HEAD, encoding="utf-8")
    (tmp_path / "executive-1965-departments.html").write_text(EXEC_PIECE, encoding="utf-8")
    rows = pages.measure(str(tmp_path))
    assert [r["page"] for r in rows if r["over"]] == ["executive-1965-departments.html"]
    parts = pages.propose(str(tmp_path), rows)["executive"]["parts"]
    assert parts[0] == c["executive"]["parts"][0]                          # kept as it was
    secs = [s for p in parts[1:] for s in p["sections"]]
    assert secs == ["t196501/t196501-departments", "t196501/t196501-state"]
    assert len({p["page"] for p in parts}) == len(parts)
    conf_(monkeypatch, {"executive": {"parts": parts}})
    out = pages.cut("executive", EXEC_FULL, "Exec")
    holds = {pages.MAPS["executive"][a] for a in ("t196501-departments", "t196501-state")}
    assert len(holds) == 2 and all(f"{h}.html" in out for h in holds)
    assert 'id="ex-head"' in out[f"{parts[0]['page']}.html"]
    pages.reset()


def test_retired_never_a_live_page(monkeypatch):
    c = {"names": {"m": [{"page": "names-ma-mb", "from": "m", "label": "Ma–Mb"}]},
         "executive": {"parts": [{"page": "executive-1965", "label": "x", "sections": ["t196501"]}]},
         "works": {"by": "letter"}}
    live = pages.live_pages(c)
    assert {"names-ma-mb", "executive-1965", "works-a", "executive"} <= live
    assert "names-mc-mn" not in live


def test_one_person_page_warned(monkeypatch):
    """./bib pages warns where a page of one person holds another, or a range labelled for one person is unbounded."""
    conf_(monkeypatch, {"names": {"j": ONE[:1] + [dict(ONE[1], only=None)] + ONE[2:]}})
    rows = [{"page": "names-johnsonlyndonb.html", "bytes": 10, "units": 2, "unit": "persons", "budget": 5,
             "over": True, "alone": False, "exempt": None, "stub": False, "family": "names"}]
    text = pages.report(rows)
    assert "warn" in text and "names-johnsonlyndonb" in text
    pages.reset()


# ---------------------------------------------------------------- one person's entry in years (STYLE 6; Dec. 21, 2026)

ZY = [{"page": "names-zhouenlai-1960-61", "from": 1960, "to": 1961, "label": "Zhou Enlai, 1960–61"},
      {"page": "names-zhouenlai-1962", "from": 1962, "to": 1962, "label": "Zhou Enlai, 1962"},
      {"page": "names-zhouenlai-1963-76", "from": 1963, "to": 1976, "label": "Zhou Enlai, 1963–76"}]
ZP = [{"page": "names-za-zhoue", "from": "z", "label": "Za–Zhou, E"},
      {"page": "names-zhouenlai", "from": "zhou-enlai", "only": "zhou-enlai", "label": "Zhou Enlai", "years": ZY},
      {"page": "names-zhouf-zz", "from": "zhou-f", "label": "Zhou, F–Zz"}]


@pytest.mark.parametrize("a,b,text", [(1966, 1966, "1966"), (1960, 1964, "1960–64"), (1898, 1962, "1898–1962"),
                                      (1960, 1961, "1960–61")])
def test_years_text(a, b, text):
    assert pages.years_text(a, b) == text


def test_names_years_packed_no_finer_than_needed():
    """Packed in order to the target, cut only at a year: as few pages as hold it; a year alone only where the years
    beside it do not fit with it; none where one page holds it."""
    sizes = [(1960, 30), (1961, 30), (1962, 50), (1963, 20), (1964, 20), (1976, 5)]
    got = pages.names_years("Zhou Enlai 周恩来", "zhou-enlai", sizes, 70)
    assert got == [{"page": "names-zhouenlai-1960-61", "from": 1960, "to": 1961, "label": "Zhou Enlai, 1960–61"},
                   {"page": "names-zhouenlai-1962-63", "from": 1962, "to": 1963, "label": "Zhou Enlai, 1962–63"},
                   {"page": "names-zhouenlai-1964-76", "from": 1964, "to": 1976, "label": "Zhou Enlai, 1964–76"}]
    assert pages.names_years("Zhou Enlai", "zhou-enlai", sizes, 1000) is None
    assert [q["label"] for q in pages.names_years("Zhou Enlai", "zhou-enlai", sizes, 120)] == [
        "Zhou Enlai, 1960–62", "Zhou Enlai, 1963–76"]                     # never by single years first


@pytest.mark.parametrize("key,page", [
    ("zhou-enlai", "names-zhouenlai-1960-61"),                          # his key and heading: the first page
    ("zhou-enlai~cal.1961-03-02.china-leadership", "names-zhouenlai-1960-61"),
    ("zhou-enlai~cal.1962-01-01.china", "names-zhouenlai-1962"),
    ("fn-zhou-enlai~cal.1962-01-01.china", "names-zhouenlai-1962"),     # its footnotes' anchors with it
    ("fr-zhou-enlai~cal.1970-04.china-2", "names-zhouenlai-1963-76"),
    ("zhou-enlai~cal.1959-12-31.china", "names-zhouenlai-1960-61"),     # before his years: the first
    ("zhou-enlai-x", "names-zhouf-zz"),                                 # another person after him: not his
    ("zhou-e", "names-za-zhoue"),
])
def test_names_page_in_years(monkeypatch, key, page):
    conf_(monkeypatch, {"names": {"z": ZP}})
    assert pages.names_page("z", key) == page
    pages.reset()


def test_names_page_in_years_exception(monkeypatch):
    """An entry the build shows in another year than its id's: by the build's map."""
    conf_(monkeypatch, {"names": {"z": ZP}})
    pages.NAMES["x"] = {"zhou-enlai~cal.1961-12-31.china": "names-zhouenlai-1962"}
    assert pages.names_page("z", "zhou-enlai~cal.1961-12-31.china") == "names-zhouenlai-1962"
    pages.reset()


def test_names_bar_and_sequence_in_years(monkeypatch):
    conf_(monkeypatch, {"names": {"z": ZP}})
    assert [p for p, _ in pages.names_bar("z")] == ["names-za-zhoue", "names-zhouenlai-1960-61",
                                                   "names-zhouenlai-1962", "names-zhouenlai-1963-76", "names-zhouf-zz"]
    seq = pages.names_sequence(["y", "z"])
    assert seq[0] == ("names-y", "Y", "y") and ("names-zhouenlai-1962", "Zhou Enlai, 1962", "z") in seq
    assert "names-zhouenlai" not in [p for p, _, _ in seq]                  # his old page, a stub, not in the bar
    pages.reset()


def test_route_in_years(monkeypatch):
    conf_(monkeypatch, {"names": {"z": ZP}})
    html = ('<a href="names-zhouenlai.html#zhou-enlai">a</a>'
            '<a href="names-zhouenlai.html#zhou-enlai~cal.1965-01-01.china">b</a>'
            '<a href="names-zhouenlai-1960-61.html#fn-zhou-enlai~cal.1962-02-02.china">c</a>'
            '<a href="names-z.html#zhou-enlai">d</a>'
            '<a href="names-zhouenlai-1962.html#doc">e</a>')
    got = pages.route(html)
    assert 'href="names-zhouenlai-1960-61.html#zhou-enlai"' in got
    assert 'href="names-zhouenlai-1963-76.html#zhou-enlai~cal.1965-01-01.china"' in got
    assert 'href="names-zhouenlai-1962.html#fn-zhou-enlai~cal.1962-02-02.china"' in got
    assert got.count('href="names-zhouenlai-1960-61.html#zhou-enlai"') == 2
    assert 'href="names-zhouenlai-1962.html#doc"' in got                    # not his entry's: left
    pages.reset()


def test_live_and_retired_years(monkeypatch):
    c = {"names": {"z": ZP}}
    live = pages.live_pages(c)
    assert {"names-zhouenlai", "names-zhouenlai-1962", "names-zhouenlai-1963-76"} <= live
    conf_(monkeypatch, c)
    assert pages.retired_years_page("names-zhouenlai-1960-64")["only"] == "zhou-enlai"
    assert pages.retired_years_page("names-zhous-zz") is None
    assert pages.year_of_page("names-zhouenlai-1962")[2] == 1 and pages.year_of_page("names-zhouenlai") is None
    pages.reset()


def test_stubs_in_years(monkeypatch):
    """His old page forwards by the same rule; the letter's old page knows his years."""
    conf_(monkeypatch, {"names": {"z": ZP}})
    s = pages.person_stub(ZP[1], {"zhou-enlai~cal.1961-12-31.china": "names-zhouenlai-1962"}, "Zhou Enlai")
    assert '"p":[[1960,"names-zhouenlai-1960-61"],[1962,"names-zhouenlai-1962"],[1963,"names-zhouenlai-1963-76"]]' in s
    assert '"x":{"zhou-enlai~cal.1961-12-31.china":"names-zhouenlai-1962"}' in s and "on 3 pages, by years" in s
    t = pages.names_stub("z", {})
    assert ('["zhou-enlai","names-zhouenlai","zhou-enlai",[[1960,"names-zhouenlai-1960-61"],'
            '[1962,"names-zhouenlai-1962"],[1963,"names-zhouenlai-1963-76"]]]') in t
    assert "/~cal\\.(\\d{4})(?:-(\\d\\d))?/" in t
    y = pages.years_script(ZY, "names-zhouenlai-1962")
    assert '"me":"names-zhouenlai-1962"' in y and "document.getElementById(h)" in y
    pages.reset()


def _years_cache(monkeypatch, tmp_path, data):
    path = tmp_path / ".cache" / "pages-map.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    import json
    path.write_text(json.dumps({"names-years": data}), encoding="utf-8")
    monkeypatch.setattr(pages, "CACHE", str(path))


def test_plan_a_person_in_years(monkeypatch, tmp_path):
    """A page of one person over budget planned in years from the build's measures, his part bounded to him; a range
    holding him alone (not bounded) bounded and labelled by his name."""
    c = {"budget": 3000, "fill": 1.0, "names": {"z": [dict(p) for p in ZP[:1]] + [
        {"page": "names-zhouenlai", "from": "zhou-enlai", "only": "zhou-enlai", "label": "Zhou Enlai"},
        {"page": "names-zhouf-zhoux", "from": "zhou-f", "label": "Zhou, F–Zhou, X"},
        {"page": "names-zhouy-zz", "from": "zhou-y", "label": "Zhou, Y–Zz"}]}}
    conf_(monkeypatch, c)
    _years_cache(monkeypatch, tmp_path, {
        "zhou-enlai": {"letter": "z", "name": "Zhou Enlai", "fixed": 0,
                       "years": [[1960, 2000], [1961, 1000], [1962, 1500], [1963, 500]]},
        "zhou-xuan": {"letter": "z", "name": "Zhou Xuan", "fixed": 100, "years": [[1965, 2000], [1966, 2000]]}})
    out = tmp_path / "build"
    out.mkdir()
    names_built(out, "names-za-zhoue", [("zha", 100)])
    names_built(out, "names-zhouenlai", [("zhou-enlai", 5000)])
    names_built(out, "names-zhouf-zhoux", [("zhou-xuan", 4000)])
    names_built(out, "names-zhouy-zz", [("zhu-de", 100)])
    rows = pages.measure(str(out))
    assert not any(r["alone"] for r in rows)                      # a split by years can bring them in
    got = pages.propose(str(out), rows)["names"]["z"]
    z = got[1]
    assert z["page"] == "names-zhouenlai" and z["only"] == "zhou-enlai"
    assert [(q["page"], q["label"]) for q in z["years"]] == [("names-zhouenlai-1960-61", "Zhou Enlai, 1960–61"),
                                                             ("names-zhouenlai-1962-63", "Zhou Enlai, 1962–63")]
    x = got[2]
    assert x["only"] == "zhou-xuan" and x["label"] == "Zhou Xuan" and x["page"] == "names-zhouf-zhoux"
    assert [q["label"] for q in x["years"]] == ["Zhou Xuan, 1965", "Zhou Xuan, 1966"]
    assert got[0] == c["names"]["z"][0] and got[3] == c["names"]["z"][3]
    pages.reset()


def test_replan_years_keeps_pages_within_budget(monkeypatch, tmp_path):
    """A person in years planned again: a page of his years within budget kept; one over cut again alone, keeping
    its from; a page of one year over reported, not planned (no split by years divides it)."""
    c = {"budget": 3000, "fill": 1.0, "names": {"z": ZP}}
    conf_(monkeypatch, c)
    _years_cache(monkeypatch, tmp_path, {"zhou-enlai": {"letter": "z", "name": "Zhou Enlai", "fixed": 0, "years": [
        [1960, 1000], [1961, 1000], [1962, 3500], [1963, 2000], [1965, 2000], [1976, 10]]}})
    out = tmp_path / "build"
    out.mkdir()
    names_built(out, "names-za-zhoue", [("zha", 100)])
    names_built(out, "names-zhouenlai-1960-61", [("zhou-enlai", 2000)])
    names_built(out, "names-zhouenlai-1962", [("zhou-enlai-y1962", 3500)])
    names_built(out, "names-zhouenlai-1963-76", [("zhou-enlai-y1963", 4010)])
    names_built(out, "names-zhouf-zz", [("zhu-de", 100)])
    rows = pages.measure(str(out))
    alone = {r["page"] for r in rows if r["alone"]}
    assert alone == {"names-zhouenlai-1962.html"}
    got = pages.propose(str(out), rows)["names"]["z"][1]["years"]
    assert got[:2] == ZY[:2]
    assert [(q["from"], q["to"]) for q in got[2:]] == [(1963, 1963), (1965, 1976)]
    text = pages.report(rows)
    assert "the least part of one person's entry" in text
    pages.reset()


K = {"1961": [[1, 900], [2, 900], [5, 900], [8, 1000], [11, 1000]]}


def test_a_year_over_in_halves_then_quarters(monkeypatch, tmp_path):
    """A year over budget in halves; the half still over in quarters; a later plan cuts a half the same way."""
    data = {"letter": "k", "name": "Kennedy, John F.", "fixed": 0, "years": [[1960, 500], [1961, 4700]], "months": K}
    _years_cache(monkeypatch, tmp_path, {"kennedy-john-f": data})
    part = {"page": "names-kennedyjohnf", "from": "kennedy-john-f", "only": "kennedy-john-f", "label": "Kennedy, John F."}
    conf_(monkeypatch, {"budget": 2500, "fill": 1.0, "names": {"k": [dict(part)]}})
    got = pages.person_years(part, "kennedy-john-f", 2500)["years"]
    assert [(q["page"], q["from"], q["to"], q["label"]) for q in got] == [
        ("names-kennedyjohnf-1960", 1960, 1960, "Kennedy, John F., 1960"),
        ("names-kennedyjohnf-1961Q1", "1961-01", "1961-03", "Kennedy, John F., Jan.–Mar. 1961"),
        ("names-kennedyjohnf-1961Q2", "1961-04", "1961-06", "Kennedy, John F., Apr.–June 1961"),
        ("names-kennedyjohnf-1961H2", "1961-07", "1961-12", "Kennedy, John F., July–Dec. 1961")]
    at = lambda a: pages.year_page(got, f"kennedy-john-f~cal.{a}.x")
    assert [at(a)[-6:] for a in ("1961", "1961-03-31", "1961-04", "1961-06-30", "1961-07-01", "1961-12-31", "1965")] == [
        "1961Q1", "1961Q1", "1961Q2", "1961Q2", "1961H2", "1961H2", "1961H2"]
    assert pages._years_data(got, {}, "m").startswith('{"me":"m","p":[[1960,') and '[1961.07,' in pages._years_data(got, {}, "m")
    conf_(monkeypatch, {"budget": 1500, "fill": 1.0, "names": {"k": [dict(part, years=got)]}})
    again = pages.recut_years(dict(part, years=got), {"names-kennedyjohnf-1961H2.html": {"over": True}}, 1500)["years"]
    assert again[:3] == got[:3] and [q["page"][-6:] for q in again[3:]] == ["1961Q3", "1961Q4"]
    assert pages.one_year("names-kennedyjohnf-1961Q1.html") and not pages.one_year("names-kennedyjohnf-1961H2.html")
    pages.reset()


def test_a_half_that_fits_stays_a_half(monkeypatch):
    """A half is held to the budget less ROOM, not to the fill that pages packed together are planned to."""
    conf_(monkeypatch, {"budget": 1000, "fill": 0.7, "names": {}})
    assert pages.whole(700) == 930 and pages.whole(600, 100) == 830
    got = pages.names_years("X", "x", [(1964, 1100)], 700, months=lambda y: {2: 900, 8: 200}, most=930)
    assert [q["page"] for q in got] == ["names-x-1964H1", "names-x-1964H2"]
    pages.reset()


def test_life_chunks_years():
    """The Life's paragraphs and day blocks, each with its first sentence's year; a sentence with none takes the
    year before it."""
    from bib import lives
    s = [lives.sent("", "Undated.", ["A"]), lives.sent("1898-03-05", "Born.", ["B"]),
         lives.sent("1949", "Premier.", ["C"]), lives.sent("x", "Then.", ["D"])]
    c = dict(lives.sent("1961-04-17", "<li>e</li>", para=True, kind="cal"), head='<div class="day"><div class="dh">')
    got = lives.life_chunks(s + [c])
    assert [y for y, _ in got] == ["1898", "1898-03", "1949", "1949", "1961-04"]
    assert lives.life_html(s + [c]) == "".join(h for _, h in got)
    assert got[-1][1].startswith('<div class="day')


def test_a_month_over_budget_is_reported_and_an_old_part_left_out(monkeypatch, tmp_path):
    """A calendar page of half a third of a month over budget is marked, no split asked (a month, a third: a split,
    test_thirds.py); a part of a thread the plan no longer builds, left in build/ by an earlier build, is not measured, so no plan splits it as a thread of its own."""
    monkeypatch.setattr(pages, "conf", lambda: {"budget": 10, "budgets": {"cal": 10},
                                                "threads": {"laos": [{"page": "threads-laos-1960", "from": "1960-01-01"}]}})
    for n in ("cal1960-01", "cal1960-01-mid", "cal1960-01-mid-2", "threads-laos-1960", "threads-laos-1960Q4", "threads-berlin-1961"):
        (tmp_path / f"{n}.html").write_text("<main id=\"doc\">" + "x" * 50, encoding="utf-8")
    rows = {r["page"]: r for r in pages.measure(str(tmp_path))}
    assert rows["cal1960-01-mid-2.html"]["over"] and rows["cal1960-01-mid-2.html"]["alone"]
    assert not rows["cal1960-01.html"]["alone"] and not rows["cal1960-01-mid.html"]["alone"]
    assert not rows["threads-laos-1960.html"]["alone"]
    assert "threads-laos-1960Q4.html" not in rows and "threads-berlin-1961.html" in rows


def _dept(k, short, n):
    return (f'<details class="cgr exu" id="ex196501-{k}"><summary><h4 id="ex196501-{k}-h" class="exuh" data-short="{short}">'
            f'Department of {short}</h4></summary><details class="cgr" id="ex196501-{k}-sub"><summary>A bureau</summary>'
            + "d" * n + "</details></details>")


def test_departments_over_budget_cut_between_departments(monkeypatch, tmp_path):
    """A piece of a term with one h3, over budget: cut between its departments, never inside one; cut() makes the pages,
    the bureaus with their department; a section on two parts stays on the first alone."""
    depts = _dept("state", "State", 900) + _dept("treasury", "Treasury", 300) + _dept("defense", "Defense", 700)
    h3 = '<h3 id="t196501-departments" data-short="Departments">Executive departments</h3>'
    piece = ('<html><head><title>E</title></head><body><main id="doc"><h2 class="pgcont" id="pgc-t196501-departments" '
             'data-of="t196501" data-short="1965, Departments">1965, continued</h2>' + h3 + depts + '</main></body></html>')
    full = ('<html><head><title>E</title></head><body><main id="doc"><h2 id="t196501" data-short="1965">1965</h2>'
            '<p id="ex-head">h</p>' + h3 + depts + '</main></body></html>')
    c = {"budget": 2200, "fill": 1.0, "executive": {"parts": [
        {"page": "executive-1965", "label": "1965", "sections": ["t196501"]},
        {"page": "executive-1965x", "label": "1965", "sections": ["t196501"]},
        {"page": "executive-1965-departments", "label": "1965, Departments", "sections": ["t196501/t196501-departments"]}]}}
    conf_(monkeypatch, c)
    (tmp_path / "executive-1965.html").write_text(EXEC_HEAD, encoding="utf-8")
    (tmp_path / "executive-1965-departments.html").write_text(piece, encoding="utf-8")
    parts = pages.propose(str(tmp_path), pages.measure(str(tmp_path)))["executive"]["parts"]
    assert [p["page"] for p in parts] == ["executive-1965", "executive-1965-departments", "executive-1965-defense"]
    assert parts[2]["sections"] == ["t196501/ex196501-defense"] and parts[1]["label"].endswith("State–Treasury")
    conf_(monkeypatch, {"executive": {"parts": parts}})
    out = pages.cut("executive", full, "E")
    m = pages.MAPS["executive"]
    assert m["ex196501-treasury-sub"] == "executive-1965-departments" and m["ex196501-defense-sub"] == "executive-1965-defense"
    for k in ("departments", "defense"):
        h = out[f"executive-1965-{k}.html"]
        assert h.count("<details") == h.count("</details>")
    pages.reset()
