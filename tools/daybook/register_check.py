"""STYLE: the people register (sources/people.yaml) held to its own rule alone, in seconds, before a commit.

    python3 tools/daybook/register_check.py        prints each problem `./bib check` would, or "none"

The rule is tools/bib/lives.py, register_problems; `./bib check` runs it too, with everything else (about 8 minutes).
A key that FRUS or another source holds needs no row: delete it. Changes nothing.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import lives, store  # noqa: E402

if __name__ == "__main__":
    found = ["%s: %s" % p for p in lives.register_problems(store.Series())]
    print("\n".join(found) or "none")
    sys.exit(bool(found))
