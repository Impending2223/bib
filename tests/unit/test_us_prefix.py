"""tools/threads/us_prefix.py (which threads take 'U.S.: ') and build.thread_label (the site hides it)."""
import importlib.util
import os

from bib import build

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("us_prefix", os.path.join(HERE, "..", "..", "tools", "threads", "us_prefix.py"))
us_prefix = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(us_prefix)

THREADS = {
    "defense": {"s": "Defense"},
    "china": {"s": "China"},
    "china-army": {"s": "Army", "parent": "china"},
    "defense-mcnamara": {"s": "McNamara", "parent": "defense"},
    "old": {"s": "Legislatures", "see": "legislatures"},
    "economy": {"s": "U.S.: Economy"},
}


def test_targets():
    assert us_prefix.targets(THREADS, {"china"}) == {"defense": "U.S.: Defense"}


def test_label():
    assert build.thread_label("U.S.: Defense") == "Defense"
    assert build.thread_label("Defense") == "Defense"
    assert build.thread_label("U.S.: *Burton*") == "Burton"


def test_thread_entry_subject():
    """A top-level thread's entry on a calendar page (its row in the page's list of threads) shows no 'U.S.: '."""
    class L:
        kind, key = "calendar", "cal"
    assert build.entry_subject(L(), {"id": "cal.thread.labor", "s": "U.S.: Labor"}) == "Labor"
    assert build.entry_subject(L(), {"id": "cal.thread.laos", "s": "Laos"}) == "Laos"
