"""A calendar entry's 'Names:' link to a person whose name entry is split by years opens the entry's own place in his
Life (namelinks.at_entry). On the fixture, whose calendar is 1961's: Zhou Enlai split by a
plan, one of his entries made 1962's, one left with its 1961 id but dated 1962."""
import re

import pytest

from bib import build, lives, namelinks, pages, store

YEARS = [{"page": "names-zhouenlai-1960-61", "from": 1960, "to": 1961, "label": "Zhou Enlai, 1960–61"},
         {"page": "names-zhouenlai-1962", "from": 1962, "to": 1962, "label": "Zhou Enlai, 1962"}]
PLAN = {"names": {"z": [{"page": "names-za-zhoue", "from": "z", "label": "Za–Zhou, E"},
                        {"page": "names-zhouenlai", "from": "zhou-enlai", "only": "zhou-enlai", "label": "Zhou Enlai",
                         "years": YEARS}]}}
FIRST = "names-zhouenlai-1960-61.html#zhou-enlai"


@pytest.fixture
def cal(monkeypatch):
    """(the series, its linker, {what: entry}), the plan in force as a build has it (pages.prepare)."""
    pages.reset()
    monkeypatch.setitem(pages._CONF, "c", PLAN)
    lives._CACHE.clear()
    series = store.Series()
    es = [e for _, e in series.lists["cal"].entries() if e.get("date")]
    his = [e for e in es if "name:zhou-enlai" in (e.get("tags") or []) and "Zhou Enlai" in (e.get("n") or "")]
    got = {"1961": his[0], "1962": his[1], "moved": his[2],
           "not his": next(e for e in es if "zhou-enlai" not in str(e.get("tags")) and "Zhou" not in str(e))}
    got["1962"].update(id="cal.1962-04-02.test-zhou", date="1962-04-02")
    got["moved"].update(date="1962-01-01")
    pages.prepare(series)
    yield series, build.Linker(series), got
    pages.reset()
    lives._CACHE.clear()


def links(cal, e, n):
    """{key: address} of the links a calendar page's renderer gives the note n of the entry e, routed as a page is."""
    series, linker, _ = cal
    text_html = build.list_text_html(series, "cal", linker)
    text_html.entry = e
    hrefs = re.findall(r'<a class="nm" href="([^"]+)"', pages.route(text_html(n, "n")))
    return {re.split(r"~|-y\d{4}$", h.split("#")[1])[0]: h for h in hrefs}


@pytest.mark.parametrize("what,page", [
    ("1961", "names-zhouenlai-1960-61"),
    ("1962", "names-zhouenlai-1962"),
    ("moved", "names-zhouenlai-1962"),                  # its id's year 1961, shown in 1962: where it is shown
])
def test_the_entrys_own_place(cal, what, page):
    e = cal[2][what]
    assert links(cal, e, e["n"])["zhou-enlai"] == f"{page}.html#zhou-enlai~{e['id']}"


def test_the_exception_is_the_routers_too(cal):
    e = cal[2]["moved"]
    a = f"zhou-enlai~{e['id']}"
    assert pages.names_page("z", a) == "names-zhouenlai-1962" and pages.NAMES["x"] == {a: "names-zhouenlai-1962"}


def test_an_entry_his_life_does_not_show(cal):
    """The page of the entry's year: its top, or his key on the first."""
    series, linker, got = cal
    e = got["not his"]
    assert namelinks.at_entry(series, FIRST, e, linker) == FIRST
    late = dict(e, id="cal.1962-05-05.test-late", date="1962-05-05")
    want = "names-zhouenlai-1962.html#zhou-enlai-y1962"
    assert namelinks.at_entry(series, FIRST, late, linker) == want
    assert pages.route(f'<a href="{want}">') == f'<a href="{want}">'           # the router leaves it
    assert namelinks.at_entry(series, "https://x.org/b/" + FIRST, late, linker) == "https://x.org/b/" + want


def test_a_person_not_split(cal):
    series, linker, got = cal
    e = next(e for _, e in series.lists["cal"].entries() if "name:liu-shaoqi" in (e.get("tags") or [])
             and "Liu Shaoqi" in (e.get("n") or ""))
    assert links(cal, e, e["n"])["liu-shaoqi"] == "names-l.html#liu-shaoqi"
    assert namelinks.at_entry(series, None, e, linker) is None


def test_no_entry_keeps_the_first_page(cal):
    """A name linked outside a calendar entry (Part III, a roster) goes to his key, as before."""
    assert namelinks.at_entry(cal[0], FIRST, None, cal[1]) == FIRST
    assert namelinks.url(cal[0], "Zhou Enlai") == FIRST


def test_his_own_name_plain_in_his_life(cal):
    """In his own Life his name in the 'Names:' line is not linked, though its address is now the entry's."""
    from bib.congress import Pointers
    series, linker, got = cal
    sents = lives.calendar_sentences(Pointers(series, linker), [got["1961"], got["1962"]], "zhou-enlai")
    assert len(sents) == 2 and all("Zhou Enlai" in s["text"] for s in sents)
    assert not any(re.search(r'class="nm" href="[^"]*#zhou-enlai', s["text"]) for s in sents)
