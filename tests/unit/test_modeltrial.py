import os
import re
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
import modeltrial as mt  # noqa: E402

LIST = ("key\tvolume\tnumber\tdate\theading\tentries of its days that may record it\n"
        "frus:frus1961-63v01/d127\tFRUS 1961–63, I\t127\t1961-09-05\tTelegram\t\n"
        "frus:frus1961-63v01/d128\tFRUS 1961–63, I\t128\t1961-09-08\tTelegram\t\n")


@pytest.fixture
def setup(tmp_path, monkeypatch):
    out = tmp_path / "model-trial"
    out.mkdir()
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=mt.ROOT, capture_output=True, text=True).stdout.strip()
    (out / "base.txt").write_text(head + "\n")
    monkeypatch.setattr(mt, "OUT", str(out))
    monkeypatch.setattr(mt, "TRIALS", str(tmp_path / "trials"))
    lst = tmp_path / "1961-09-x.tsv"
    lst.write_text(LIST)
    monkeypatch.setattr(mt, "listfile", lambda n: str(lst))
    return tmp_path


def test_codes_are_distinct_and_say_nothing():
    codes = list(mt.RCODES.values()) + list(mt.ACODES.values())
    assert len(set(codes)) == len(codes)
    for r, c in list(mt.RCODES.items()) + list(mt.ACODES.items()):
        # sl's "h" was a slip of Dec. 18, 2026, found by this test after its reader had started; kept so that its
        # saved work matches its code (notes/model-trial/README.md, "The lean test")
        if r != "sl":
            assert not re.search(r"[hso]", c)


def test_the_plan():
    rs = mt.runs()
    readers = [x for x in rs if x[2] is None]
    audits = [x for x in rs if x[2]]
    assert len(readers) == 13 + 18 + 4 + 6 + 3 and len(audits) == 14
    arms = {mt.arm_of(r, a) for r, _, a, _, _ in audits}
    assert arms == {"hs", "ho", "ss", "so", "so2", "so-cross-sonnet"}
    assert [(r, lst) for r, lst, a, _, _ in audits if mt.arm_of(r, a) == "so-cross-sonnet"] == [("so", "5")]
    assert all(t.startswith(mt.TRIALS) for *_, t in rs)


def test_self_marking_readers(setup):
    marked = [x for x in mt.runs() if x[0][1:2] == "m"]
    assert len(marked) == 18 and all(a is None for _, _, a, _, _ in marked)
    assert {m for _, _, _, m, _ in marked} == {"haiku", "sonnet"}
    p = mt.prompt("hm2", "2")
    tail = p.split("## Assignment", 1)[1]
    assert "## Trial instruction" in tail and "## Passed over" in tail
    assert not mt.MODEL_WORDS.search(tail)
    assert "## Trial instruction" not in mt.prompt("hs", "2")
    assert len(set(mt.RCODES.values())) == len(mt.RCODES)


def test_names_carry_only_codes():
    assert mt.name("hs", 2) == "frus-1961-09-2-k"
    assert mt.patch_rel("so", 5) == "inbox/2026-12-16-frus-1961-09-5-v.yaml"
    assert mt.tree("so", "5", "opus").endswith("/v-5-y")


def test_reader_prompt_is_brief_and_fixed_form(setup):
    p = mt.prompt("hs", "2")
    assert p.startswith("# Reader")
    assert "Rule C1 of `rules/content.md`, whole" in p
    tail = p.split("## Assignment", 1)[1]
    assert re.findall(r"^- (\w[\w ]*):", tail, re.M) == ["Sources", "Patch", "Others at work"]
    assert "2 documents, Sept. 5-8, 1961" in tail
    assert "inbox/2026-12-16-frus-1961-09-2-k.yaml" in tail
    assert not mt.MODEL_WORDS.search(tail)


def test_auditor_prompt_same_for_every_audit_but_codes(setup):
    texts = [mt.prompt(r, lst, a) for r, lst, a, _, _ in mt.runs() if a and lst == "5"]
    norm = set()
    for t in texts:
        t = re.sub(r"/[a-z]-5(-[a-z])?`", "/TREE`", t)
        t = re.sub(r"frus-1961-09-5-[a-z]\b", "NAME", t)
        norm.add(t)
        assert not mt.MODEL_WORDS.search(t.split("## Assignment", 1)[1])
    assert len(texts) == 6 and len(norm) == 1
    assert re.findall(r"^- (\w[\w ]*):", texts[0].split("## Assignment", 1)[1], re.M) == [
        "Patch", "Sources", "Others at work"]


def test_unknown_runs_refused():
    with pytest.raises(SystemExit):
        mt.check("so2", "2")
    with pytest.raises(SystemExit):
        mt.check("hs", "5", "opus")
    with pytest.raises(SystemExit):
        mt.check("so", "2", "sonnet")
    mt.check("so", "5", "sonnet")
    mt.check("so2", "5", "opus")


def test_model_words():
    assert mt.MODEL_WORDS.search("read by Haiku")
    assert not mt.MODEL_WORDS.search("Haikus of Basho, opuscule")


@pytest.mark.slow                     # two checkouts of the whole repository: it grows with it
def test_reader_to_audit_round_trip(setup):
    mt.cmd_setup("so2", "5")
    t = mt.tree("so2", "5")
    p = os.path.join(t, mt.patch_rel("so2", "5"))
    with open(p, "w") as f:
        f.write("patch: x\nby: a reader by Haiku\nops: []\n")
    assert mt.MODEL_WORDS.search(open(p).read())
    mt.cmd_save("so2", "5")
    d = mt.saved("so2", "5")
    assert os.path.exists(os.path.join(d, os.path.basename(p)))
    assert "a reader by Haiku" in open(os.path.join(d, "tree.diff")).read()
    with pytest.raises(SystemExit):
        mt.cmd_save("so2", "5")
    try:
        mt.cmd_setup("so2", "5", "opus")
        ta = mt.tree("so2", "5", "opus")
        assert open(os.path.join(ta, mt.patch_rel("so2", "5"))).read() == open(p).read()
        for a in (None, "opus"):
            if a:
                mt.cmd_save("so2", "5", a)
            mt.cmd_drop("so2", "5", a)
    finally:
        subprocess.run(["git", "worktree", "prune"], cwd=mt.ROOT)
    assert not os.path.exists(t)
