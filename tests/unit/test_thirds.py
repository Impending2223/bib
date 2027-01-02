"""A month's page split by thirds (calsplit.py, STYLE 17; pages.py, STYLE 7; loose.py, STYLE 6): the cut of the month's
section, what each page holds, the links and the old addresses, the names, and the plan the planner writes."""
import datetime
import json
import os
import re

import pytest

from bib import build, calsplit, contents, daybook, loose, pages, permalink, store

D = datetime.date


def ent(eid, date, when, **k):
    return {"id": eid, "date": date, "when": when, "thread": "cuba", "c": "x", **k}


ENTRIES = [
    ent("cal.1960.cuba", "1960", "1960"),
    ent("cal.1960-01.cuba", "1960-01", "Jan."),
    ent("cal.1960-01.early", "1960-01", "Jan., early", at="before 1960-01-01"),
    ent("cal.1960-01.mid", "1960-01", "Jan., mid-", at="before 1960-01-11"),
    ent("cal.1960-01.late", "1960-01", "Jan., late", at="before 1960-01-21"),
    ent("cal.1960-01.after", "1960-01", "Jan., after the 10th", at="after 1960-01-10"),
    ent("cal.1960-01-08.cuba", "1960-01-08", "Jan. 8–22", end="1960-01-22"),
    ent("cal.1960-01-10.cuba", "1960-01-10", "Jan. 10"),
    ent("cal.1960-01-11.cuba", "1960-01-11", "Jan. 11"),
    ent("cal.1960-01-31.cuba", "1960-01-31", "Jan. 31"),
    ent("cal.1960-02-01.cuba", "1960-02-01", "Feb. 1"),
]


def fields(kind, mk, first=False):
    f = pages._part_fields({"title": "Calendar, January 1960: the session"}, kind, mk)[0]
    if first:
        f.pop("from")
    return f


THIRDS = [("T", ["1960-01-01", "1960-01-10"]), ("T", ["1960-01-11", "1960-01-20"]), ("T", ["1960-01-21", "1960-01-31"])]


def a_list(units=THIRDS):
    secs = [{"id": "196001", "old_id": "jan60", "title": "January 1960", "from": "1960-01-01", "to": "1960-01-31"},
            {"id": "196002", "title": "February 1960", "from": "1960-02-01", "to": "1960-02-29"}]
    split = [fields(k, mk, not i) for i, (k, mk) in enumerate(units)] + [fields("M", ["1960-02"])]
    lst = store.List("cal", {"kind": "calendar", "sections": secs, "split": split,
                             "retired_parts": [{"page": "cal1960-01", "from": "1960-01-01", "to": "1960-01-31"}]},
                     {"key": "cal", "abbr": "Cal."})
    for e in ENTRIES:
        lst.sections[1 if e["date"][5:7] == "02" else 0].entries.append(dict(e))
    return lst


def clear():
    for c in (loose._HOSTS, calsplit._ANCHORS, calsplit._RANGE, calsplit._BOUNDS, calsplit._PIECES, calsplit._HALF,
              calsplit.REAL, daybook._YEARS):
        c.clear()


@pytest.fixture
def lst(monkeypatch):
    clear()
    monkeypatch.setitem(calsplit.CUR, "half", None)
    monkeypatch.setitem(calsplit.CUR, "mode", "list")
    yield a_list()
    clear()


def ids(sec):
    return [e["id"] for e in sec.entries]


def test_pieces(lst):
    a, b, c, feb = calsplit.pieces(lst)
    assert [p.id for p in (a, b, c, feb)] == ["196001", "196001-11", "196001-21", "196002"]
    assert feb is lst.sections[1] and a.cut_of is lst.sections[0]
    assert (b.extra["from"], b.extra["to"]) == ("1960-01-11", "1960-01-20")
    assert [p.title for p in (a, b, c)] == ["January 1960", "Mid-January 1960", "Late January 1960"]
    assert a.extra["old_id"] == "jan60" and "old_id" not in b.extra
    # the undated block and the year's on the first; each third's loose days on it; "after Jan. 10" with the 10th
    assert ids(a) == ["cal.1960.cuba", "cal.1960-01.cuba", "cal.1960-01.early", "cal.1960-01.after",
                      "cal.1960-01-08.cuba", "cal.1960-01-10.cuba"]
    assert ids(b) == ["cal.1960-01.mid", "cal.1960-01-11.cuba"]
    assert ids(c) == ["cal.1960-01.late", "cal.1960-01-31.cuba"]
    assert lst.sections[0].id == "196001" and len(lst.sections[0].entries) == 10        # the data's own, unchanged


def test_pieces_follow_the_entries(lst):
    calsplit.pieces(lst)
    lst.sections[0].entries.append(ent("cal.1960-01-12.cuba", "1960-01-12", "Jan. 12"))
    assert "cal.1960-01-12.cuba" in ids(calsplit.pieces(lst)[1])


def test_a_calendar_of_whole_months_is_not_cut(lst):
    lst.data["split"] = [fields("M", ["1960-01"], True), fields("M", ["1960-02"])]
    assert calsplit.pieces(lst) == lst.sections
    assert calsplit.years(lst) == {"1960-01": "cal1960-01", "1960-02": "cal1960-02"}


def test_ranges_and_halves(lst):
    assert calsplit.part_range(lst, 2) == (D(1960, 1, 11), D(1960, 1, 20))
    assert calsplit.part_range(lst, 3) == (D(1960, 1, 21), D(1960, 1, 31))
    assert calsplit.half_of_section(lst, lst.sections[0]) == 1
    at = {e["id"]: calsplit.half_of_entry(lst, s, e) for s, e in lst.entries()}
    assert at["cal.1960.cuba"] == at["cal.1960-01.cuba"] == at["cal.1960-01-10.cuba"] == 1
    assert at["cal.1960-01.mid"] == at["cal.1960-01-11.cuba"] == 2
    assert at["cal.1960-01.late"] == 3 and at["cal.1960-02-01.cuba"] == 4


@pytest.fixture
def built(lst, monkeypatch):
    """Each part's sections as the build lays them out, the entries' words left out, its links routed."""
    monkeypatch.setattr(build, "entry_html", lambda s, l, sec, e, *a, **k: f'<li id="{e["id"]}"></li>')
    monkeypatch.setattr(build, "thread_name", lambda l, t: "Cuba")
    monkeypatch.setattr(daybook, "end_of", lambda e: D.fromisoformat(e.get("end") or e["date"]))
    out = {}
    for h, p in enumerate(calsplit.parts(lst), start=1):
        monkeypatch.setitem(calsplit.CUR, "half", h)
        html = "\n".join(x for sec in calsplit.sections(lst, h)
                         for x in build.section_body(None, lst, sec, lambda s: s.id, lambda t, f: t))
        out[p["page"]] = calsplit.route(html, lst, h)
    monkeypatch.setitem(calsplit.CUR, "half", None)
    return out


def order(html):
    return re.findall(r'id="([^"]+)"', html)


def test_the_pages(built):
    early, mid, late = (order(built[f"cal1960-01-{x}"]) for x in ("early", "mid", "late"))
    assert early[0] == "y1960" and early.index("196001") < early.index("cal.1960-01.cuba") < early.index("d1960-01-01")
    assert early[-1] in ("ix-1960-01-10-after", "cal.1960-01.after") and "d1960-01-11" not in early
    assert mid[:4] == ["196001-11", "ix-1960-01-11-before", "cal.1960-01.mid", "d1960-01-11"]    # opens with its own
    assert mid[-1] == "d1960-01-20" and "y1960" not in mid
    assert late[:4] == ["196001-21", "ix-1960-01-21-before", "cal.1960-01.late", "d1960-01-21"]
    assert late[-2:] == ["d1960-01-31", "cal.1960-01-31.cuba"]


def test_continuing_from_an_earlier_third(built):
    back = 'href="cal1960-01-early.html#cal.1960-01-08.cuba"'
    assert built["cal1960-01-mid"].count(back) == 10          # Jan. 11-20
    assert built["cal1960-01-late"].count(back) == 2          # Jan. 21, 22
    assert built["cal1960-01-early"].count('href="#cal.1960-01-08.cuba"') == 2


def test_seams_and_top_bar(built):
    mid = built["cal1960-01-mid"]
    assert '<a href="cal1960-01-early.html#d1960-01-10">‹ Jan. 10, 1960, in Cal. Early Jan. 1960</a>' in mid
    assert '<a href="cal1960-01-late.html#196001-21">Jan. 21, 1960, in Cal. Late Jan. 1960 ›</a>' in mid
    assert 'data-crumb="1960 / Jan. / 中" data-up="cal1960-01-early.html#196001" data-ytop="cal1960-01-early.html#y1960"' in mid
    assert 'data-crumb="1960 / Feb."' in built["cal1960-02"]


def test_heading_and_top_bar_marked(lst):
    assert calsplit.zh_marked("1960, Mid-January 一月中旬") == (
        '1960, Mid-January <span class="zh1" lang="zh">一月中旬</span>')
    assert ".zh1{white-space:nowrap}" in calsplit.STYLE
    head = '<div id="crumb"><b>Calendar, Mid-January 1960</b></div>'
    assert calsplit.top_bar(lst, 2, head) == (
        '<div id="crumb" data-top="1960 / Jan. / 中"><b>1960 / Jan. / <span class="zh1" lang="zh">中</span></b></div>')
    assert calsplit.top_bar(lst, 4, head) == head             # a whole month's page: as it was


def test_the_split_map_is_the_pages(lst, built):
    """calsplit.anchors, by the data, places every day and entry where the page has it."""
    bags = calsplit.anchors(lst)
    for bag, html in zip(bags, built.values()):
        assert {x for x in order(html) if not x.startswith("wk")} <= bag


ANCHORS = [("d1960-01-10", "early"), ("d1960-01-11", "mid"), ("d1960-01-31", "late"), ("196001", "early"),
           ("196001-11", "mid"), ("ix-1960-01-month", "early"), ("ix-1960-01-21-before", "late"), ("wk1960-01-17", "mid"),
           ("y1960", "early"), ("cal.1960-01-15.cuba", "mid"), ("cal.1960-01.cuba", "early"),
           ("cal1960-01-mid.thread.cuba", "mid"), ("ind-cal1960-01-early-cpi", "early"), ("th-cal1960-01-late", "late")]


@pytest.mark.parametrize("anchor,third", ANCHORS)
def test_by_rule(lst, anchor, third):
    assert calsplit.by_rule(lst, anchor) == f"cal1960-01-{third}"


def test_by_rule_a_thirds_third(lst):
    monthly = {"cal1960-01-mid-1", "cal1960-01-mid-2"}, {}
    assert calsplit.by_rule(lst, "cal1960-01-mid-2.thread.cuba", monthly) == "cal1960-01-mid-2"


def test_old_links(lst, built):
    """The month's old page forwards: an anchor the form does not place, by the map; the page alone, to the first third."""
    for h, (page, html) in enumerate(built.items()):
        for a in order(html) + [f"{page}.thread.cuba", f"th-{page}"]:
            calsplit.REAL[a] = h
    fwd = calsplit.forward(lst)
    assert fwd["cal1960-01.thread.cuba"] == "cal1960-01-early#cal1960-01-early.thread.cuba"
    assert fwd["th-cal1960-01"] == "cal1960-01-early#th-cal1960-01-early"
    assert fwd["cal.1960-01.mid"] == "cal1960-01-mid"         # its id names the month alone
    assert "cal.1960-01-11.cuba" not in fwd and "d1960-01-21" not in fwd       # by the rule
    assert "cal1960-01" in calsplit.old_pages(lst)
    stub = calsplit.stub(lst, fwd, "cal1960-01")
    data = json.loads(re.search(r"var D=(\{.*?\});\n", stub).group(1))
    assert data["r"]["cal1960-01"] == "cal1960-01-early"
    assert data["y"] == {"1960-01": "cal1960-01-early", "1960-01-11": "cal1960-01-mid", "1960-01-21": "cal1960-01-late",
                         "1960-02": "cal1960-02"}
    page = '<a href="cal1960-01.html#d1960-01-15">x</a>'
    assert calsplit.route(page, lst, None) == '<a href="cal1960-01-mid.html#d1960-01-15">x</a>'


def test_permalinks(lst):
    m = permalink.emap(lst, permalink.homes(lst))
    assert permalink.resolve(m, "cal.1960-01-11.cuba") == ("cal1960-01-mid", "cal.1960-01-11.cuba")
    assert permalink.resolve(m, "cal.1960-01.late") == ("cal1960-01-late", "cal.1960-01.late")
    assert list(m["x"]) == ["cal.1960-01.late", "cal.1960-01.mid"]      # the rule places the rest


def test_the_contents(lst, monkeypatch):
    monkeypatch.setitem(calsplit.CUR, "half", 2)
    nav = contents.nav(lst, calsplit.sections(lst, 2), 2)
    assert '<a class="oth" href="cal1960-01-early.html#d1960-01-10" data-id="d1960-01-10">10</a>' in nav
    assert f"{contents.DAYS}1960-01-11{contents.DAYS}" in nav and f"{contents.DAYS}1960-01-21" not in nav
    assert 'title="January 11–20, 1960">Jan</a>' in nav
    monkeypatch.setitem(calsplit.CUR, "half", 0)
    grid = contents.nav(lst, [], 0)
    assert 'title="January 1960">Jan</a><span class="txn" lang="zh"><a href="cal1960-01-early.html#196001"' in grid
    assert [re.findall(r">([上中下])</a>", grid)] == [["上", "中", "下"]]


def test_a_thirds_thirds_bar_and_contents(monkeypatch):
    """Each unit of the bar goes to the first page of its own; the contents' 中 to the first of its three."""
    clear()
    units = [THIRDS[0]] + [("N", [f"1960-01-{x}", f"1960-01-{z}"]) for x, z in ((11, 13), (14, 16), (17, 20))] + [THIRDS[2]]
    lst = a_list(units)
    monkeypatch.setitem(calsplit.CUR, "mode", "list")
    monkeypatch.setitem(calsplit.CUR, "half", 3)
    sec = calsplit.pieces(lst)[2]
    head = build.headings(lst, sec, lambda s: s.id)
    assert sec.id == "196001-14" and 'data-crumb="1960 / Jan. / 中 / 中"' in head
    assert 'data-up="cal1960-01-early.html#196001 cal1960-01-mid-1.html#196001-11"' in head
    monkeypatch.setitem(calsplit.CUR, "half", 0)
    grid = contents.nav(lst, [], 0)
    assert re.findall(r'href="(cal1960-01[^"]*)"[^>]*>([上中下])</a>', grid) == [
        ("cal1960-01-early.html#196001", "上"), ("cal1960-01-mid-1.html#196001-11", "中"), ("cal1960-01-late.html#196001-21", "下")]
    clear()


# ---------------------------------------------------------------- the names

def test_names():
    n = loose.third_names(D(1961, 5, 21), D(1961, 5, 31))
    assert (n["h1"], n["bar"], n["words"]) == ("1961, Late May 五月下旬", "1961 / May / 下", "late May 1961")
    n = loose.third_names(D(1960, 11, 7), D(1960, 11, 10))
    assert (n["h1"], n["bar"], n["name"]) == ("1960 November 7–10", "1960 / Nov. / 上 / 下", "November 7–10, 1960")


def test_spans():
    assert [(a.day, b.day) for a, b in loose.third_spans(1961, 2)] == [(1, 9), (10, 18), (19, 28)]
    assert [(a.day, b.day) for a, b in loose.third_spans(1960, 2)] == [(1, 9), (10, 19), (20, 29)]
    nine = lambda y, m: [[(a.day, b.day) for a, b in loose.ninths(*t)] for t in loose.third_spans(y, m)]
    assert nine(1960, 11) == [[(1, 3), (4, 6), (7, 10)], [(11, 13), (14, 16), (17, 20)], [(21, 23), (24, 26), (27, 30)]]
    assert nine(1960, 1)[2] == [(21, 23), (24, 27), (28, 31)]
    assert nine(1961, 2)[:2] == [[(1, 3), (4, 6), (7, 9)], [(10, 12), (13, 15), (16, 18)]]
    assert loose.third_of(D(1969, 1, 1), D(1969, 1, 20)) is None


# ---------------------------------------------------------------- the plan

def test_within_month():
    never = lambda u: False
    assert pages.within_month(D(1960, 1, 1), D(1960, 1, 31), never) == THIRDS
    got = pages.within_month(D(1960, 1, 1), D(1960, 1, 31), lambda u: u[1][0] == "1960-01-11")
    assert got == [THIRDS[0], ("N", ["1960-01-11", "1960-01-13"]), ("N", ["1960-01-14", "1960-01-16"]),
                   ("N", ["1960-01-17", "1960-01-20"]), THIRDS[2]]
    assert pages.within_month(D(1960, 1, 1), D(1960, 1, 10), never) == [
        ("N", ["1960-01-01", "1960-01-03"]), ("N", ["1960-01-04", "1960-01-06"]), ("N", ["1960-01-07", "1960-01-10"])]
    assert pages.within_month(D(1960, 1, 1), D(1960, 1, 3), never) == []
    assert [u[1][0] for u in pages.within_month(D(1969, 1, 1), D(1969, 1, 20), never)] == ["1969-01-01", "1969-01-11"]


def test_ninth_fields():
    f, _ = pages._part_fields({}, "N", ["1960-01-17", "1960-01-20"])
    assert (f["page"], f["span"]) == ("cal1960-01-mid-3", "Jan. 17–20, 1960")
    assert pages.LEAST.match("cal1960-01-mid-3.html") and not pages.LEAST.match("cal1960-01-mid.html")


def page_of(days):
    blocks = "".join(f'<div class="day" id="d{d}">{"x" * n}</div>' for d, n in days)
    return ('<html><body><main id="doc"><h1>1960, January</h1><h2 id="196001">January 1960</h2>'
            f'<div class="day mo">y</div>{blocks}</main></body></html>')


def test_day_sizes():
    h = ('<h2 id="196001">J</h2>lead<div class="day ix" id="ix-1960-01-11-before" data-h="4">abc</div>'
         '<div class="day sun" id="d1960-01-11">de</div><div class="day" id="d1960-01-12">f</div>')
    got = pages.day_sizes(h)
    assert list(got) == ["1960-01-11", "1960-01-12"] and sum(got.values()) == len(h)


def test_the_planner_writes_the_plan(lst, monkeypatch, tmp_path):
    """A month over budget on the built page, planned by ./bib pages --plan's own functions into list.yaml: the thirds,
    in the form the calendar's file holds for January 1960, and the month's page retired."""
    lst.data["split"] = [dict(fields("M", ["1960-01"], True), span="Jan. 6–31, 1960"), fields("M", ["1960-02"])]
    lst.data["retired_parts"] = []
    monkeypatch.setattr(pages, "_calendar", lambda: lst)
    pages.reset()
    monkeypatch.setitem(pages._CONF, "c", {"budgets": {"cal": 9000}})
    out = tmp_path / "build"
    out.mkdir()
    (out / "cal1960-01.html").write_text(page_of([("1960-01-05", 3000), ("1960-01-15", 3000), ("1960-01-25", 4000)]))
    rows = pages.measure(str(out))
    assert rows[0]["over"] and not rows[0]["alone"]
    prop = pages.propose(str(out), rows)["cal"]
    assert prop[0]["page"] == "cal1960-01" and prop[0]["into"] == THIRDS and max(prop[0]["est"]) < 9000
    assert "cal1960-01-early" in pages.report(rows, {"cal": prop})
    y = tmp_path / "list.yaml"
    y.write_text("retired_parts:\n  - {page: cal1960, from: '1960-01-06', to: '1960-12-31'}\nsplit:\n"
                 "  - page: cal1960-01\n    h1: '1960, January'\n  - from: '1960-02-01'\n    page: cal1960-02\n",
                 encoding="utf-8")
    assert pages.apply_calendar(prop, str(y)) == ["cal1960-01"]
    got = store.load_yaml(str(y))
    assert [p["page"] for p in got["split"]] == ["cal1960-01-early", "cal1960-01-mid", "cal1960-01-late", "cal1960-02"]
    assert got["retired_parts"][-1] == {"page": "cal1960-01", "from": "1960-01-01", "to": "1960-01-31"}
    assert "from" not in got["split"][0] and got["split"][0]["span"] == "Jan. 6–10, 1960"
    assert got["split"][1] == {
        "from": "1960-01-11", "page": "cal1960-01-mid", "abbr": "Cal. Mid-Jan. 1960",
        "called": "the calendar of mid-January 1960", "title": "Calendar, Mid-January 1960: the session",
        "span": "Jan. 11–20, 1960", "page_title": "Calendar, Mid-January 1960", "h1": "1960, Mid-January 一月中旬",
        "bar": "1960 / Jan. / 中", "lede": "Executive, legislative, judicial, and state events of mid-January 1960."}
    pages.reset()


def test_a_third_over_is_cut_in_its_thirds_and_one_of_those_reported(lst, monkeypatch, tmp_path):
    monkeypatch.setattr(pages, "_calendar", lambda: lst)
    pages.reset()
    monkeypatch.setitem(pages._CONF, "c", {"budgets": {"cal": 3000}})
    p = page_of([("1960-01-12", 2000), ("1960-01-18", 2000)]).replace("196001", "196001-11")
    (tmp_path / "cal1960-01-mid.html").write_text(p)
    (tmp_path / "cal1960-01-late-1.html").write_text(page_of([("1960-01-22", 5000)]))
    rows = pages.measure(str(tmp_path))
    assert {r["page"]: r["alone"] for r in rows} == {"cal1960-01-mid.html": False, "cal1960-01-late-1.html": True}
    prop = pages.propose(str(tmp_path), rows)["cal"]
    assert [(x["page"], x["into"]) for x in prop] == [
        ("cal1960-01-mid", [("N", ["1960-01-11", "1960-01-13"]), ("N", ["1960-01-14", "1960-01-16"]),
                            ("N", ["1960-01-17", "1960-01-20"])])]
    pages.reset()


def test_the_data_holds_the_two_months_in_thirds():
    """The plan of Dec. 2026, in lists/cal/list.yaml, is the planner's own fields."""
    with open(os.path.join(os.path.dirname(__file__), "..", "..", "lists", "cal", "list.yaml"), encoding="utf-8") as f:
        import yaml
        got = yaml.safe_load(f)
    at = {p["page"]: p for p in got["split"]}
    for y in (1960, 1961):
        for k, (a, b) in enumerate(loose.third_spans(y, 1)):
            p = at[f"cal{y}-01-{loose.THIRDS[k]}"]
            f = pages._part_fields({"title": p["title"]}, "T", [a.isoformat(), b.isoformat()])[0]
            for x in ("h1", "bar", "page_title", "abbr", "lede"):
                assert p[x] == f[x]
        assert f"cal{y}-01" in {r["page"] for r in got["retired_parts"]}
