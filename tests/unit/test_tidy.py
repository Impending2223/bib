"""./bib tidy (tools/tidy.py), and the forms made as an entry is written (tools/bib/citeform.py, STYLE 2)."""
import importlib.util
import os

from tools.bib import citeform, cli

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def tidy():
    sp = importlib.util.spec_from_file_location("tidy", os.path.join(ROOT, "tools", "tidy.py"))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def test_a_written_entry_takes_title_case_and_dashes():
    e = {"id": "cal.1961-01-01.x", "n": "Telegram From the Embassy, 312-313; Jan. 3, 1939-Jan. 3, 1969."}
    citeform.entry(e)
    assert e["n"] == "Telegram from the Embassy, 312–13; Jan. 3, 1939–Jan. 3, 1969."


def test_a_law_and_a_sentence_are_left():
    t = "Pub. L. 88-352. From the start he objected."
    assert citeform.words(t, note=True) == t


def test_every_pass_names_a_script_that_is_there():
    t = tidy()
    names = [p[0] for p in t.PASSES + t.APART]
    assert len(set(names)) == len(names)
    assert all(os.path.exists(os.path.join(ROOT, p[1][0])) for p in t.PASSES + t.APART)
    assert not {"told-apart", "threads"} & {p[0] for p in t.PASSES}


def test_an_unknown_pass_is_refused():
    assert tidy().main(["--only", "nosuch"]) == 2


def test_prcheck_tidies_first():
    assert cli.PRSTEPS[0] == "tidy"
