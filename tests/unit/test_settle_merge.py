"""tools/settle_merge.py: a register of witnesses joined keeps every row whole."""
import os
import subprocess
import sys

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import settle_merge as S

TAIL = "  made: contemporaneous\n  form: original\n  open: not held\n  read: false\n"


def row(i, what, tail=TAIL):
    return f"- id: x.{i}\n  what: {what}\n  kind: other\n{tail}"


def joined(tmp_path, base, ours, theirs):
    for n, s in (("b", base), ("o", ours), ("t", theirs)):
        (tmp_path / n).write_text(s, encoding="utf-8")
    m = subprocess.run(["git", "merge-file", "-p", "o", "b", "t"], cwd=tmp_path, capture_output=True, text=True).stdout
    return m, S.rows_whole(S.both("sources/witnesses/1961.yaml", m), base, ours, theirs)


def test_rows_alike_in_their_last_lines_stay_whole(tmp_path):
    head = "# the register\n"
    base = head + row("a", "A") + row("z", "Z")
    ours = head + row("a", "A") + row("m", "M") + row("n", "N") + row("z", "Z")
    theirs = head + row("a", "A") + row("k", "K") + row("z", "Z")
    m, got = joined(tmp_path, base, ours, theirs)
    assert "<<<<<<<" in m
    d = {r["id"]: r for r in yaml.safe_load(got)}
    assert set(d) == {"x.a", "x.k", "x.m", "x.n", "x.z"}
    assert all(len(r) == 7 and r["read"] is False for r in d.values())
    assert got.startswith(head)


def test_a_row_both_changed_takes_each_sides_change():
    base = row("a", "A") + row("b", "B")
    ours = row("a", "A, corrected") + row("b", "B")
    theirs = row("a", "A").replace("read: false", "read: true") + "  agent: Rusk\n"
    d = {r["id"]: r for r in yaml.safe_load(S.rows_whole(ours, base, ours, theirs + row("b", "B")))}
    assert (d["x.a"]["what"], d["x.a"]["read"], d["x.a"]["agent"]) == ("A, corrected", True, "Rusk")


def test_a_row_one_side_took_away_stays_away():
    base = row("a", "A") + row("b", "B")
    assert "x.b" not in S.rows_whole(row("a", "A"), base, row("a", "A"), base)


def test_a_row_whose_id_is_not_first_is_a_row(tmp_path):
    odd = "- where: Beijing\n  made: contemporaneous\n  open: not held\n  read: false\n  id: x.odd\n  what: O\n"
    base = row("a", "A") + odd
    m, got = joined(tmp_path, base, row("a", "A") + row("m", "M") + odd, row("a", "A") + row("k", "K") + odd)
    assert {r["id"]: r.get("what") for r in yaml.safe_load(got)} == {"x.a": "A", "x.m": "M", "x.k": "K", "x.odd": "O"}


def test_a_join_that_would_move_mains_ids_is_seen(tmp_path, monkeypatch):
    import subprocess
    monkeypatch.chdir(tmp_path)

    def g(*a):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *a], check=True, capture_output=True)
    g("init", "-q", "-b", "trunk")
    g("commit", "-q", "--allow-empty", "-m", "base")
    g("branch", "session")
    g("commit", "-q", "--allow-empty", "-m", "published")
    g("branch", "main")
    g("checkout", "-q", "session")
    g("commit", "-q", "--allow-empty", "-m", "read")
    assert S.wrong_side("session", "main", "main")
    assert not S.wrong_side("main", "session", "main")
    assert not S.wrong_side("session", "trunk", "nowhere")
