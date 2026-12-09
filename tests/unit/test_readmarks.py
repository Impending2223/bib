"""readmarks.py: an entry's version (the words the pages show: a hidden tag leaves it, a shown change alters it; one
entry, one version, whatever page renders it), the calendar's headings in the file (STYLE 2, 4), the file and its cache
when a build makes one family alone, and the assets on the pages that need them. On the fixture: the calendar's April
and August 1961."""
import copy
import json
import os
import re

import pytest

from bib import build, cjk, readmarks, store


@pytest.fixture(scope="module")
def series():
    return store.Series()


@pytest.fixture(scope="module")
def cal(series):
    return series.lists["cal"]


@pytest.fixture(autouse=True)
def fresh():
    readmarks.reset()
    yield
    readmarks.reset()


def entry(cal, eid):
    return next(e for _, e in cal.entries() if e["id"] == eid)


def v(series, e):
    readmarks.reset()
    return readmarks.version(series, e)


E1 = "cal.1961-04-12.china-leadership-3"     # a line, footnoted sources, a note with "To check:" and "Names:"


def test_version_form(series, cal):
    e = entry(cal, E1)
    h = v(series, e)
    assert re.fullmatch(r"[0-9a-f]{8}", h)
    assert v(series, e) == h                                   # the same every time


@pytest.mark.parametrize("tags", [["topic:berlin"], ["status:verified", "todo"], ["ok:thread-first"],
                                  ["source:frus", "name:hidden-person"]])
def test_hidden_tags_leave_the_version(series, cal, tags):
    e = entry(cal, E1)
    h = v(series, e)
    e2 = copy.deepcopy(e)
    e2["tags"] = list(e2.get("tags") or []) + tags
    assert v(series, e2) == h
    e3 = copy.deepcopy(e)
    e3["tags"] = []                                           # every tag gone: what shows, the same
    assert v(series, e3) == h


@pytest.mark.parametrize("field,change", [
    ("c", lambda c: c + " One word more."),
    ("c", lambda c: c.replace(",", ";", 1)),
    ("n", lambda n: n + " Check: the hour."),
    ("n", lambda n: n.replace("Names:", "Names: Rusk,", 1)),
    ("when", lambda w: "Apr. 13"),
    ("date", lambda d: "1961-04-13"),
    ("gloss", lambda g: "A gloss under the entry."),
])
def test_a_shown_change_alters_the_version(series, cal, field, change):
    e = entry(cal, E1)
    h = v(series, e)
    e2 = copy.deepcopy(e)
    e2[field] = change(e2.get(field) or "")
    assert v(series, e2) != h


def test_the_cut_marks_and_a_links_address_leave_it(series, cal):
    """A part's number is stored in the line but not shown; a link's address is not its words."""
    e = {"id": "cal.1961-04-02.x", "when": "Apr. 2", "date": "1961-04-02", "thread": "cuba",
         "c": "Rusk to Dobrynin: the talks will resume.", "n": "[The record](https://example.org/a)."}
    h = v(series, e)
    e2 = dict(e, n="[The record](https://example.org/b).", cuts=[[17, 1]])
    assert v(series, e2) == h
    e3 = dict(e, n="[The records](https://example.org/a).")
    assert v(series, e3) != h


def rv(html):
    return re.search(r'\sdata-rv="([0-9a-f]{8})"', html).group(1)


def test_one_version_on_every_page(series, cal):
    """The calendar's rendering, a Names page's (home), a thread's page with its own firsts (cjk.as_page): one version,
    though a first citation in full on one page is a short one on another."""
    hit = series.get(E1)
    lst, sec, e = hit
    th = build.list_text_html(series, cal.key)
    on_cal = build.entry_html(series, lst, sec, e, th, rubric="")
    on_names = build.entry_html(series, lst, sec, e, th, rubric="", home="zhou-enlai")
    with cjk.as_page(series, lst, [e], "threads-x"):
        on_thread = build.entry_html(series, lst, sec, e, build.list_text_html(series, cal.key), rubric="")
    assert rv(on_cal) == rv(on_names) == rv(on_thread) == readmarks.HASH[E1]


def test_thread_statements_carry_none(series, cal):
    te = next(e for _, e in cal.entries() if e["id"].startswith("cal.thread."))
    hit = series.get(te["id"])
    html = build.entry_html(series, hit[0], hit[1], te, build.list_text_html(series, cal.key))
    assert "data-rv=" not in html


# ---------------------------------------------------------------- the calendar's headings (STYLE 2, 4)

def li(i, h="00000000"):
    return f'<li id="{i}" data-cl="1" data-rv="{h}"><span class="c">x</span></li>'


def test_headings_by_level_and_the_year_across_its_parts():
    p1 = ('<h1>1962, January–June</h1><h3 id="contents">Contents</h3><h2 id="th-cal1962H1">Threads</h2>'
          '<h2 class="yh" id="y1962" data-short="1962">1962</h2><div class="day mo yr"><ol class="e">' + li("a") + "</ol></div>"
          '<h2 id="196201">January 1962</h2><div class="day mo"><div class="dh"><span class="dn">January</span></div>'
          '<ol class="e">' + li("b") + '</ol></div><h3 class="wk" id="wk1962-01-07">Week 2</h3>'
          '<div class="day sun" id="d1962-01-07" data-h="4"><div class="dh"><span class="dn">Sunday</span></div>'
          '<ol class="e">' + li("c") + li("d") + '</ol></div>'
          '<div class="day ix" id="ix-1962-01-07-after" data-h="4"><div class="dh"><span class="dn">Jan. 7 bis</span></div>'
          '<ol class="e">' + li("e") + "</ol></div>")
    p2 = ('<h1>1962, July–December</h1><h2 id="th-cal1962H2">Threads</h2><h2 id="196207">July 1962</h2>'
          '<div class="day" id="d1962-07-01" data-h="4"><div class="dh"><span class="dn">Sunday</span></div></div>'
          '<ol class="e">' + li("f") + li("c") + "</ol>"
          '<h2 class="yh" id="y1963">1963</h2><h2 id="196301">January 1963</h2>'
          '<div class="day" id="d1963-01-01" data-h="4"></div><ol class="e">' + li("g") + "</ol>")
    order, ranges = readmarks.headings([p1, p2])
    assert [i for i, _ in order] == list("abcdefg")            # an entry once, at its first place
    assert ranges["y1962"] == [0, 6]                           # the year across its parts, to the next year
    assert ranges["196201"] == [1, 4]
    assert ranges["wk1962-01-07"] == [2, 3]
    assert ranges["d1962-01-07"] == [2, 2]
    assert ranges["ix-1962-01-07-after"] == [4, 1]
    assert ranges["196207"] == [5, 1] and ranges["d1962-07-01"] == [5, 1]   # a day's list after its closed div
    assert ranges["y1963"] == [6, 1] and ranges["196301"] == [6, 1]
    assert "contents" not in ranges and "th-cal1962H1" not in ranges        # no entries under them


# ---------------------------------------------------------------- the file and its cache (STYLE 2)

@pytest.fixture
def cache(tmp_path, monkeypatch):
    monkeypatch.setattr(readmarks, "CACHE", str(tmp_path / "cache" / "readmarks.json"))
    return tmp_path


def load(out):
    d = os.path.join(out, readmarks.SUB)
    name = json.load(open(os.path.join(d, "now.json")))["marks"]
    assert re.fullmatch(r"marks-[0-9a-f]{10}\.json", name)
    return json.load(open(os.path.join(d, name), encoding="utf-8"))


def test_the_file_and_a_build_of_one_family(series, cal, cache):
    out = str(cache / "build")
    a, b = "cal.1961-04-12.china-leadership-3", "cal.1961-04-17.cuba"
    page = ('<h2 id="196104">April 1961</h2><div class="day" id="d1961-04-12" data-h="4">'
            f'<ol class="e"><li id="{a}" data-rv="{readmarks.version(series, entry(cal, a))}"></li></ol></div>'
            f'<div class="day" id="d1961-04-17" data-h="4"><ol class="e"><li id="{b}" data-rv="00000000"></li></ol></div>')
    readmarks.scan(page, 1)
    readmarks.group("th", "cuba", [b])
    readmarks.member("nm", "zhou-enlai", a)
    readmarks.member("nm", "zhou-enlai", a)
    readmarks.write(out, series)
    d = load(out)
    ids = [x[0] for x in d["e"]]
    assert ids[:2] == [a, b]                                    # the calendar's order first
    assert len(ids) == len({e["id"] for _, e in cal.entries() if "when" in e and not e["id"].startswith("cal.thread.")})
    assert all(re.fullmatch(r"[0-9a-f]{8}", h) for _, h in d["e"])   # every entry's, from the data
    assert dict(d["e"])[b] == readmarks.HASH[b]                 # the data's, not a page's stale one
    assert d["c"]["196104"] == [0, 2] and d["c"]["d1961-04-17"] == [1, 1]
    assert d["g"]["th:cuba"] == [1] and d["g"]["nm:zhou-enlai"] == [0]
    # a later build of the names alone keeps the calendar's headings and the threads' groups (the cache)
    readmarks.reset()
    readmarks.member("nm", "rusk-dean", b)
    readmarks.write(out, series)
    d2 = load(out)
    assert d2["c"] == d["c"] and [x[0] for x in d2["e"]][:2] == [a, b]
    assert d2["g"]["th:cuba"] == [1] and d2["g"]["nm:rusk-dean"] == [1]
    assert "nm:zhou-enlai" not in d2["g"]                       # a family built again is the new build's whole
    assert len([f for f in os.listdir(os.path.join(out, readmarks.SUB)) if f.startswith("marks-")]) == 1


def test_inject_off_by_default(cache, monkeypatch):
    monkeypatch.delenv("BIB_READMARKS", raising=False)
    page = "<html><head></head><body><main><ol class=\"e\"><li id=\"x\" data-rv=\"0a0b0c0d\"></li></ol></main></body></html>"
    assert readmarks.inject(page, str(cache / "build")) == page


def test_inject_once_and_only_where_needed(cache, monkeypatch):
    monkeypatch.setenv("BIB_READMARKS", "1")
    out = str(cache / "build")
    page = "<html><head></head><body><main><ol class=\"e\"><li id=\"x\" data-rv=\"0a0b0c0d\"></li></ol></main></body></html>"
    got = readmarks.inject(page, out)
    assert got.count('class="rd-css"') == 1 and got.count('class="vis-css"') == 1
    assert re.search(r'<script src="read/idb-keyval-6\.2\.1-[0-9a-f]{10}\.js"></script>\n<script src="read/readmarks-[0-9a-f]{10}\.js">', got)
    assert readmarks.inject(got, out) == got                    # once
    assert readmarks.inject("<html><head></head><body><p>Works</p></body></html>", out).count("<script") == 0
    for rel in readmarks.assets(out):
        assert os.path.exists(os.path.join(out, rel))
    assert open(os.path.join(out, readmarks.assets(out)[1]), "rb").read() == open(readmarks.IDB, "rb").read()
