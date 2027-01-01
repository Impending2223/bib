"""tools/claims/tie_untied.py (the owner, Dec. 31, 2026): a source tied to no sentence, tied from the entry's history."""
import os
import subprocess
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "tools", "claims")))
import tie_untied as T  # noqa: E402

OLD = "Zhou Enlai flies from Shanghai to Peking in the morning."
NEW = "Peng Zhen and He Long meet him at the western airport."
THIRD = "He signs the trade agreement with Mali in the evening."


def entry(c, n, rows):
    return {"id": "cal.x", "c": c, "n": n, "src": {"c": "0", "rows": rows}}


def how(e, *vs):
    return [(t[1].split(":")[0], t[2]) for t in T.tie(e, [("abc", x, y) for x, y in zip((None, *vs), vs)])]


def test_the_part_the_line_had_when_the_source_came():
    a = {"c": OLD, "n": "[[w.a]], 5 (Zhou lands in Peking)."}
    e = entry(f"{OLD}{{1}} {NEW}{{2}}", "[[w.a]], 5 (Zhou lands in Peking); [[w.b]], 7.", ["w.a 5: ?", "w.b 7: 2"])
    assert how(e, a) == [("history", ["1"])]


def test_the_whole_line_of_that_time_where_the_cite_limits_nothing():
    a = {"c": f"{OLD} {NEW}", "n": "[[w.a]], 5 (Mar. 1, 1964, morning)."}
    e = entry(f"{OLD}{{1}} {NEW}{{2}} {THIRD}{{3}}", "[[w.a]], 5 (Mar. 1, 1964, morning); [[w.b]], 7.", ["w.a 5: ?", "w.b 7: 3"])
    assert how(e, a) == [("history", ["1", "2"])]


def test_a_cite_whose_words_name_only_a_later_part_is_not_tied_to_the_first():
    n = "[[w.a]], 5 (the trade agreement with Mali signed)"
    e = entry(f"{OLD}{{1}} {THIRD}{{2}}", f"{n}; [[w.b]], 7.", ["w.a 5: ?", "w.b 7: 2"])
    assert how(e, {"c": OLD, "n": n + "."}) == [("words", ["2"])]


def test_words_shared_with_no_part_are_a_readers():
    n = "[[w.a]], 5 (Kosygin on Berlin)"
    e = entry(f"{OLD}{{1}} {THIRD}{{2}}", f"{n}; [[w.b]], 7.", ["w.a 5: ?", "w.b 7: 2"])
    assert how(e, {"c": OLD, "n": n + "."}) == [("reader", ["1"])]


def test_what_a_source_does_not_give_ties_nothing_and_every_piece_must_find_its_part():
    old = {"c": f"{OLD} {NEW}", "n": "x"}
    for words, want in (("Peng Zhen and He Long at the airport; not the flight from Shanghai to Peking", ("history", ["2"])),
                        ("Peng Zhen and He Long at the airport; Zhou tired", ("reader", ["2"])),
                        ("Mar. 1, 1964; not the flight from Shanghai to Peking in the morning", ("history", ["2"]))):
        n = f"[[w.a]], 5 ({words})"
        e = entry(f"{OLD}{{1}} {NEW}{{2}} {THIRD}{{3}}", f"{n}; [[w.b]], 7.", ["w.a 5: ?", "w.b 7: 3"])
        assert how(e, dict(old, n=n + ".")) == [want], words


def test_place_and_idle():
    P = {"1": OLD, "2": NEW, "3": THIRD}
    assert T.place("Peng Zhen at the airport", P)[0] == "2"
    assert T.place("Zhou Enlai", {"1": OLD, "2": "Zhou Enlai speaks."}) is None
    assert T.place('"trade agreement"', P)[0] == "3"
    assert all(map(T.idle, ("Oct. 1, 1964", "1月下旬", "the chronology", "doc. 13, the editors", "《在煤炭工作座谈会上的谈话》", "printed from the Center's document")))
    assert not any(map(T.idle, ("the veto", "49–45", "Deng attends", "Oct. 1, 1964: Deng there")))


def test_the_history_is_read_from_git(tmp_path):
    g = lambda *a: subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=x", "-c", "user.email=x@x", *a], check=True, capture_output=True)  # noqa: E731
    g("init", "-q")
    (tmp_path / "lists" / "cal").mkdir(parents=True)
    for f, c in (("196401", OLD), ("196401", f"{OLD} {NEW}"), ("196402", f"{OLD} {NEW}")):
        for old in (tmp_path / "lists" / "cal").iterdir():
            old.unlink()
        (tmp_path / "lists" / "cal" / f"{f}.yaml").write_text(f"entries:\n  - id: cal.y\n    c: Another.\n  - id: cal.x\n    c: {c}\n")
        g("add", "-A")
        g("commit", "-qm", "x")
    v = T.versions(str(tmp_path), {"cal.x"})["cal.x"]
    assert [(x and x["c"], y["c"]) for _, x, y in v] == [(None, OLD), (OLD, f"{OLD} {NEW}")]
