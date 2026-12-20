"""The most-cited works not yet procured (tools/bib/unprocured.py): the cites counted on the fixture's calendar, the
records read for what is on hand, and the CSV the build writes (the owner, Dec. 5, 2026)."""
import csv
import os

import pytest

from bib import store, unprocured


@pytest.fixture(scope="module")
def series():
    return store.Series()


def records(root, files):
    for rel, text in files.items():
        path = os.path.join(root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)


DRIVE_ID = "1eo_ZqbCFBEtv-Y9p94cPhkJJTitEa1s7"


def test_records_name_what_is_held(tmp_path):
    records(tmp_path, {
        "notes/drive-cards.tsv": "card\tdrive_id\nw.a-held\t1abc\n",
        "notes/drive-inventory.tsv": "drive_id\tname\twork_or_card\n1x\tA.pdf\tw.b-held (periodical, issues)\n1y\tB.pdf\t\n",
        "notes/proposals/drive-reading-plan.tsv": "card\ttitle\nw.c-held\tC\n\tno card\n",
        "notes/book-checks/d-book.md": "# Book-check: *D* (card w.d-held)\n\nRead from the Drive. Compare w.d-other.\n\n"
                                       "## Run 1\n\nAlso w.not-the-book.\n",
        "notes/book-checks/w.e-held.md": "# A book check\n\nNo card named here.\n",
        "notes/drive-additions-2026-11.md": f"- `w.f-held`, Drive `{DRIVE_ID}`\n- wanted, not held: `w.g-wanted`\n"
                                            "- w.h-wanted-1961-1975-and-more-words-than-that\n",
        "notes/proposals/document-collections-inventory.tsv":
            "state\ttitle\theld\tcard\nPRC\tX\tyes (Drive)\tw.i-held; w.j-held\nPRC\tY\tvols 5, 6 yes\tw.k-part\n"
            "PRC\tZ\tno\tw.l-not\n",
        "sources/on-hand.yaml": "w.m-open: an open copy online\n",
    })
    have, files = unprocured.held(str(tmp_path))
    assert {"w.a-held", "w.b-held", "w.c-held", "w.d-held", "w.d-other", "w.e-held", "w.f-held", "w.i-held",
            "w.j-held", "w.m-open"} <= have
    assert not have & {"w.not-the-book", "w.g-wanted", "w.h-wanted-1961-1975-and-more-words-than-that", "w.k-part",
                       "w.l-not", "w.d-book"}
    assert "sources/on-hand.yaml" in files and "notes/book-checks/d-book.md" in files


def test_an_id_is_matched_whole():
    assert unprocured._cards_in("card w.zhu-de-nianpu-xinbian.") == ["w.zhu-de-nianpu-xinbian"]
    assert unprocured._cards_in("`w.a-b`; (w.c-1965)") == ["w.a-b", "w.c-1965"]
    assert not unprocured.DRIVE_ID.search("w.h-wanted-1961-1975-and-more-words-than-that")
    assert not unprocured.DRIVE_ID.search("ISSN 1521-5997, Volume 20, Issue SUPPLEMENT")
    assert unprocured.DRIVE_ID.search(f"Drive `{DRIVE_ID}`")


def test_to_check_spans():
    n = "[[w.a]], 12. To check: [[w.b]], 3 (cited by [[w.a]], 12 n.4). See [[cal.1961-04-01.cuba]]."
    (a, b), = unprocured._to_check_spans(n)
    assert n[a:b].startswith("To check: [[w.b]]") and "See" not in n[a:b]
    assert n.index("[[w.b]]") in range(a, b) and n.index("[[w.a]]") not in range(a, b)


def test_cites_on_the_fixture(series):
    c = unprocured.cites(series)
    assert len(c) == 234
    assert c["w.macfarquhar-origins-of-the-cultural"] == [126, 164, "1961-04", "1961-08-30"]
    assert c["w.reeves-president-kennedy"] == [33, 76, "1961-04", "1961-08-31"]
    assert not set(c) & set(series.works.alias)           # an alias counts for its card
    assert all(v[0] <= v[1] for v in c.values())


def test_the_list_and_its_csv(series, tmp_path):
    root = str(tmp_path)
    assert unprocured.write(series, root) == (None, None)  # no notes/proposals/: nothing written (the fixture)
    assert unprocured.after_build(series, "kja") is None and unprocured.after_build(series, None) is None
    records(tmp_path, {
        "notes/proposals/README": "",
        "notes/drive-cards.tsv": "card\tdrive_id\nw.reeves-president-kennedy\t1a\n"
                                 "w.ball-past-has-another-pattern-1982\t1b\nw.spaceflight-and-the-myth\t1c\n",
    })
    assert {"w.ball-past-has-another-pattern", "w.dallek-johnson-project-apollo-and"} <= set(unprocured.cites(series))
    rows, cited, have, _ = unprocured.unprocured(series, root)
    left = [r[5] for r in rows]
    assert "w.reeves-president-kennedy" not in left
    assert "w.ball-past-has-another-pattern" not in left             # held under its alias
    assert "w.dallek-johnson-project-apollo-and" not in left         # part of a held volume (in:)
    assert left[0] == "w.macfarquhar-origins-of-the-cultural"
    assert cited == 234 and have == cited - len(rows)
    keys = [(-r[1], -r[2], r[3] or "9999", r[5]) for r in rows]
    assert keys == sorted(keys) and [r[0] for r in rows] == list(range(1, len(rows) + 1))
    path, said = unprocured.write(series, root)
    assert path == os.path.join(root, unprocured.OUT) and said.startswith(unprocured.OUT)
    got = list(csv.reader(open(path, encoding="utf-8")))
    assert got[0] == unprocured.COLUMNS and len(got) == len(rows) + 1
    assert got[1][5] == "w.macfarquhar-origins-of-the-cultural" and got[1][6].startswith("Roderick MacFarquhar")
