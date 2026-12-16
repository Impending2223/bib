"""tools/workflow/runs.py: the run log. The counting of a patch's ops, the add, the sum."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
import runs as R  # noqa: E402

PATCH = """patch: t
by: a test
ops:
- add:
    entry: {id: cal.1961-04-15.cuba-9, when: Apr. 15, date: '1961-04-15', thread: cuba, c: X, n: Y}
- add:
    entry: {id: cal.1961-04-16.cuba-9, when: Apr. 16, date: '1961-04-16', thread: cuba, c: X, n: Y}
- edit: {id: cal.1961-04-17.cuba, base: abcd1234, set: {c: Z}}
- cite: {id: cal.1961-04-17.cuba, item: '[[w.x]], 1'}
- cite: {id: cal.1961-04-18.cuba, item: '[[w.x]], 2'}
- add-words: {id: cal.1961-04-18.cuba, after: a, words: b, item: c}
"""


def write_patch(tmp_path, text=PATCH, name="p.yaml"):
    p = tmp_path / name
    p.write_text(text, encoding="utf-8")
    return str(p)


def test_count_ops():
    ops, new = R.count_ops({"ops": [{"add": {}}, {"add": {}}, {"edit": {}}, {"cite": {}}, {"cite": {}},
                                    {"add-words": {}}, "junk", {}]})
    assert ops == {"add": 2, "cite": 2, "edit": 1, "add-words": 1} and new == 2
    assert R.fmt_counts(ops) == "add:2 cite:2 add-words:1 edit:1"
    assert R.count_ops({"ops": None}) == ({}, 0) and R.count_ops([]) == ({}, 0)


def test_count_patches_sums_several(tmp_path):
    a = write_patch(tmp_path)
    b = write_patch(tmp_path, "patch: u\nby: t\nops:\n- names: {id: x, add: [a]}\n- add: {entry: {id: y}}\n", "q.yaml")
    ops, new = R.count_patches([a, b])
    assert new == 3 and R.fmt_counts(ops) == "add:3 cite:2 add-words:1 edit:1 names:1"


@pytest.mark.parametrize("text,want", [
    ("date:2 thread:1", {"date": 2, "thread": 1}),
    ("date:2, thread:1 date:1", {"date": 3, "thread": 1}),
    ("", {}),
])
def test_parse_counts(text, want):
    assert R.parse_counts(text) == want


def test_parse_counts_refuses_junk():
    with pytest.raises(ValueError):
        R.parse_counts("date 2")


def test_add_fills_from_patch_and_refuses_twice(tmp_path):
    log = str(tmp_path / "notes" / "runs.tsv")
    row = R.make_row("frus-1961-02-1-reader", "reader", "sonnet", date="2026-12-16", tokens=300000, calls=120,
                     minutes=50, pages=40, patches=[write_patch(tmp_path)], note="a\tnote\nhere")
    R.add(row, log)
    rows = R.read_log(log)
    assert len(rows) == 1
    r = rows[0]
    assert r["ops"] == "add:2 cite:2 add-words:1 edit:1" and r["new"] == "2" and r["tokens"] == "300000"
    assert r["minutes"] == "50" and r["faults"] == "" and r["note"] == "a note here"
    with pytest.raises(ValueError):
        R.add(row, log)
    R.add(R.make_row("frus-1961-02-1-reader", "reader", "opus", ops="add:1"), log, replace=True)
    rows = R.read_log(log)
    assert len(rows) == 1 and rows[0]["model"] == "opus" and rows[0]["new"] == "1"
    with open(log, encoding="utf-8") as f:
        assert f.readline().rstrip("\n").split("\t") == R.COLUMNS


def test_make_row_refuses():
    with pytest.raises(ValueError):
        R.make_row("x", "writer", "opus")
    with pytest.raises(ValueError):
        R.make_row("x", "reader", "opus", patches=["p.yaml"], ops="add:1")
    with pytest.raises(ValueError):
        R.make_row("x", "reader", "opus", tokens=-1)


def test_main_add_and_show(tmp_path, capsys):
    log = str(tmp_path / "runs.tsv")
    assert R.main(["--log", log, "add", "--run", "a-reader", "--role", "reader", "--model", "sonnet",
                   "--patch", write_patch(tmp_path), "--tokens", "1000"]) == 0
    assert R.main(["--log", log, "add", "--run", "a-reader", "--role", "reader", "--model", "sonnet"]) == 2
    capsys.readouterr()
    R.main(["--log", log, "show", "--role", "reader", "--prefix", "a-"])
    out = capsys.readouterr().out
    assert "a-reader" in out and "add:2 cite:2" in out


ROWS = [
    {"run": "frus-1961-02-odd-1-reader", "role": "reader", "tokens": "300000", "ops": "add:20 cite:10", "new": "20"},
    {"run": "frus-1961-02-odd-1-audit", "role": "auditor", "tokens": "400000", "faults": "date:2 thread:1"},
    {"run": "frus-1961-02-odd-1-merge", "role": "merger", "tokens": "50000"},
    {"run": "frus-1961-02-even-2-reader", "role": "reader", "tokens": "200000", "ops": "add:25 edit:5", "new": "25"},
    {"run": "frus-1961-02-even-2-auditor", "role": "auditor", "tokens": "150000", "faults": "date:3"},
    {"run": "frus-1961-02-odd-3-reader", "role": "reader", "tokens": "100000", "ops": "add:10", "new": "10"},
    {"run": "job-x", "role": "job", "tokens": "90000"},
]


def test_sum_by_run():
    s = R.summarize(ROWS)
    g = s["frus-1961-02-odd-1"]
    assert g["runs"] == 3 and g["tokens"] == 700000 and g["new"] == 20      # the merger's tokens left out
    assert g["tokens_per_new"] == 35000 and g["reader_ops"] == 30
    assert g["faults_per_100"] == pytest.approx(10.0)
    assert g["faults_per_100_by_kind"] == {"date": pytest.approx(6.6667, rel=1e-3), "thread": pytest.approx(3.3333, rel=1e-3)}
    assert s["frus-1961-02-even-2"]["tokens_per_new"] == 350000 / 25
    assert s["frus-1961-02-odd-3"]["faults_per_100"] == 0
    assert s["job-x"]["tokens_per_new"] is None and s["job-x"]["faults_per_100"] is None


def test_sum_by_depth():
    s = R.summarize(ROWS, depth=4)
    odd, even = s["frus-1961-02-odd"], s["frus-1961-02-even"]
    assert odd["tokens"] == 800000 and odd["new"] == 30 and odd["reader_ops"] == 40
    assert odd["faults_per_100"] == pytest.approx(7.5)
    assert even["tokens_per_new"] == 14000 and even["faults_per_100"] == 10.0
    assert "odd" in R.show_sum(s) and "tokens/new" in R.show_sum(s)
