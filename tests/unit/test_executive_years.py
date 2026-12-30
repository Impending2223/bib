"""An officer's calendar entries on the Executive pages: more than YEARS_OVER of them, the years with their counts, each
linked to its place on his Names page; as many or fewer, and on the other rosters, the dates (executive.py, STYLE 4).
On the fixture, whose calendar is 1961's: Dean Rusk, two of his entries made 1962's."""
import re

import pytest

from bib import build, executive, lives, pages, store
from bib.congress import Pointers

NAME, KEY = "Rusk, Dean", "rusk-dean"
YEARS = [{"page": "names-ruskdean-1909-61", "from": 1909, "to": 1961, "label": "Rusk, Dean, 1909–61"},
         {"page": "names-ruskdean-1962", "from": 1962, "to": 1962, "label": "Rusk, Dean, 1962"}]
PLAN = {"names": {"r": [{"page": "names-ra-rus", "from": "r", "label": "Ra–Rus"},
                        {"page": "names-ruskdean", "from": KEY, "only": KEY, "label": "Rusk, Dean", "years": YEARS}]}}


def href(key, eid):
    return f"{key}.html#{eid}"


@pytest.fixture(params=[{}, PLAN], ids=["one page", "in years"])
def rusk(request, monkeypatch):
    """(the pointers, his calendar entries, the plan), the plan in force as a build has it (pages.prepare)."""
    pages.reset()
    monkeypatch.setitem(pages._CONF, "c", request.param)
    lives._CACHE.clear()
    series = store.Series()
    his = [e for _, e in series.lists["cal"].entries() if f"name:{KEY}" in (e.get("tags") or [])]
    for n, e in enumerate(his[-2:], 1):
        e.update(id=f"cal.1962-04-0{n}.test-rusk", date=f"1962-04-0{n}", when=f"Apr. {n}")
    pages.prepare(series)
    ptr = Pointers(series, build.Linker(series))
    got = []
    ptr.lines(NAME, href, got.extend)
    yield ptr, got, request.param
    pages.reset()
    lives._CACHE.clear()


def test_the_years_with_their_counts(rusk, monkeypatch):
    ptr, cal, plan = rusk
    n62 = sum(e["date"].startswith("1962") for e in cal)
    assert n62 == 2 and len(cal) > 3
    monkeypatch.setattr(executive, "YEARS_OVER", len(cal) - 1)
    line = executive.calendar_years(ptr, NAME, cal)
    assert re.sub(r"<[^>]+>", "", line) == f"Calendar: 1961 ({len(cal) - n62:,}), 1962 (2)"
    to = re.findall(r'href="([^"]+)"', line)
    assert [h.split("#")[0] for h in to] == ([f"{y['page']}.html" for y in YEARS] if plan else ["names-r.html"] * 2)
    assert to[1].endswith(f"#{KEY}~cal.1962-04-01.test-rusk")
    life = lives.entry(ptr.series, ptr.linker, ptr, lives.person_for(ptr.series, NAME))
    assert {h.split("#")[1] for h in to} <= set(pages.IDS.findall(life))          # each place is there
    assert pages.route(line) == line                                              # and the router leaves it


def test_as_many_or_fewer_the_dates(rusk, monkeypatch):
    ptr, cal, _ = rusk
    monkeypatch.setattr(executive, "YEARS_OVER", len(cal))
    assert executive.calendar_years(ptr, NAME, cal) is None
    assert ptr.lines(NAME, href, lambda c: executive.calendar_years(ptr, NAME, c)) == ptr.lines(NAME, href)


def test_the_executive_page_alone(rusk, monkeypatch):
    """The roster on the Executive page has the years; the calendar's copy and the Congress rosters' lines, the dates."""
    ptr, cal, _ = rusk
    monkeypatch.setattr(executive, "YEARS_OVER", len(cal) - 1)
    units, i = executive.load(), executive.term_index("1961-01-20")
    state = {k: units[k] for k in ("president", "state")}
    here = executive.block(i, state, ptr, href, executive.rid_for(), here=True)
    row = next(r for r in re.findall(r"<tr class=\"exo.*?</tr>", here) if "<b><a" in r and ">Rusk, Dean<" in r)
    assert '<span class="exp">Calendar: <span class="exnw"><a href="names-r' in row and 'href="cal.html#' not in row
    there = executive.cal_block(i, units, ptr, href, executive.rid_for())
    assert "Calendar: " not in there and f'href="cal.html#{cal[0]["id"]}"' in there
    assert "Cal. " in ptr.lines(NAME, href)[-1]
