import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from tools.witnesses import fold  # noqa: E402


def test_help_and_unknown_flags_fold_nothing():
    for argv in (["--help"], ["-h"], ["--dryrun"], ["--dry-run", "--force"], ["inbox/witnesses/x.yaml", "-n"]):
        with pytest.raises(SystemExit) as e:
            fold.parse(argv)
        assert e.value.code and "Fold the readers" in str(e.value.code)


def test_dry_run_and_files():
    assert fold.parse([]) == (False, [])
    assert fold.parse(["--dry-run"]) == (True, [])
    assert fold.parse(["--dry-run", "inbox/witnesses/a.yaml"]) == (True, ["inbox/witnesses/a.yaml"])


def test_rows_with_words_the_registry_has_not_are_named():
    rows = [{"id": "x.1960.a", "kind": "conversation"}, {"id": "x.1960.b", "kind": "letter", "form": "summary"},
            {"id": "x.1960.c", "kind": "letter", "form": "copy"}, {"amend": "x.1960.d", "kind": "whatever"}]
    assert fold.wrong_words(rows) == ["x.1960.a (kind: conversation)", "x.1960.b (form: summary)"]
