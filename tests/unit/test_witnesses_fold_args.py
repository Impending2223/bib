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
