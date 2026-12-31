"""merge._prefetch_bases keeps the entry an op will change, as it stood when the patch began."""
from types import SimpleNamespace as NS

from bib import basefind, merge, store


def test_the_base_an_op_changes_is_kept_as_it_stood():
    e = {"id": "cal.1964.zz-kept", "date": "1964", "c": "One."}
    rev = store.rev(e)
    merge._prefetch_bases(NS(get=lambda i: (None, None, e)), [{"edit": {"id": e["id"], "base": rev}}])
    e["c"] = "Two."
    assert basefind.history_base(e["id"], rev)["c"] == "One."
