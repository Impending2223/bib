"""patchcheck.py STYLE 18 (Dec. 18, 2026): an `edit` with a key the merge does not read (`replace:`) is an error, not a
silent no-op. On the fixture."""
from bib import patchcheck, store


def run(tmp_path, extra):
    series = store.Series()
    base = store.rev(series.get("kja.who.nkrumah-kwame")[2])
    p = tmp_path / "2026-12-18-fx.yaml"
    p.write_text(f"patch: fx-edit-keys\nby: tests\nops:\n  - edit: {{id: kja.who.nkrumah-kwame, base: '{base}', "
                 f"set: {{r: 'A role.'}}{extra}}}\n", encoding="utf-8")
    errors, _ = patchcheck.check(series, str(p))
    return [x for x in errors if "not read by the merge" in x]


def test_replace_is_an_error(tmp_path):
    hit = run(tmp_path, ", replace: [{old: a, new: b}]")
    assert len(hit) == 1 and "replace" in hit[0]


def test_known_keys_pass(tmp_path):
    assert run(tmp_path, ", kind: reword, settles: ['Check: x.'], note: a comment") == []
