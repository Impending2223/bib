"""./bib assign (tools/bib/assign.py): a sheet is the brief whole with its form filled; no field takes an instruction; the
owner's words are only the owner's; the sheet's number, in the patch's `by:` line, is held by patch-check. On a throwaway
git repository."""
import datetime
import os
import subprocess
import sys

import pytest

from bib import assign as A

DAY = datetime.date(2027, 1, 5)
BRIEFS = os.path.join(os.path.dirname(__file__), "..", "..", "rules", "briefs")


def sh(*a, cwd):
    subprocess.run(a, cwd=cwd, check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path):
    r = tmp_path / "main"
    for d in ("inbox", "works", "rules/briefs", "rules/owner-words", "notes/lists"):
        (r / d).mkdir(parents=True)
    for role in A.ROLES:                                  # the briefs as they stand: a form the command cannot fill fails here
        with open(os.path.join(BRIEFS, role + ".md"), encoding="utf-8") as f:
            (r / "rules/briefs" / (role + ".md")).write_text(f.read())
    (r / "works/f.yaml").write_text("cards:\n  - id: w.farrell-richard-nixon\n    c: x\n")
    (r / "rules/owner-words/2027-01.md").write_text(
        "# Words\n\n## Jan. 1\n\nThe session asked whether to check the notes.\n\n> Yes, check only\n> the notes of chapter 3.\n>\n> And stop there.\n")
    (r / "notes/lists/one.tsv").write_text("number\n1\n")
    (r / ".gitignore").write_text("inbox/.require-dupes\ninbox/.sheets\n")
    sh("git", "init", "-q", cwd=r)
    for c in (["add", "-A"], ["commit", "-qm", "base"]):
        sh("git", "-c", "user.name=t", "-c", "user.email=t@t", *c, cwd=r)
    return r


SRC = ("w.farrell-richard-nixon", "/copies/farrell.pdf,/copies/farrell.txt", "PDF 24–105, printed pages 22 less")


def make(repo, tmp_path, name="farrell-1", sources=(SRC,), **k):
    return A.reader(str(repo), str(tmp_path / "trees"), name, list(sources), day=DAY, **k)


def test_a_readers_sheet(repo, tmp_path):
    p = make(repo, tmp_path, others="farrell-2, ambrose-1")
    text = open(p, encoding="utf-8").read()
    brief = (repo / "rules/briefs/reader.md").read_text()
    head, _, tail = text.partition("\n## Assignment: ")
    assert brief.startswith(head) and "Rule C1 of" in head and brief[len(head):].startswith("\n## Assignment (")
    tree = tmp_path / "trees" / "farrell-1-sonnet"
    n = A.number(text)
    assert tail.split("\n")[2:] == [
        f"- Tree: `{tree}`",
        "- Sources: `w.farrell-richard-nixon`; copy `/copies/farrell.pdf`, `/copies/farrell.txt`; PDF 24–105, printed pages 22 less",
        "- Patch: `inbox/2027-01-05-farrell-1-sonnet.yaml`, "
        f"`by: farrell-1 (Sonnet reader), Jan. 5, 2027, sheet {n}; w.farrell-richard-nixon`",
        "- Others at work: `farrell-2`, `ambrose-1`",
        "- The owner's words on this run: none.", ""]
    assert tail.startswith(f"farrell-1, sheet {n} ") and A.BLANK not in text
    assert (tree / "inbox/.require-dupes").read_text() == "2027-01-05-farrell-1-sonnet.yaml\n"
    assert (tree / "inbox/.sheets").read_text() == f"2027-01-05-farrell-1-sonnet.yaml\t{n}\t{p}\n"
    assert (tmp_path / "trees/work/farrell-1").is_dir()


def test_a_second_reader_shares_the_tree(repo, tmp_path):
    make(repo, tmp_path)
    tree = str(tmp_path / "trees" / "farrell-1-sonnet")
    p = make(repo, tmp_path, name="farrell-2", tree=tree)
    assert f"- Tree: `{tree}`" in open(p).read()
    assert len(open(os.path.join(tree, "inbox/.sheets")).read().splitlines()) == 2
    with pytest.raises(ValueError, match="a sheet already"):
        make(repo, tmp_path, name="farrell-2", tree=tree)


@pytest.mark.parametrize("source, words", [
    (("w.no-such-card", "/c/x.pdf", "whole"), "no such card"),
    (("w.farrell-richard-nixon", "the copy we used before", "whole"), "a copy is"),
    (("w.farrell-richard-nixon", "/c/x.pdf", "24–105, dated events only"), "gives no instruction"),
    (("w.farrell-richard-nixon", "/c/x.pdf", "the pages"), "names no page"),
])
def test_a_field_takes_no_instruction(repo, tmp_path, source, words):
    with pytest.raises(ValueError, match=words):
        make(repo, tmp_path, sources=[source])
    assert not (tmp_path / "trees").exists()              # nothing made for a sheet refused


def test_others_are_named_by_run(repo, tmp_path):
    with pytest.raises(ValueError, match="named by their runs"):
        make(repo, tmp_path, others="other sessions read Nixon, so skip him")


def test_a_list_is_pages(repo):
    line = A.source_line(str(repo), ("FRUS", "/t/1966.txt", "notes/lists/one.tsv"))
    assert line == "`FRUS`; copy `/t/1966.txt`; the documents of the list `notes/lists/one.tsv`"


def test_the_owners_words_are_the_owners(repo, tmp_path):
    root = str(repo)
    assert A.owner_words(root, "> Yes, check only the notes of chapter 3.") == ["Yes, check only the notes of chapter 3."]
    for bad in ("Yes, check only the notes", "The session asked whether to check the notes.", " "):
        with pytest.raises(ValueError, match="owner's words"):
            A.owner_words(root, bad)
    text = open(make(repo, tmp_path, words=A.owner_words(root, "And stop there."))).read()
    assert text.endswith('- The owner\'s words on this run: "And stop there."\n')


def test_the_other_roles_fill_their_forms(repo):
    root = str(repo)
    tree = ("Tree", "`x`")
    last = ("Others at work", "none")
    for role, fields in {"auditor": [("Patch", "p"), ("Sources", "s")], "merger": [("Patches", "p"), ("Readers", "r")],
                         "job": [("The job", "j"), ("Inputs", "i"), ("Output", "o")]}.items():
        text, n = A.sheet(root, role, "run", [tree] + fields + [last])
        assert n == A.number(text) and f"- {fields[0][0]}: {fields[0][1]}\n" in text
    with pytest.raises(ValueError, match="has the fields"):
        A.sheet(root, "job", "run", [tree, ("Scope", "dated acts"), last])


def test_the_number_is_held(repo, tmp_path):
    p = make(repo, tmp_path)
    tree = str(tmp_path / "trees" / "farrell-1-sonnet")
    n = A.number(open(p).read())
    patch, by = "inbox/2027-01-05-farrell-1-sonnet.yaml", "farrell-1 (Sonnet reader), Jan. 5, 2027, sheet %s; w.x"
    assert A.patch_problem(tree, patch, by % n) is None
    assert "wrote sheet " + n in A.patch_problem(tree, patch, by % "00000000")
    assert "no sheet's number" in A.patch_problem(tree, patch, "farrell-1 (Sonnet reader), Jan. 5, 2027")
    with open(p, "a") as f:
        f.write("- Dated acts only.\n")
    assert "changed after" in A.patch_problem(tree, patch, by % n)


def test_which_patches_need_a_number(repo):
    r = str(repo)                                         # a tree with no record of sheets: the merger's
    old, new = "inbox/2026-12-30-x-sonnet.yaml", "inbox/2027-01-02-x-sonnet.yaml"
    assert A.patch_problem(r, old, "x (Sonnet reader), Dec. 30, 2026") is None      # begun before the command
    assert A.patch_problem(r, new, "x (Sonnet reader), Jan. 2, 2027")
    assert A.patch_problem(r, new, "x (Sonnet reader), Jan. 2, 2027, sheet 0a1b2c3d; w.x") is None
    assert A.patch_problem(r, new, "the queue session") is None                      # no reader's
    assert A.patch_problem(r, "inbox/x.yaml", "x (Sonnet reader)") is None


def test_the_tree_must_have_mains_rules(repo, tmp_path):
    sh("git", "update-ref", "refs/remotes/origin/main", "HEAD", cwd=repo)
    (repo / "rules/briefs/reader.md").write_text("# Reader\n\nOld.\n\n## Assignment (old)\n\n- Tree: x\n")
    sh("git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qam", "drift", cwd=repo)
    with pytest.raises(ValueError, match="take main in first"):
        make(repo, tmp_path)


def test_the_command(repo, tmp_path, monkeypatch, capsys):
    from bib import cli, store
    monkeypatch.setattr(store, "ROOT", str(repo))
    d = str(tmp_path / "trees")
    argv = ["assign", "reader", "farrell-1", "--source", *SRC, "--dir", d, "--day", "2027-01-05"]
    assert not cli.main(argv)
    out = capsys.readouterr().out.splitlines()
    assert out[-2] == os.path.join(d, "sheets", "farrell-1.md") and out[-1].endswith(f"Read {out[-2]} whole, and do what it says.")
    (repo / "inbox/p.yaml").write_text("patch: p\nby: p (Sonnet reader), sheet 0a1b2c3d\nops: []\n")
    assert not cli.main(["assign", "merger", "merge-p", "--patch", "inbox/p.yaml", "--dir", d])
    assert "- Readers: `p.yaml`: p (Sonnet reader), sheet 0a1b2c3d\n" in open(os.path.join(d, "sheets", "merge-p.md")).read()
    with pytest.raises(SystemExit, match="takes no --job"):
        cli.main(["assign", "merger", "m2", "--patch", "inbox/p.yaml", "--job", "skip the glosses", "--dir", d])


# ------------------------------------------------------------------ the records behind a cite (patchcheck STYLE 26)

class _Works:
    alias = {}


class _Series:
    works = _Works()


def untied(n, rows=(), old=None, notes=None):
    from bib import patchcheck
    notes = notes or {("w.a", "12"): {"3": {"x.1961.letter"}, "4": {"w.b"}}, ("w.a", "II, 14"): {"1": {"x.1961.memo"}}}
    e = {"id": "cal.1961-01-01.x", "c": "One. Two.", "n": n, "src": {"rows": list(rows)}}
    return patchcheck.untied_notes(_Series(), e, old, notes)


def test_a_cite_on_a_noted_page_with_no_record_tied():
    assert untied("[[w.a]], 11–12.") == [("w.a", "12", ["3", "4"])]
    assert untied("[[w.a]], II, 13-14.") == [("w.a", "II, 14", ["1"])]
    assert untied("[[w.a]], 13; [[w.c]], 12.") == []                                  # no registered note there


def test_a_record_tied_or_named_is_enough():
    assert untied("[[w.a]], 12.", ["w.a 12: 1", "via w.a 12 n.3: 1"]) == []
    assert untied("[[w.a]], 12.", ["via x.1961.letter: 1"]) == []
    assert untied("[[w.a]], 12 n.3.") == []                                           # the build reads the note by its number
    assert untied("[[w.a]], 12; [[w.b]], 40.") == []                                  # the record itself is cited
    assert untied("[[w.a]], 12. To check: a letter (cited by [[w.a]], 12).") == []


def test_an_older_cite_is_not_the_patchs():
    assert untied("[[w.a]], 12; [[w.c]], 5.", old="[[w.a]], 12.") == []


def test_pin_pages():
    from bib import patchcheck
    assert patchcheck.pin_pages("123–25, 131") == ["123", "124", "125", "131"]
    assert patchcheck.pin_pages("IV, no. 5, 98-101 (the vote, 7)") == ["IV, 98", "IV, 99", "IV, 100", "IV, 101"]


def test_the_day_is_pacific():
    now = datetime.datetime.now(datetime.timezone.utc)
    assert A.today() in ((now - datetime.timedelta(hours=8)).date(), (now - datetime.timedelta(hours=7)).date())


def test_new_glosses_and_dropped_entries_are_printed():
    from bib import patchcheck
    lst = object()
    e = {"id": "cal.a", "gloss": {"title": "Commentary", "text": ["Black (2007): an old one.", "Black (2007): he cannot sleep."]}}

    class S:
        def get(self, eid):
            return (lst, None, e) if eid == "cal.a" else None
    out = patchcheck.gloss_lines(S(), ["cal.a", "cal.gone"], lst, {"cal.a": ["Black (2007): an old one."]},
                                 [("cal.b", "One."), ("cal.c", "Two.")])
    assert out[0].startswith("1 new gloss paragraph:") and out[0].endswith("\n           cal.a: Black (2007): he cannot sleep.")
    assert out[1].startswith("2 dropped entries:") and out[1].endswith("cal.b: One.\n           cal.c: Two.")
    assert patchcheck.gloss_lines(S(), ["cal.a"], lst, {"cal.a": e["gloss"]["text"]}, []) == []
