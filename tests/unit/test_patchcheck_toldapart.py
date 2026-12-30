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


def test_a_plain_line_passes(tmp_path):
    assert run(tmp_path, "The Cabinet meets. The members are told of the risks.") == []
