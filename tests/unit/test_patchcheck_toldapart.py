"""patchcheck.py STYLE 22: a line that says other matters are "told apart" is refused. On the fixture."""
from bib import patchcheck, store


def run(tmp_path, line):
    series = store.Series()
    eid, e = next((x["id"], x) for _, x in series.lists["cal"].entries() if not x["id"].startswith("cal.thread."))
    p = tmp_path / "2026-12-30-fx.yaml"
    p.write_text(f"patch: fx-told\nby: tests\nops:\n  - edit: {{id: {eid}, base: '{store.rev(e)}', "
                 f"set: {{c: '{line}'}}}}\n", encoding="utf-8")
    errors, _ = patchcheck.check(series, str(p))
    return [x for x in errors if "[told-apart]" in x]


def test_refused(tmp_path):
    assert len(run(tmp_path, "The Cabinet meets. The risks are told apart.")) == 1


def test_the_other_ways_of_saying_it_are_refused(tmp_path):
    for tail in ("The letter apart.", "Parts, by hand", "Those present.", "With his answer, in a part.",
                 "His reply is in a part.", "Berlin and trade, set out in the parts."):
        want = 0 if tail == "Parts, by hand" else 1
        assert len(run(tmp_path, f"The Cabinet meets. {tail}")) == want, tail


def test_things_that_are_apart_pass(tmp_path):
    for tail in ("The two sides are far apart.", "Couve keeps the EEC and political union apart.",
                 "Treat regime and people apart."):
        assert run(tmp_path, f"The Cabinet meets. {tail}") == [], tail


def test_a_plain_line_passes(tmp_path):
    assert run(tmp_path, "The Cabinet meets. The members are told of the risks.") == []
