"""./bib readers (tools/bib/readers.py): two worktrees of one commit, the merge with the second reader's ids renamed,
its ledger claims renamed with them (rows carry the patch's name without its date), the people registers joined with
no key twice, and the trees removed. On a throwaway git repository."""
import os
import subprocess
import sys

import pytest

from bib import readers as R

PATCH = """patch: {name}
ops:
  - add:
      entry: {{id: {id}, c: text of {id}, n: See [[{id}]].}}
"""
BASE_LEDGER = "1961-01-01\tx\tcal.1961-01-01.x\tbase claim\told-patch\n"


def sh(*a, cwd):
    subprocess.run(a, cwd=cwd, check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path):
    r = tmp_path / "main"
    (r / "inbox").mkdir(parents=True)
    (r / "sources").mkdir()
    (r / "inbox" / "new-entries.tsv").write_text(BASE_LEDGER)
    (r / "sources" / "people.yaml").write_text("# header\nalpha: {name: Alpha}\nbeta: {name: Beta}\n")
    sh("git", "init", "-q", cwd=r)
    sh("git", "-c", "user.name=t", "-c", "user.email=t@t", "add", "-A", cwd=r)
    sh("git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "base", cwd=r)
    return r


def read_as(tree, who, patch, eid, people):
    stem = "2026-12-19-" + patch
    (tree / "inbox" / (stem + ".yaml")).write_text(PATCH.format(name=patch, id=eid))
    with open(tree / "inbox" / "new-entries.tsv", "a") as f:
        f.write("1961-05-05\tx\t%s\twords by %s\t%s\n" % (eid, who, patch))   # the name without the date
    with open(tree / "sources" / "people.yaml", "a") as f:
        f.write(people)


def test_setup_merge_drop(repo, tmp_path):
    d = str(tmp_path / "trees")
    s, h = R.setup(str(repo), d, "frus-x")
    assert os.path.basename(s) == "frus-x-sonnet" and os.path.basename(h) == "frus-x-haiku"
    assert subprocess.run(["git", "rev-parse", "HEAD"], cwd=s, capture_output=True, text=True).stdout == \
        subprocess.run(["git", "rev-parse", "HEAD"], cwd=h, capture_output=True, text=True).stdout
    with pytest.raises(SystemExit):
        R.setup(str(repo), d, "frus-x")
    from pathlib import Path
    clash = "cal.1961-05-05.x"
    read_as(Path(s), "sonnet", "frus-x-a", clash, "gamma: {name: Gamma}\ndelta: {name: Delta}\n")
    read_as(Path(h), "haiku", "frus-x-b", clash, "gamma: {name: Gamma}\nepsilon: {name: Epsilon}\n")
    (Path(h) / "inbox" / "witnesses").mkdir()
    (Path(h) / "inbox" / "witnesses" / "2026-12-19-frus-x-b.yaml").write_text("- id: %s\n" % clash)
    # the haiku reader's ledger could not see the sonnet's: no rows of the other's are in it
    assert clash not in (Path(h) / "inbox" / "new-entries.tsv").read_text().replace(clash + "\twords by haiku", "")
    with pytest.raises(SystemExit):
        R.drop(str(repo), d, "frus-x")                      # not merged yet
    pl = R.plan(str(repo), d, "frus-x", lambda i: False)
    assert pl["renamed"] == {"sonnet": {}, "haiku": {clash: clash + "-2"}}
    R.apply(str(repo), d, "frus-x", pl)
    a = (repo / "inbox" / "2026-12-19-frus-x-a.yaml").read_text()
    b = (repo / "inbox" / "2026-12-19-frus-x-b.yaml").read_text()
    assert "id: %s," % clash in a and "id: %s-2," % clash in b and "[[%s-2]]" % clash in b
    assert (repo / "inbox" / "witnesses" / "2026-12-19-frus-x-b.yaml").read_text() == "- id: %s-2\n" % clash
    rows = [l.split("\t") for l in (repo / "inbox" / "new-entries.tsv").read_text().splitlines()]
    assert [(r[2], r[4]) for r in rows[1:]] == [(clash, "frus-x-a"), (clash + "-2", "frus-x-b")]
    keys = [l.split(":")[0] for l in (repo / "sources" / "people.yaml").read_text().splitlines() if not l.startswith("#")]
    assert keys == ["alpha", "beta", "gamma", "delta", "epsilon"]
    R.drop(str(repo), d, "frus-x")
    assert not os.path.exists(s) and not os.path.exists(h) and not os.path.exists(os.path.join(d, "frus-x.json"))
    assert "frus-x-sonnet" not in subprocess.run(["git", "worktree", "list"], cwd=repo, capture_output=True, text=True).stdout


def test_clash_with_the_tree_and_third_suffix(repo, tmp_path):
    d = str(tmp_path / "trees")
    s, h = R.setup(str(repo), d, "q")
    from pathlib import Path
    read_as(Path(s), "sonnet", "q-a", "cal.1961-05-05.x-2", "")
    read_as(Path(h), "haiku", "q-b", "cal.1961-05-05.x", "")
    pl = R.plan(str(repo), d, "q", lambda i: i == "cal.1961-05-05.x")   # the tree holds the plain id: haiku's is renamed
    assert pl["renamed"]["haiku"] == {"cal.1961-05-05.x": "cal.1961-05-05.x-3"}
    assert any(l.split("\t")[2] == "cal.1961-05-05.x-3" for l in pl["ledger"])


def test_free_suffix_skips_ids_the_tree_holds(repo, tmp_path):
    """The Dec. 19 case: the Sonnet patch holds ...-5, the calendar already holds ...-2; the free suffix is -3, not -2."""
    d = str(tmp_path / "trees")
    s, h = R.setup(str(repo), d, "cal-x")
    from pathlib import Path
    eid = "cal.1961-07-14.berlin-and-vienna-5"
    read_as(Path(s), "sonnet", "cal-x-a", eid, "")
    read_as(Path(h), "haiku", "cal-x-b", eid, "")
    held = {"cal.1961-07-14.berlin-and-vienna-2"}              # in the tree, not in the ledger or either patch
    pl = R.plan(str(repo), d, "cal-x", lambda i: i in held)
    assert pl["renamed"]["haiku"] == {eid: "cal.1961-07-14.berlin-and-vienna-3"}


def test_people_join():
    base = "# h\na: {name: A}\nb: {name: B}\n"
    main = base
    text, notes = R.join_people(main, base, [("sonnet", base + "c: {name: C}\nb: {name: B2}\n"),
                                             ("haiku", base + "c: {name: Other}\nd: {name: D}\nb: {name: B3}\n")])
    keys = [l.split(":")[0] for l in text.splitlines() if not l.startswith("#")]
    assert keys == ["a", "b", "c", "d"] and len(set(keys)) == 4
    assert "b: {name: B2}" in text and len(notes) == 2


def test_patch_names():
    assert R.patch_names("inbox/2026-12-16-frus-1961-09-2-b.yaml") >= {"frus-1961-09-2-b"}


def test_one_reader(repo, tmp_path):
    """--one: Sonnet's tree alone; its id that the tree has taken since is renamed, in its patch and its ledger row."""
    from pathlib import Path
    d = str(tmp_path / "trees")
    trees = R.setup(str(repo), d, "frus-y", one=True)
    assert [os.path.basename(t) for t in trees] == ["frus-y-sonnet"]
    read_as(Path(trees[0]), "sonnet", "frus-y", "cal.1961-05-05.x", "gamma: {name: Gamma}\n")
    pl = R.plan(str(repo), d, "frus-y", lambda i: i == "cal.1961-05-05.x")
    assert pl["renamed"] == {"sonnet": {"cal.1961-05-05.x": "cal.1961-05-05.x-2"}}
    assert "cal.1961-05-05.x-2" in pl["files"]["inbox/2026-12-19-frus-y.yaml"]
    assert pl["ledger"][0].split("\t")[2] == "cal.1961-05-05.x-2"
    R.apply(str(repo), d, "frus-y", pl)
    R.drop(str(repo), d, "frus-y")
    assert not os.path.exists(trees[0])
