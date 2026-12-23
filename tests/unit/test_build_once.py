"""An entry made once a build for all the pages that print it the same (build.entry_html, firsts.py), and the work shared
over the processors (par.py)."""
import pytest

from bib import build, cjk, daybook, firsts, par, store, vispage


@pytest.fixture(scope="module")
def cal():
    s = store.Series()
    lst = next(x for x in s.lists.values() if x.kind == "calendar")
    held, daybook.SERIES = daybook.SERIES, s         # as the build sets it: the "Places:" line reads it
    yield s, lst, [(sec, e) for sec, e in lst.entries() if "when" in e]
    daybook.SERIES = held


def printed(s, lst, rows, me=None):
    """The rows as the calendar prints them, or as a page of their own does (me), with the counts told."""
    th = build.list_text_html(s, lst.key, build.Linker(s))
    before = dict(vispage.STATS)

    def go():
        return [build.entry_html(s, lst, sec, e, th, ' data-x="1"', "<i>x</i>", rub, home, "")
                for sec, e in rows for rub, home in (("<b>In Laos</b>", None), ("", None), ("", "mao-zedong"))]
    if me:
        with cjk.as_page(s, lst, [e for _, e in rows], me):
            out = go()
    else:
        out = go()
    return out, {k: v - before[k] for k, v in vispage.STATS.items()}


def test_the_copy_is_what_the_page_would_make(cal, monkeypatch):
    s, lst, rows = cal
    rows = rows[::7]
    pages = [(rows, None), (rows, "threads-x"), (rows[len(rows) // 2:], "places-x"), (rows, None)]
    monkeypatch.setattr(build, "ONCE", None)
    plain = [printed(s, lst, r, me) for r, me in pages]
    monkeypatch.setattr(build, "ONCE", {})
    assert [printed(s, lst, r, me) for r, me in pages] == plain
    assert build.ONCE


def test_made_ahead_the_same_and_not_counted(cal, monkeypatch):
    s, lst, rows = cal
    monkeypatch.setattr(build, "ONCE", None)
    plain = printed(s, lst, rows[::5])
    monkeypatch.setattr(build, "ONCE", {})
    monkeypatch.setenv("BIB_JOBS", "2")
    before = dict(vispage.STATS)
    build.warm(s, build.Linker(s))
    assert vispage.STATS == before
    assert len(build.ONCE) == len({e["id"] for _, e in rows})
    assert printed(s, lst, rows[::5]) == plain


def test_a_page_s_firsts_are_its_own(cal):
    s, lst, rows = cal
    ents = [e for _, e in rows]
    for kind in firsts.KINDS:
        i = firsts.KINDS.index(kind)
        with cjk.as_page(s, lst, ents, "threads-x"):
            table = firsts.table(s, kind)
            seen = set()
            for e in ents:
                for x in firsts.keys(s, e)[i]:
                    assert ((e["id"], x) in table) == (x not in seen)
                    seen.add(x)


@pytest.mark.parametrize("jobs", ["1", "3"])
def test_shared_work_in_order_and_errors_raised(jobs, monkeypatch):
    monkeypatch.setenv("BIB_JOBS", jobs)
    assert par.spread(lambda x: x * x, range(23), 4) == [x * x for x in range(23)]
    with pytest.raises(ZeroDivisionError):
        par.spread(lambda x: 1 // x, [2, 1, 0])


@pytest.mark.parametrize("jobs", ["1", "3"])
def test_what_the_workers_tell_is_added_once(jobs, monkeypatch):
    from bib import readmarks
    monkeypatch.setenv("BIB_JOBS", jobs)
    monkeypatch.setattr(readmarks, "GROUPS", {"nm": {"a": ["1"]}})
    before = vispage.STATS["entries"]

    def work(x):
        vispage.STATS["entries"] += 1
        readmarks.member("nm", "a", str(x))
        return x
    assert list(build.joined(par.each(build.apart(work), [1, 2, 3]))) == [1, 2, 3]
    assert vispage.STATS["entries"] == before + 3
    assert readmarks.GROUPS == {"nm": {"a": ["1", "2", "3"]}}
    vispage.STATS["entries"] = before
