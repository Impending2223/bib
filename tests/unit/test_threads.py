"""threads.py: a thread's page (its entries, the thread's own and its `also:` ones, in the chronological sort; a
subentry after its parent; each as the calendar renders it, footnotes and marks; anchors never the calendar's), the
parts the budget plans (by year, quarter, month), and the footnotes on a Names entry (lives.calendar_sentences). On the
fixture: the calendar's April and August 1961."""
import datetime
import os
import re

import pytest

from bib import build, chron, footnotes, lives, pages, permalink, store, threads

LI = re.compile(r'<li (?:class="[^"]*" )?id="t-([^"]+)"')


@pytest.fixture(scope="module")
def series():
    return store.Series()


@pytest.fixture(scope="module")
def cal(series):
    return series.lists["cal"]


@pytest.fixture(scope="module")
def built(series):
    pages.reset()
    linker = build.Linker(series)
    tpl = os.path.join(build.TEMPLATES, "list.html")
    return dict(threads.pages_(series, linker, tpl, only={"republican-party", "soviet-union-leadership",
                                                          "cuba-bay-of-pigs"}))


def ids(page):
    return LI.findall(page)


def test_members_own_and_also_in_order(series, cal, built):
    """Every entry whose thread is the thread or whose also: names it, in chron.sort's order."""
    page = built["threads-republican-party.html"]
    want = [e["id"] for e in chron.sort(cal, [e for _, e in cal.entries() if "when" in e and (
        e.get("thread") == "republican-party" or "republican-party" in (e.get("also") or []))])]
    assert ids(page) == want
    also = series.get("cal.1961-04.cuba")[2]
    assert also["thread"] == "cuba" and "republican-party" in also["also"]
    assert "cal.1961-04.cuba" in ids(page)
    assert f"{len(want)} entries, in the calendar" in page


def test_subentry_after_parent(cal, built):
    page = built["threads-soviet-union-leadership.html"]
    got = ids(page)
    kids = ["cal.1961-04-06.soviet-union", "cal.1961-04-06.soviet-union-2"]
    for k in kids:
        e = next(x for _, x in cal.entries() if x["id"] == k)
        assert e.get("part_of") in got and got.index(e["part_of"]) < got.index(k)
        assert f'<li class="sub" id="t-{k}"' in page
    assert got.index(kids[1]) == got.index(kids[0]) + 1


def test_rendered_as_calendar(series, cal, built):
    """The calendar's renderer: the footnotes and their marks as the calendar's, the □ to e.html#ID, the rubric; no
    calendar id repeated; a bare link the page does not hold goes to the calendar."""
    page = built["threads-cuba-bay-of-pigs.html"]
    eid = "cal.1961-04.cuba-bay-of-pigs-4"
    e = series.get(eid)[2]
    fns = footnotes.build(series, e)
    assert fns and len(fns[1]) > 1
    li = page[page.index(f'<li id="t-{eid}"'):]
    li = li[:li.index('id="t-', 10)]
    assert li.count('<sup class="fm">') == len(fns[1]) and li.count(f'<li id="fn-{eid}-') == len(fns[1])
    assert f'<a href="{permalink.href(eid)}" class="pl" title="Permalink">' in li
    assert 'class="s rub"' in li
    own = set(re.findall(r'\sid="([^"]+)"', page))
    cal_ids = {x["id"] for _, x in cal.entries()}
    assert not own & cal_ids
    for a in re.findall(r'href="#([^"]+)"', page):
        assert a in own, a
    assert 'href="cal.html#' in page or 'href="cal1961' in page
    # the day headings as the calendar's, under the year's and the month's
    assert '<h2 id="t-y1961"' in page and '<h3 id="t-m1961-04"' in page
    assert re.search(r'<div class="day[^"]*" id="t-d1961-04-\d\d"', page)


def test_index_and_links(cal, built):
    ix = built["threads.html"]
    assert '<a href="threads-cuba.html" data-rg="th:cuba">Cuba</a>' in ix          # its count (readmarks.py, STYLE 3)
    assert threads.index_link(cal, "cuba") == ('<span class="n tha"><a href="threads-cuba.html" data-rg="th:cuba">'
                                               'All entries</a>.</span>')
    assert threads.index_link(cal, "desegregation-schools-old-name") == ""


def test_emap_calendar_only(cal):
    """e.json maps ids to the calendar's pages alone (permalink.py, STYLE 4)."""
    D = permalink.emap(cal, permalink.homes(cal))
    assert not any(str(p).startswith("threads") for p in list(D["m"].values()) + list(D["x"].values()))


def test_plan_parts():
    d = datetime.date
    sizes = [(d(1960, 1, 5), 100), (d(1961, 2, 1), 50), (d(1962, 3, 1), 30),
             (d(1963, 1, 2), 90), (d(1963, 5, 2), 90), (d(1963, 11, 2), 90)]
    ps = threads.plan_parts("x", sizes, 140)        # a year a part, small ones packed; 1963 over, in quarters
    assert [(p["page"], p["from"], p["label"]) for p in ps] == [
        ("threads-x-1960", "1960-01-01", "1960"),
        ("threads-x-1961", "1961-01-01", "1961–1962"),
        ("threads-x-1963Q1", "1963-01-01", "Jan.–Mar. 1963"),
        ("threads-x-1963Q2", "1963-04-01", "Apr.–June 1963"),
        ("threads-x-1963Q4", "1963-10-01", "Oct.–Dec. 1963")]
    assert threads.part_index(ps, "1959-12") == 0 and threads.part_index(ps, "1962-12-31") == 1
    assert threads.part_index(ps, "1963-07-01") == 3 and threads.part_index(ps, "1964") == 4
    assert [p["label"] for p in threads.plan_parts("x", sizes, 150)][:2] == ["1960–1961", "Jan. 1962–Mar. 1963"]
    # a quarter over in months
    sizes = [(d(1966, 1, 1), 100), (d(1966, 2, 1), 100), (d(1966, 3, 1), 100)]
    assert [p["label"] for p in threads.plan_parts("x", sizes, 150)] == ["Jan. 1966", "Feb. 1966", "Mar. 1966"]
    # a part planned again keeps its own first day
    assert threads.plan_parts("x", sizes, 150, start="1965-12-15")[0]["from"] == "1965-12-15"


def test_names_entry_footnotes(series):
    """A Names entry's calendar paragraph has the calendar's footnotes, its anchors the person's own."""
    from bib.congress import Pointers
    eid = "cal.1961-04.cuba-bay-of-pigs-4"
    e = series.get(eid)[2]
    ptrs = Pointers(series, build.Linker(series))
    got = lives.calendar_sentences(ptrs, [e], "kennedy-john-f")
    text = got[0]["text"]
    n = len(footnotes.build(series, e)[1])
    assert text.count('<sup class="fm">') == n and text.count('<li id="fn-kennedy-john-f~') == n
    assert '<ol class="fn">' in text and permalink.mark(eid) in text
    assert '</ol><span class="n">To check: ' in text       # its cites in the footnotes, the rest after them
    para = lives.life_html(got)
    assert para.startswith('<div class="day mo">') and para.endswith("</ol></div>")


def test_names_entry_as_calendar(series):
    """A Names entry's calendar entries as the calendar renders them (lives.py, STYLE 9): in the calendar's day block,
    the day's heading once; the place and time at the right; the note's Names: line, its persons linked; the □ mark;
    the thread rubric as on the calendar (the owner, Nov. 22, 2026), and no thread line, as on the calendar since Nov.
    27, 2026 (calsplit.py, STYLE 7); no "Cal." pointer, no inline date; his own name not linked in his own entry."""
    from bib.congress import Pointers
    es = [series.get(i)[2] for i in ("cal.1961-04-01.cuba", "cal.1961-04-01.soviet-union")]
    ptrs = Pointers(series, build.Linker(series))
    got = lives.calendar_sentences(ptrs, es, "schlesinger-arthur-m-jr")
    html = lives.life_html(got)
    assert html.count('<div class="day') == 1 and html.count('<span class="dn">Saturday, Apr. 1, 1961</span>') == 1
    assert re.search(r'<span class="rubrow"><span class="s rub"><a class="rt" href="[^"]+">', got[0]["text"])
    assert re.search(r'Names: (?:Arthur M. )?Schlesinger(?:, Jr\.)?, <a class="nm" href="[^"]+#kennedy-john-f">John F. Kennedy</a>', got[0]["text"])
    assert permalink.mark("cal.1961-04-01.cuba") in got[0]["text"] and '<li id="schlesinger-arthur-m-jr~cal.1961-04-01.cuba"' in html
    assert "Cal. " not in html and "Apr. 1, 1961:" not in html and 'class="rt"' in html
    assert 'class="tn"' not in html and 'class="tnl"' not in html and "data-threads" not in html
    assert 'class="lvp"' not in html                       # no pointer's sans in the text ("106 Cong. Rec.")


def test_a_part_planned_again_within_its_year():
    """A part from October 1960 planned again is named and labelled from October, not from January (STYLE 6); an entry
    of a loose date set within it is counted within it; the last part stops where the next begins."""
    D = datetime.date
    sizes = [(D(1960, 1, 1), 10), (D(1960, 10, 3), 60), (D(1961, 2, 1), 100), (D(1962, 5, 1), 90)]
    ps = threads.plan_parts("un", sizes, 120, start="1960-10-01", stop="1962-07-01")
    assert [(p["page"][-6:], p["from"], p["label"]) for p in ps] == [
        ("1960Q4", "1960-10-01", "Oct.–Dec. 1960"), ("n-1961", "1961-01-01", "1961"),
        ("n-1962", "1962-01-01", "Jan.–June 1962")]


def test_labels_made_true_to_their_parts():
    ps = [{"page": "p-1961Q1", "from": "1961-01-01", "label": "Jan.–June 1961"},
          {"page": "p-1961Q1x", "from": "1961-04-01", "label": "Jan.–Sept. 1961"},
          {"page": "p-1961Q4", "from": "1961-10-01", "label": "Oct. 1961–Dec. 1962"},
          {"page": "p-1962", "from": "1962-01-01", "label": "1962"},
          {"page": "p-1962x", "from": "1962-01-01", "label": "1962"},
          {"page": "p-1963", "from": "1963-01-01", "label": "1963–1969"}]
    got = threads.tidy(ps)
    assert [(p["page"], p["label"]) for p in got] == [
        ("p-1961Q1", "Jan.–Mar. 1961"), ("p-1961Q1x", "Apr.–Sept. 1961"), ("p-1961Q4", "Oct.–Dec. 1961"),
        ("p-1962", "1962"), ("p-1963", "1963–1969")]
    assert threads.tidy(got) == got


def test_a_month_over_budget_in_thirds():
    """A month over the budget is in thirds, as the calendar's (STYLE 6), none packed with its neighbours; their labels
    read back, and a later plan leaves them alone."""
    D = datetime.date
    sizes = [(D(1960, 7, 1), 50), (D(1960, 7, 10), 50), (D(1960, 7, 11), 60), (D(1960, 7, 31), 5)]
    ps = threads.plan_parts("us", sizes, 120, start="1960-07-01", stop="1960-08-01", page="places-us")
    assert [(p["page"], p["from"], p["label"]) for p in ps] == [
        ("places-us-1960-07-early", "1960-07-01", "Early July 1960"),
        ("places-us-1960-07-mid", "1960-07-11", "Mid-July 1960"),
        ("places-us-1960-07-late", "1960-07-21", "Late July 1960")]
    ps += [{"page": "places-us-1960-08", "from": "1960-08-01", "label": "Aug. 1960"}]
    assert threads.tidy(ps) == ps
    assert threads.label_span("Late Feb. 1960") == (D(1960, 2, 20), D(1960, 2, 29))
    assert [threads.part_index(ps, x) for x in ("1960-07", "1960-07-11", "1960-07-20", "1960-07-21", "1960-08")] == \
        [0, 1, 1, 2, 3]
    assert threads.UNIT.sub("", "places-us-1960-07-mid") == "places-us"
