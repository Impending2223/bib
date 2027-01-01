"""sheets.py and check.run's sharing out: the check's output the same made afresh, kept, after a change, in one process or
several, by two runs at once; a sheet reads nothing of the calendar's other files; what is kept is dropped when anything
it may depend on changes. And ids.py: the ids as the whole series has them."""
import os
import pickle
import subprocess
import sys

import pytest

from conftest import FIXTURE, REPO, bib, fixture_copy
from bib import check, ids, runstate, sheets, store


def kept(root):
    d = os.path.join(root, ".cache", "check")
    return {f: os.stat(os.path.join(d, f)).st_mtime_ns for f in os.listdir(d)}


def edit(root, rel, old, new):
    p = os.path.join(root, rel)
    text = open(p, encoding="utf-8").read()
    assert old in text
    with open(p, "w", encoding="utf-8") as f:
        f.write(text.replace(old, new, 1))


def an_entry(root, rel):
    """(id, the line of its `c`) of a file's first entry with a plain quoted `c`."""
    text = open(os.path.join(root, rel), encoding="utf-8").read()
    for part in text.split("  - id: ")[1:]:
        for line in part.split("\n"):
            if line.startswith("    c: '"):
                return part.split("\n")[0], line
    raise AssertionError(rel)


def months(root):
    return sorted(f"lists/cal/{f}" for f in os.listdir(os.path.join(root, "lists", "cal")) if f[:2] == "19")


def test_the_same_output_kept_or_not_and_after_a_change(tmp_path):
    root = fixture_copy(tmp_path / "f")
    first = bib(root, "check")
    made = kept(root)
    assert len(made) > 4
    assert bib(root, "check") == first and kept(root) == made            # nothing made again
    one, other = months(root)[:2]
    eid, line = an_entry(root, one)
    edit(root, one, line, line.replace("c: '", "c: 'A Telegram From Moscow, Embtel 12: Senator Quibblefluster asks. ", 1))
    changed = bib(root, "check")
    assert changed != first and [x for x in changed.split("\n") if f"  {eid}: " in x and x.endswith("[doc-number]")] and "Quibblefluster" in changed
    now = kept(root)
    name = "cal." + os.path.basename(other)
    assert now[name + ".text.pickle"] == made[name + ".text.pickle"]      # the other month's kept
    name = "cal." + os.path.basename(one)
    assert now[name + ".text.pickle"] != made[name + ".text.pickle"]
    again = fixture_copy(tmp_path / "g")                                   # the same change, nothing kept
    edit(again, one, line, line.replace("c: '", "c: 'A Telegram From Moscow, Embtel 12: Senator Quibblefluster asks. ", 1))
    assert bib(again, "check", env={"BIB_JOBS": "1"}) == changed


def test_the_checks_of_a_line_s_words_kept_with_its_sheet(tmp_path):
    """[doc-number] is read into the sheet, [told-apart] each time: both the same made afresh and kept, and silenced by
    their tags."""
    root = fixture_copy(tmp_path / "f")
    one = months(root)[0]
    eid, line = an_entry(root, one)
    edit(root, one, line, line.replace("c: '", "c: 'The embassy sends Embtel 12. The risks are told apart. ", 1))
    new = bib(root, "check")
    for rule in ("doc-number", "told-apart"):
        assert [x for x in new.split("\n") if f"  {eid}: " in x and x.endswith(f"[{rule}]")], rule
    made = kept(root)
    assert bib(root, "check") == new and kept(root) == made


def rules_of(series, name):
    (_, _, fn), = [x for x in check.steps(series) if x[0] == name]
    return fn(None)


def test_the_steps_of_the_congress_tables(series, monkeypatch):
    """The checks added on the queue's branch are steps, in their old place: after the world's oil, before the prices."""
    from bib import boxscores, religion, scores
    names = [n for n, _, _ in check.steps(series)]
    at = names.index("oilworld")
    assert names[at:at + 7] == ["oilworld", "plaintable", "congress-tag", "religion", "scores", "boxscore", "oil"]
    for name, mod in (("religion", religion), ("scores", scores), ("boxscore", boxscores)):
        monkeypatch.setattr(mod, "problems", lambda s: [("there", "wrong")])
        assert rules_of(series, name) == [(check.ERROR, "there", name, "wrong")]
    a, b = [e for _, e in series.lists["cal"].entries() if e.get("date")][:2]
    for e in (a, b):
        e["tags"] = store.as_list(e.get("tags")) + ["congress:99"]
    (lvl, where, rule, msg), = [p for p in rules_of(series, "congress-tag") if "congress:99" in p[3]]
    assert (lvl, where, rule) == (check.ERROR, b["id"], "congress-tag")
    assert msg == (f"tagged congress:99, as {a['id']} is: the tag prints that Congress's whole roster at the entry, so "
                   "one entry has it")


def test_a_thread_that_inherits(series):
    lst = series.lists["cal"]
    used = {t for _, e in lst.entries() if e.get("thread") for t in lst.thread_line(e["thread"])}
    threads = lst.threads()
    bare = next(t for t in threads if t not in used and not threads[t].get("see")
                and not any(t in store.as_list(e.get("also")) for _, e in lst.entries()))
    where = f"cal.thread.{bare}"

    def said():
        return [(lvl, rule, msg) for lvl, at, rule, msg in check.thread_problems(lst) if at == where]
    assert (check.WARN, "thread-empty", "thread has no entries") in said()
    threads[bare]["inherits"] = [next(t for t in threads if t in used and bare not in lst.thread_line(t))]
    assert said() == []
    threads[bare]["inherits"] = ["no-such-thread"]
    assert said() == [(check.ERROR, "general", "inherits: 'no-such-thread' is not another thread")]


def test_a_file_that_will_not_read_is_made_again(tmp_path):
    root = fixture_copy(tmp_path / "f")
    first = bib(root, "check")
    d = os.path.join(root, ".cache", "check")
    for i, f in enumerate(sorted(os.listdir(d))):
        p = os.path.join(d, f)
        data = open(p, "rb").read()
        with open(p, "wb") as out:                 # cut short; empty; another key; the right key and rubbish
            out.write([data[:-7], b"", b"0" * 40 + data[40:], data[:40] + b"rubbish"][i % 4])
    assert bib(root, "check") == first


def test_two_runs_at_once(tmp_path):
    root = fixture_copy(tmp_path / "f")
    env = dict(os.environ, BIB_ROOT=root, PYTHONDONTWRITEBYTECODE="1")
    ps = [subprocess.Popen([os.path.join(REPO, "bib"), "check"], cwd=root, env=env, stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL) for _ in range(3)]
    outs = {p.communicate()[0] for p in ps}
    assert len(outs) == 1
    assert not [f for f in os.listdir(os.path.join(root, ".cache", "check")) if f.endswith(".tmp")]
    assert outs == {subprocess.run([os.path.join(REPO, "bib"), "check"], cwd=root, env=env, capture_output=True).stdout}


@pytest.fixture
def series():
    from bib import lives
    was = lives.KEPT
    yield store.Series()
    lives.KEPT = was


def test_a_sheet_reads_no_other_file_of_the_calendar(series):
    """STYLE 1: each sheet made with the calendar whole, and with every other dated file empty, is the same."""
    w = check.Work(series, None, None)
    dated = [(lst, sec) for lst, sec in w.files if sheets.dated(lst, sec)]
    assert len(dated) >= 2

    def make(work):
        return [pickle.loads(pickle.dumps((sheets.text_sheet(work.series, work.linker, lst, sec),
                                           sheets.vis_sheet(work.series, lst, sec)))) for lst, sec in dated]
    whole = make(w)
    held = [sec.entries for _, sec in dated]
    alone = []
    for i, (lst, sec) in enumerate(dated):
        for j, (_, other) in enumerate(dated):
            other.entries = held[j] if j == i else []
        series.invalidate()
        one = check.Work(series, None, None)
        alone.append((sheets.text_sheet(series, one.linker, lst, sec), sheets.vis_sheet(series, lst, sec)))
    assert alone == whole


READINGS = tuple(f"notes/{d}/a.md" for d in ("aapd-reading", "ddf-reading", "frus-reading", "reread-trial", "places", "names"))


def test_the_key(tmp_path, monkeypatch):
    """STYLE 1: what changes the context and what does not; no context, nothing kept."""
    root = tmp_path / "r"
    for rel in ("lists/cal/a.yaml", "works/a.yaml", "sources/x.yaml", "rules/a.md", "inbox/merged/p.yaml", "inbox/p.yaml",
                "inbox/witnesses/w.yaml", "notes/a.md", "notes/book-checks/b.md", "work/queue.md", *READINGS):
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text("a\n")
    git = ["git", "-C", str(root), "-c", "user.email=t@t", "-c", "user.name=t"]
    aside = ("lists/cal/a.yaml", "rules/a.md", "inbox/merged/p.yaml", "inbox/p.yaml", "notes/book-checks/b.md", "work/queue.md", *READINGS)
    inside = ("works/a.yaml", "sources/x.yaml", "inbox/witnesses/w.yaml", "notes/a.md")

    def holds():
        for rel in aside + inside:
            before = runstate.context(str(root))
            assert before == runstate.context(str(root))
            (root / rel).write_text("b\n")
            assert (runstate.context(str(root)) == before) is (rel in aside), rel
            (root / rel).write_text("a\n")
            assert runstate.context(str(root)) == before
    holds()                                                               # outside git
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(git + ["add", "."], check=True)
    subprocess.run(git + ["commit", "-qm", "t"], check=True)
    holds()
    before = runstate.context(str(root))
    for rel, same in (("work/queue.md", True), ("works/a.yaml", False)):   # committed, the same
        (root / rel).write_text("c\n")
        subprocess.run(git + ["commit", "-qam", "t"], check=True)
        assert (runstate.context(str(root)) == before) is same
    assert sheets.surroundings(None, None) is None
    (tmp_path / "linked").mkdir()
    (tmp_path / "linked" / "sources").symlink_to(root / "sources")
    assert runstate.context(str(tmp_path / "linked")) is None              # a tree whose directories are elsewhere


def test_the_persons_kept(series, tmp_path, monkeypatch):
    from bib import lives, nametags
    monkeypatch.setattr(sheets, "folder", lambda: str(tmp_path))
    monkeypatch.setattr(lives, "_CACHE", {})
    monkeypatch.setattr(lives, "KEPT", sheets.People("a" * 40))
    index, names = nametags.table(series)
    ev = lives.everyone(series)
    monkeypatch.setattr(lives, "_CACHE", {})
    monkeypatch.setattr(lives, "people", None)                            # not made again
    got, gn = nametags.table(series)
    assert (got, gn, got.words) == (index, names, index.words) and lives.everyone(series) == ev
    monkeypatch.setattr(lives, "_CACHE", {})
    monkeypatch.setattr(lives, "KEPT", sheets.People("b" * 40))           # other surroundings: made again
    with pytest.raises(TypeError):
        lives.everyone(series)


# ---------------------------------------------------------------- ids.py

def test_the_ids(tmp_path, monkeypatch):
    root = fixture_copy(tmp_path / "f")
    monkeypatch.setattr(store, "ROOT", root)
    want = set(store.Series(root).index())
    for _ in range(2):
        got = ids.Ids()
        assert got._ids == want
    one = months(root)[0]
    eid, _ = an_entry(root, one)
    edit(root, one, f"  - id: {eid}\n", f"  - id: {eid}-new\n    aliases: [cal.1900-01-01.old]\n")
    got = ids.Ids()
    assert got.get(eid + "-new") and got.get("cal.1900-01-01.old") and not got.get(eid)
    with open(os.path.join(root, ".cache", "ids.pickle"), "wb") as f:
        f.write(b"rubbish")
    assert ids.Ids()._ids == got._ids


def test_new_id_and_the_ledger_ask_only_the_ids(tmp_path):
    root = fixture_copy(tmp_path / "f")
    eid, _ = an_entry(root, months(root)[0])
    _, date, *slug = eid.split(".")
    assert bib(root, "new-id", "cal", date, *slug).split("\n")[0].startswith(eid + "-")
    assert f"{eid} is in the tree" in bib(root, "ledger", "add", date, "t", eid, "words", "p")
    new = bib(root, "new-id", "cal", "1961-04-30", "no-such-thread").split("\n")[0]
    assert f"claimed {new}" in bib(root, "ledger", "add", "1961-04-30", "no-such-thread", new, "words", "p")
    assert bib(root, "new-id", "cal", "1961-04-30", "no-such-thread").split("\n")[0] == new + "-2"
