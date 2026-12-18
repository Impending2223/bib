"""tools/workflow/dupetrial.py STYLE 3: a pair is judged once by its two texts, whichever stage or order it comes in;
a sheet line holds the id, the thread with its `also`, the `when`, the `c` and the start of the note."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
import dupetrial  # noqa: E402

X = {"id": "cal.1961-03-02.testing", "thread": "testing", "also": ["arms"], "when": "Mar. 2", "c": "The Fisk panel\nreports.",
     "n": "FRUS " * 100}
Y = {"id": "cal.1961-03-02.testing-2", "thread": "testing", "when": "Mar. 2", "c": "The Principals meet.", "n": "Bundy."}
Z = {"id": "cal.1961-03-02.testing-2", "thread": "testing", "when": "Mar. 2", "c": "The Principals meet again.", "n": "x"}


def test_line():
    got = dupetrial.line("A", X).split("\t")
    assert got[:5] == ["A", "cal.1961-03-02.testing", "testing+arms", "Mar. 2", "The Fisk panel reports."]
    assert got[5].startswith("source: FRUS") and len(got[5]) == len("source: ") + 300


def test_group_once_by_texts():
    ents = {"x": X, "y": Y, "z": Z}
    rows = [["A-1-reader", "x", "y"], ["A-1-audit", "x", "y"], ["B-1-reader", "y", "x"], ["A-1-audit", "x", "z"],
            ["A-1-audit", "x", "missing"]]
    got = dupetrial.group(rows, lambda r: (ents[r[1]], ents[r[2]]) if r[2] in ents else None)
    assert [len(g[2]) for g in got] == [3, 1]
    assert [r[0] for r in got[0][2]] == ["A-1-reader", "A-1-audit", "B-1-reader"]


def test_choose_takes_raised_and_a_fixed_sample():
    keyed = [("s1", i) for i in range(1, 11)]
    verdict = {("s1", i): "distinct" for i in range(1, 9)}
    verdict[("s1", 9)] = "part"                          # pair 10 has no verdict: judged
    got = dupetrial.choose(keyed, verdict, 3)
    assert [g[1] for g in got[:2]] == [9, 10] and all(g[3] == "raised" for g in got[:2])
    assert len(got) == 5 and all(g[2] == "distinct" and g[3] == "sample" for g in got[2:])
    assert got == dupetrial.choose(keyed, verdict, 3)


def test_block_shows_the_id_and_wraps():
    got = dupetrial.block("A", dict(X, n="FRUS " * 300))
    assert got[0] == "A id: cal.1961-03-02.testing"
    assert got[1] == "A thread: testing+arms" and got[3] == "A line: The Fisk panel reports."
    assert all(len(g) <= dupetrial.WRAP + 20 for g in got) and any(g.startswith("A note (cont.): ") for g in got)


def test_checkscreen_finds_missing_wrong_ids_and_bad_words(tmp_path):
    d = tmp_path / dupetrial.SCREEN
    d.mkdir(parents=True)
    (d / "key-t.tsv").write_text("pair\tlabel\ta_id\tb_id\tscore\tflag\n1\tA-1-audit\tx\ty\t3\t\n2\tA-1-audit\tx\tz\t3\t\n"
                                 "3\tA-1-audit\ty\tz\t3\t\n4\tA-1-audit\tz\tw\t3\t\n")
    (d / "t-1.tsv").write_text("pair\ta_id\tb_id\tverdict\tquote\n1\ty\tx\tdistinct\tok\n2\tx\tq\tsame\tslip\n"
                               "# done PAIR 2\n3\ty\tz\tmaybe\twhy\n")
    got = dupetrial.checkscreen("t", str(tmp_path))
    assert got == ["2\tids x q not the key's (t-1.tsv)", "3\tverdict 'maybe' (t-1.tsv)", "4\tmissing"]


def test_block_shows_links_and_links_names_them():
    a = dict(X, id="a", part_of="s", follows=[{"id": "b"}])
    b = dict(X, id="b", part_of=["s"])
    got = dupetrial.block("A", a)
    assert "A part_of: s" in got and "A follows: b" in got
    assert dupetrial.links(a, b, "a", "b") == "A follows;siblings"
    assert dupetrial.links(dict(X), dict(X), "a", "b") == ""


def test_ownersample_leaves_out_joined_pairs_and_draws_by_question(tmp_path):
    judge = tmp_path / "notes" / "dupes-trial" / "judge"
    judge.mkdir(parents=True)
    rows = [(str(i), "part", "distinct", "two-reported" if i % 3 == 0 else "heard-or-part" if i % 3 == 1 else "told-clause", "w")
            for i in range(1, 121)]
    (judge / "splits.tsv").write_text("jpair\tsonnet\topus\tquestion\twhy\n" + "".join("\t".join(r) + "\n" for r in rows))
    (judge / "links.tsv").write_text("jpair\tlinks\n" + "".join(f"{i}\t{'siblings' if i <= 30 else ''}\n" for i in range(1, 121)))
    got = dupetrial.ownersample(str(tmp_path))
    assert all(int(j) > 30 for _, j, _, _ in got)
    assert [q for q, *_ in got] == ["meeting"] * 40 + ["told"] * 30
    assert sum(1 for q, _, s, _ in got if s == "two-reported") == 20 and sum(1 for q, _, s, _ in got if s == "told-clause") == 30
    assert got == dupetrial.ownersample(str(tmp_path))


def fixture(tmp_path):
    judge = tmp_path / "notes" / "dupes-trial" / "judge"
    judge.mkdir(parents=True)
    say = {"1": ("part", "distinct"), "2": ("unsure", "part"), "3": ("told", "told"), "4": ("same", "same"), "5": ("heard", "heard"),
           "6": ("distinct", "told"), "7": ("part", "part")}
    say.update({str(i): ("distinct", "distinct") for i in range(8, 40)})
    for who, k in (("sonnet", 0), ("opus", 1)):
        (judge / f"{who}-1.tsv").write_text("pair\tverdict\tquote\n" + "".join(f"{j}\t{v[k]}\tq\n" for j, v in say.items()) + "# done PAIR 20\n")
        for n in range(2, 31):
            (judge / f"{who}-{n}.tsv").write_text("pair\tverdict\tquote\n")
    (judge / "splits.tsv").write_text("jpair\tsonnet\topus\tquestion\twhy\n1\tpart\tdistinct\ttwo-reported\tw\n2\tunsure\tpart\tfact\tw\n6\tdistinct\ttold\treport\tw\n")
    (judge / "links.tsv").write_text("jpair\tlinks\n" + "".join(f"{j}\t{'siblings' if j in ('4', '7') else ''}\n" for j in say))
    return tmp_path


def test_routes_send_each_pair_one_way(tmp_path):
    fixture(tmp_path)
    dupetrial.AGREED, old = 3, dupetrial.AGREED
    try:
        r = dupetrial.routes(str(tmp_path))
    finally:
        dupetrial.AGREED = old
    assert r["lookup"] == ["2"] and r["rejudge"] == ["1", "3", "5"]
    assert r["quest"][:2] == ["6", "4"] and len(r["quest"]) == 5 and not {"1", "2", "3", "5", "7"} & set(r["quest"][2:])


def test_final_takes_the_owner_then_links_then_lookup_then_new_judging(tmp_path):
    fixture(tmp_path)
    t = tmp_path / "notes" / "dupes-trial"
    (t / "owner").mkdir()
    (t / "owner" / "answers.tsv").write_text("n\tjpair\tquestion\truling\tnote\nM1\t1\tmeeting\town\t\n")
    (t / "rejudge" / "main-1").mkdir(parents=True)
    (t / "rejudge" / "main-1" / "verdicts.tsv").write_text("pair\tverdict\taccount\tquote\n1\titem\tno\tq\n3\tnames\t\tq\n5\titem\tyes\tq\n")
    dupetrial.AGREED, old = 3, dupetrial.AGREED
    try:
        f = dupetrial.final(str(tmp_path))
    finally:
        dupetrial.AGREED = old
    assert f["1"] == ("no", "owner") and f["3"] == ("no", "new judging") and f["5"] == ("dup", "new judging")
    assert f["2"] == ("open", "FRUS lookup") and f["7"] == ("no", "joined by a field") and f["6"] == ("open", "owner, waiting")


def test_fold_counts_one_entry_split_out_of_a_sitting_once():
    assert dupetrial.fold([("r", "m1"), ("r", "m2"), ("m3", "r"), ("x", "y")]) == 2
    assert dupetrial.fold([]) == 0


def test_armpairs_lists_one_arms_audited_pairs_judged_dup_or_open(tmp_path, monkeypatch):
    s = tmp_path / dupetrial.SCREEN
    s.mkdir(parents=True)
    (s / "key-s1.tsv").write_text("pair\tlabel\ta_id\tb_id\n1\tA-1-audit\ta\tb\n1\tB-1-audit\ta\tb\n2\tA-1-reader\tc\td\n"
                                  "3\tA-3-audit\te\tf\n4\tA-5-audit\tg\th\n")
    (s / "key-s2.tsv").write_text("pair\tlabel\ta_id\tb_id\n")
    (s / "key-judge.tsv").write_text("jpair\tbatch\tscreen_pair\tdrawn\n10\ts1\t1\traised\n11\ts1\t2\traised\n"
                                     "12\ts1\t3\traised\n13\ts1\t4\tsample\n")
    monkeypatch.setattr(dupetrial, "final", lambda root=".": {"10": ("dup", "owner"), "11": ("dup", "owner"),
                                                              "12": ("no", "first judges"), "13": ("dup", "owner")})
    assert dupetrial.armpairs("A-", str(tmp_path)) == [("A-1-audit", "a", "b", "dup", "owner", "10")]
