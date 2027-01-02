"""patchpages.py (patches.html): which marks an entry takes, the marks on the rendered words, and the fixture's entries
printed as the calendar prints them."""
import re

from bib import build, calsplit, daybook, patchpages as P, smart, vispage

OLD = {"id": "cal.1961-04-15.x", "date": "1961-04-15", "when": "Apr. 15", "thread": "cuba",
       "c": "Planes strike three fields.", "n": "FRUS, doc. 1. Names: Castro.", "place": ["cu"]}


def new(**k):
    return dict(OLD, **k)


def test_words_only_added_greys_the_old():
    m = P.modes(OLD, new(c="Planes strike three fields. Five are destroyed."))
    assert (m["grey"], m["underline"], m["strike"]) == (True, False, False)


def test_words_only_deleted_are_struck():
    m = P.modes(OLD, new(c="Planes strike fields."))
    assert (m["grey"], m["underline"], m["strike"]) == (False, False, True)


def test_added_and_deleted_underline_and_nothing_grey():
    m = P.modes(OLD, new(c="Planes strike four fields."))
    assert (m["grey"], m["underline"], m["strike"]) == (False, True, True)


def test_places_names_and_tags_alone_grey_the_rest():
    for change in (new(place=["us"]), new(n="FRUS, doc. 1. Names: Guevara."), new(thread="soviet"),
                   new(tags=["name:castro-fidel"])):
        assert P.modes(OLD, change)["grey"], change


def test_the_claim_map_and_other_data_show_nothing():
    assert P.modes(OLD, new(src={"rows": ["x"]}, tags=["topic:cuba"])) is None


def test_a_record_a_row_brings_is_shown(monkeypatch):
    brings = lambda s, e: ([("x.1", "Bundy to Johnson, Feb. 7, 1965")] if e.get("src") else [], [])  # noqa: E731
    monkeypatch.setattr(P.footnotes, "unread", brings)
    m = P.modes(OLD, new(src={"rows": ["via x.1: all"]}), object())
    assert (m["grey"], m["underline"], m["strike"]) == (True, False, False)
    assert P.modes(OLD, new(tags=["topic:cuba"]), object()) is None


def test_marks_on_rendered_words():
    before = '<li><span class="c">Planes strike three fields.</span></li>'
    after = '<li><span class="c">Planes strike <i>four</i> fields. Now.</span></li>'
    got = P.marked(before, after, {"grey": False, "underline": True, "strike": True})
    assert 'class="del">three<' in got and 'class="u">four<' in got and 'class="u">Now.<' in got
    got = P.marked(before, after, {"grey": True, "underline": False, "strike": False})
    assert 'class="old">Planes strike<' in got and "three" not in got and 'class="u"' not in got


def test_a_new_footnote_number_is_not_a_deletion():
    one = '<li><span class="c">A.<sup class="fm"><a href="#a">1</a></sup></span></li>'
    two = '<li><span class="c">B.<sup class="fm"><a href="#b">1</a></sup> A.<sup class="fm"><a href="#a">2</a></sup></span></li>'
    got = P.marked(one, two, {"grey": True, "underline": False, "strike": False})
    assert "del" not in got


def test_fixture_entries_print_as_the_calendar_prints_them():
    today = P.Today()
    s, lst = today.series, today.lst
    text_html = build.list_text_html(s, lst.key, build.Linker(s))
    entries = [(sec, e) for sec, e in lst.entries() if not e["id"].startswith("cal.thread.")][::37]
    assert entries
    saved = vispage.c_html, daybook.SERIES
    for sec, e in entries:
        mine = today.html(e)
        vispage.c_html, daybook.SERIES = (lambda *a, **k: None), s
        try:
            theirs = smart.smarten(build.entry_html(s, lst, sec, e, text_html, rubric=daybook.rubric(lst, e, build.thread_name)))
        finally:
            vispage.c_html, daybook.SERIES = saved
        strip = lambda h: re.sub(r' data-rv="\w+"| href="[^"]*"', "", h)
        assert strip(mine) == strip(theirs), e["id"]


def test_printing_an_entry_leaves_nothing_changed():
    today = P.Today()
    _, e = next(x for x in today.lst.entries() if not x[1]["id"].startswith("cal.thread."))
    before = vispage.c_html, daybook.SERIES, calsplit.CUR["half"], dict(P.placepages._C["each"])
    for v in (e, dict(e, place=["us"]), dict(e, id="cal.1961-04-15.gone", follows=[e["id"]])):
        today.html(v)
        assert (vispage.c_html, daybook.SERIES, calsplit.CUR["half"], dict(P.placepages._C["each"])) == before
        assert today.eid is None


def test_a_version_is_printed_once_and_as_it_is_alone(monkeypatch):
    import yaml
    today = P.Today()
    blocks = ["  " + yaml.safe_dump([e], allow_unicode=True, width=10_000).replace("\n", "\n  ").rstrip()
              for _, e in today.lst.entries() if not e["id"].startswith("cal.thread.")][:6]
    alone = [today.html(today.parse(b)) for b in blocks]
    calls, html = [], today.html
    monkeypatch.setattr(today, "html", lambda e: calls.append(e["id"]) or html(e))
    versions = P.Versions(today)
    for _ in range(2):
        assert [versions.printed(b) for b in blocks] == [(h, None) for h in alone]
    assert len(calls) == len(blocks)


def test_a_section_files_entries_are_read_by_id():
    text = "entries:\n  - id: cal.1961-04-15.x\n    c: One.\n  - id: 'cal.1961-04-16.y'\n    c: Two.\n"
    assert P.blocks(text) == {"cal.1961-04-15.x": "  - id: cal.1961-04-15.x\n    c: One.",
                              "cal.1961-04-16.y": "  - id: 'cal.1961-04-16.y'\n    c: Two."}


def test_the_parts_hold_every_patch_once_and_join(tmp_path):
    """Three machines share the patches (Jan. 2, 2027): none left out, none twice; the joined index as one run's."""
    import json
    import pytest
    from bib import patchpages as P
    names = [f"{i:04d}.yaml" for i in range(100)]
    parts = [P.part_of(names, f"{k}/3") for k in (1, 2, 3)]
    assert sorted(sum(parts, [])) == names and all(parts)
    with pytest.raises(ValueError):
        P.part_of(names, "4/3")
    d = tmp_path / "patches"
    d.mkdir()
    for k in (1, 2):
        (d / f"index-{k}.json").write_text(json.dumps([{"n": n, "shown": 1} for n in parts[k - 1]]))
    with pytest.raises(FileNotFoundError):                # a part that did not come: no index, not a short one
        P.join(str(tmp_path), 3)
    (d / "index-3.json").write_text(json.dumps([{"n": n, "shown": 1} for n in parts[2]]))
    assert P.join(str(tmp_path), 3) == 100
    assert [x["n"] for x in json.loads((d / "index.json").read_text())] == names
    assert sorted(p.name for p in d.iterdir()) == ["index.json"]
