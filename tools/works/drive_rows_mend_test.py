"""Test of drive_rows_mend.py: a card change reaches both files, note+ keeps the note, other stamps are untouched,
an unknown drive id writes nothing. Run: python3 -I tools/works/drive_rows_mend_test.py"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drive_rows_mend as m

HEAD = "drive_id\tname\tfolder\ttype\tbytes\tadded\tmodified\tstatus\twork_or_card\tbatch\tqueue_item\tnote\tinventoried\n"
INV = (HEAD
       + 'A1\t"Book" one.pdf\tf\tpdf\t10\t2026-12-12\t2026-12-12\tnew\tw.new-one\tA6\tq\tfrom the file name\t2026-12-17\n'
       + "B2\tBook two.pdf\tf\tpdf\t20\t2026-12-12\t2026-12-12\tnew\tw.two\tA6\tq\t\t2026-12-17\n"
       + "A1\tBook one.pdf\tf\tpdf\t10\t2026-12-01\t2026-12-01\tnew\tw.new-one\tA6\tq\told\t2026-12-08\n")
CARDS = ("card\tdrive_id\tinventoried\n"
         "w.new-one\tA1\t2026-12-17\n"
         "w.new-one\tA1\t2026-12-08\n"
         "w.two\tB2\t2026-12-17\n")


def setup():
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, "notes"))
    open(os.path.join(d, "notes", "drive-inventory.tsv"), "w", encoding="utf-8").write(INV)
    open(os.path.join(d, "notes", "drive-cards.tsv"), "w", encoding="utf-8").write(CARDS)
    return d


def test_mend():
    d = setup()
    m.mend(d, [("A1", "card", "w.held-one"), ("A1", "note+", "checked"), ("B2", "note", "title page read")],
           "2026-12-17")
    inv = open(os.path.join(d, "notes", "drive-inventory.tsv"), encoding="utf-8").read().split("\n")
    cards = open(os.path.join(d, "notes", "drive-cards.tsv"), encoding="utf-8").read().split("\n")
    assert inv[0] + "\n" == HEAD
    assert inv[1].split("\t")[8] == "w.held-one" and inv[1].split("\t")[11] == "from the file name; checked"
    assert inv[1].split("\t")[1] == '"Book" one.pdf'
    assert inv[2].split("\t")[11] == "title page read"
    assert inv[3].split("\t")[8] == "w.new-one" and inv[3].split("\t")[11] == "old"
    assert cards[1] == "w.held-one\tA1\t2026-12-17"
    assert cards[2] == "w.new-one\tA1\t2026-12-08"
    assert cards[3] == "w.two\tB2\t2026-12-17"


def test_unknown_id_writes_nothing():
    d = setup()
    try:
        m.mend(d, [("A1", "card", "w.x"), ("ZZ", "note", "x")], "2026-12-17")
    except SystemExit:
        pass
    else:
        raise AssertionError("an unknown id must stop the run")
    assert open(os.path.join(d, "notes", "drive-inventory.tsv"), encoding="utf-8").read() == INV
    assert open(os.path.join(d, "notes", "drive-cards.tsv"), encoding="utf-8").read() == CARDS


if __name__ == "__main__":
    test_mend()
    test_unknown_id_writes_nothing()
    print("ok")
