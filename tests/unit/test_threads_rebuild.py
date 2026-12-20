"""tools/threads/rebuild.py: the threads rebuilt (its STYLE). The pure parts on tables of their own; the whole run on
a copy of the fixture, twice (the second changes nothing)."""
import csv
import hashlib
import importlib.util
import os
import re
import subprocess
import sys

import pytest

from conftest import FIXTURE, REPO, fixture_copy

spec = importlib.util.spec_from_file_location("rebuild", os.path.join(REPO, "tools", "threads", "rebuild.py"))
rb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rb)

PARENT = {"china": None, "china-agriculture": "china", "china-famine": "china-agriculture",
          "china-agriculture-pigs": "china-agriculture", "china-forests": "china", "china-liu": "china",
          "overseas-chinese": None, "indonesia": None, "china-united-front": "china"}


@pytest.mark.parametrize("thread, also, new, want", [
    # an ancestor of the new thread in also: the new thread takes its place
    ("china-liu", ["china-agriculture"], "china-agriculture-pigs", ("china-liu", ["china-agriculture-pigs"], "replaced")),
    # a sibling filed: added beside it
    ("china-famine", [], "china-agriculture-pigs", ("china-famine", ["china-agriculture-pigs"], "added")),
    ("china-liu", ["china-agriculture", "china-famine"], "china-forests",
     ("china-liu", ["china-agriculture", "china-famine", "china-forests"], "added")),
    # filed under its parent: nothing moves; the second list asks for the primary thread
    ("china-agriculture", [], "china-agriculture-pigs", ("china-agriculture", [], "primary")),
    ("china", [], "china-forests", ("china", [], "primary")),
    # there already
    ("china-liu", ["china-forests"], "china-forests", ("china-liu", ["china-forests"], "has")),
    ("indonesia", [], "overseas-chinese", ("indonesia", ["overseas-chinese"], "added")),
])
def test_file_one(thread, also, new, want):
    assert rb.file_one(thread, list(also), new, PARENT) == want


def test_renamed_threads():
    e = {"thread": "europe-and-the-alliance-federal-republic",
         "also": ["europe-and-the-alliance-britain", "west-germany", "china-industry-coal"]}
    assert rb.renamed_threads(e) == ("west-germany", ["britain", "china-coal"])
    assert rb.renamed_threads({"thread": "cuba"}) == ("cuba", [])


@pytest.mark.parametrize("text, want", [
    ("Fenglin forestry bureau. Liu Shaoqi sees the forest. To the heads: more.",
     "Fenglin forestry bureau. Liu Shaoqi sees the forest."),
    ("Zhou on the plan: the four targets (steel, coal, timber, oil) kept. Later, more.",
     "Zhou on the plan: the four targets   kept."),
    ("Changsha, 11 a.m. Hu Qiaomu to Mao on the Hunan group and its work. Then forestry.",
     "Changsha, 11 a.m. Hu Qiaomu to Mao on the Hunan group and its work."),
])
def test_head(text, want):
    assert rb.head(text) == want


@pytest.mark.parametrize("thread, text, strong", [
    ("china-agriculture-pigs", "The Shandong committee surveys four pig-raising units.", True),
    ("china-agriculture-pigs", "Pig iron output rises.", False),
    ("china-agriculture-irrigation", "Zhou on Shandong's water conservancy.", True),
    ("china-agriculture-irrigation", "The Ministry of Water Conservancy and Electric Power reports.", False),
    ("china-forests", "Peng Zhen on coal and timber.", True),
    ("china-shipping", "China and Indonesia sign a maritime agreement.", True),
    ("china-shipping", "The Yangtze steamers run again.", False),
    ("overseas-chinese", "Returned overseas Chinese settled on farms.", True),
    ("communist-parties-abroad", "Deng meets the delegation of the Communist Party of Australia.", True),
    ("communist-parties-abroad", "The Japanese Communist Party's congress.", True),
    ("communist-parties-abroad", "The CPI rises 0.2 percent.", False),
    ("communist-parties-abroad", "The Soviet Communist Party's plenum.", False),
])
def test_strong_patterns(thread, text, strong):
    _, s, _, never = rb.FILE[thread]
    t = re.sub(never, " ", text) if never else text
    assert bool(re.search(s, t)) is strong


def test_every_top_level_thread_classed():
    """A top-level thread takes 'U.S.:' unless it is a place abroad or an exception; none is both."""
    assert not rb.ABROAD & rb.EXCEPT
    assert "press-and-broadcasting" in rb.US_THREADS({"press-and-broadcasting": None, "britain": None})
    assert "britain" not in rb.US_THREADS({"britain": None})


def test_checked_ids_are_china_threads():
    for t, ids in rb.CHECKED.items():
        assert rb.FILE[t][0] == rb.CHINA
        assert all(i.startswith("cal.") for i in ids)


def _digest(root):
    h = hashlib.sha1()
    for d in ("lists/cal", "notes/leftovers"):
        for f in sorted(os.listdir(os.path.join(root, d))):
            with open(os.path.join(root, d, f), "rb") as fh:
                h.update(f.encode() + fh.read())
    return h.hexdigest()


def test_run_on_the_fixture_twice(tmp_path):
    root = fixture_copy(tmp_path / "fx")
    env = dict(os.environ, BIB_ROOT=root)
    cmd = [sys.executable, "-I", os.path.join(REPO, "tools", "threads", "rebuild.py"), "--date=2000-01-01"]
    subprocess.run(cmd, env=env, check=True, capture_output=True, text=True)
    th = open(os.path.join(root, "lists", "cal", "th.yaml"), encoding="utf-8").read()
    assert "id: cal.thread.britain\n" in th and "cal.thread.europe-and-the-alliance-britain" in th   # its alias
    assert "id: cal.thread.china-agriculture-pigs\n" in th and "id: cal.thread.turkey-1960-coup\n" in th
    for f in os.listdir(os.path.join(root, "lists", "cal")):
        text = open(os.path.join(root, "lists", "cal", f), encoding="utf-8").read()
        if f != "th.yaml":
            assert not re.search(r"(?m)^\s+(?:thread: |also: .*)europe-and-the-alliance-(?:britain|france|"
                                 r"federal-republic|turkey)\b", text)
    with open(os.path.join(root, "notes", "leftovers", "threads-us-cut-2000-01-01.tsv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert all(r["foreign_sign"] and r["group"] in ("foreign", "both") for r in rows)
    before = _digest(root)
    subprocess.run(cmd, env=env, check=True, capture_output=True, text=True)
    assert _digest(root) == before                      # STYLE 8: a second run changes nothing
