"""A patch whose changes stand under another key than ops: is refused (Jan. 1, 2027: one was merged, and did nothing)."""
from tools.bib import patchcheck


def test_no_ops(tmp_path):
    p = tmp_path / "x.yaml"
    p.write_text("patch: x\nchanges:\n  - edit: {id: cal.1960.a}\n")
    errors, warnings = patchcheck.check(None, str(p))
    assert len(errors) == 1 and "ops:" in errors[0]
