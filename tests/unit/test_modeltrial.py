import os
import re
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
import modeltrial as mt  # noqa: E402


@pytest.fixture
def setup(tmp_path, monkeypatch):
    out = tmp_path / "model-trial"
    out.mkdir()
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=mt.ROOT, capture_output=True, text=True).stdout.strip()
    (out / "base.txt").write_text(head + "\n")
    monkeypatch.setattr(mt, "OUT", str(out))
    monkeypatch.setattr(mt, "TRIALS", str(tmp_path / "trials"))
    lst = tmp_path / "1961-09-2.tsv"
    lst.write_text("key\tvolume\tnumber\tdate\theading\tentries of its days that may record it\n"
                   "frus:frus1961-63v01/d127\tFRUS 1961–63, I\t127\t1961-09-05\tTelegram\t\n"
                   "frus:frus1961-63v01/d128\tFRUS 1961–63, I\t128\t1961-09-08\tTelegram\t\n")
    monkeypatch.setattr(mt, "listfile", lambda n: str(lst))
    return tmp_path


def test_codes_are_distinct_and_say_nothing():
    assert len(set(mt.CODES.values())) == len(mt.ARMS)
    for c in mt.CODES.values():
        assert not re.search(r"[hso]", c)


def test_names_carry_only_the_code():
    assert mt.name("hs", 2) == "frus-1961-09-2-k"
    assert mt.patch_rel("so", 5) == "inbox/2026-12-16-frus-1961-09-5-v.yaml"


def test_reader_prompt_is_brief_and_fixed_form(setup):
    p = mt.prompt("reader", "hs", 2)
    assert p.startswith("# Reader")
    assert "Rule C1 of `rules/content.md`, whole" in p
    tail = p.split("## Assignment", 1)[1]
    fields = re.findall(r"^- (\w[\w ]*):", tail, re.M)
    assert fields == ["Sources", "Patch", "Others at work"]
    assert "2 documents, Sept. 5-8, 1961" in tail
    assert "inbox/2026-12-16-frus-1961-09-2-k.yaml" in tail
    assert not mt.MODEL_WORDS.search(tail)


def test_auditor_prompt_same_in_every_arm_but_code(setup):
    texts = {arm: mt.prompt("auditor", arm, 2) for arm in mt.ARMS}
    norm = {re.sub(r"-%s\b" % mt.CODES[a], "-X", t).replace("/%s-2" % mt.CODES[a], "/X-2") for a, t in texts.items()}
    assert len(norm) == 1
    for t in texts.values():
        assert not mt.MODEL_WORDS.search(t.split("## Assignment", 1)[1])
    fields = re.findall(r"^- (\w[\w ]*):", texts["so"].split("## Assignment", 1)[1], re.M)
    assert fields == ["Patch", "Sources", "Others at work"]


def test_model_words():
    assert mt.MODEL_WORDS.search("read by Haiku")
    assert not mt.MODEL_WORDS.search("Haikus of Basho, opuscule")
