"""patchcheck.py STYLE 16 (Nov. 28, 2026): the speed, and what it keeps the same.

- The claim maps and the witnesses held on the entries a dry run changes (patchcheck.Before): the findings it adds
  are those the whole series, before and after, gives; an entry elsewhere sharing an id, or one of the same section
  left as it was, cancels as it did; a change to the sections themselves or to the cards holds every section.
- The bases found in the history (tools/bib/basefind.py): the same answer as the search they replace
  (merge._find_base_slow) for every version of every entry of a small history of the test's own, kept between runs
  (.cache/base), a new commit walked when met, a damaged file read afresh."""
import copy
import os
import subprocess

import pytest

from bib import basefind, claims, merge, patchcheck, store, witnesses


# ---------------------------------------------------------------- the claim maps and witnesses, by sections

def full(series):
    return ({(i, m) for i, m in claims.problems(series)[0]}, set(witnesses.problems(series)[0]))


def by_views(held, series):
    was, now = held.views(series)
    return ({(i, m) for i, m in claims.problems(now)[0]} - {(i, m) for i, m in claims.problems(was)[0]},
            set(witnesses.problems(now)[0]) - set(witnesses.problems(was)[0]))


def cal_sections(series):
    return [s for s in series.lists["cal"].walk() if s.entries and not s.entries[0]["id"].startswith("cal.thread.")]


def both(change):
    """(the whole series' findings after minus before, the views' findings) for a change made to a fresh series."""
    series = store.Series()
    c0, w0 = full(series)
    held = patchcheck.Before(series)
    change(series)
    c1, w1 = full(series)
    return (c1 - c0, w1 - w0), by_views(held, series)


def test_no_change_no_findings():
    want, got = both(lambda s: None)
    assert want == got == (set(), set())


def test_a_bad_row_and_a_via_to_nothing():
    def change(s):
        e = cal_sections(s)[0].entries[3]
        e["src"] = {"c": claims.chash(e.get("c")), "rows": ["not a row", "via x.1961-04-01.no-such-witness: A"]}
    want, got = both(change)
    assert want == got and want[0] and want[1]


def test_a_finding_the_change_takes_away_is_none():
    def change(s):
        for sec in cal_sections(s):
            for e in sec.entries:
                e.pop("src", None)
    want, got = both(change)
    assert want == got == (set(), set())


def test_an_entry_elsewhere_with_the_same_id_cancels():
    # the fixture's August has an entry with a via finding; a copy of it put in April: no new finding (the tree
    # had it), as the whole series says; without the August entry in the views it would be reported
    def change(s):
        secs = cal_sections(s)
        bad = {i for i, _ in witnesses.problems(s)[0]}
        aug = next(sec for sec in secs if any(e["id"] in bad for e in sec.entries) and sec is not secs[0])
        e = next(e for e in aug.entries if e["id"] in bad)
        secs[0].entries.append(copy.deepcopy(e))
    want, got = both(change)
    assert want == got == (set(), set())


def test_an_entry_in_the_same_section_with_the_same_id_cancels():
    def change(s):
        bad = {i for i, _ in witnesses.problems(s)[0]}
        sec = next(sec for sec in cal_sections(s) if any(e["id"] in bad for e in sec.entries))
        e = next(e for e in sec.entries if e["id"] in bad)
        sec.entries.insert(0, copy.deepcopy(e))
        sec.entries[-1]["c"] = sec.entries[-1].get("c", "") + " Changed."
    want, got = both(change)
    assert want == got and not want[1]


def test_an_entry_deleted_and_one_moved():
    def change(s):
        a, b = cal_sections(s)[:2]
        a.entries.pop(0)
        b.entries.append(a.entries.pop(0))
        a.entries[0]["src"] = {"c": "x", "rows": ["?"]}
    want, got = both(change)
    assert want == got


def test_a_change_of_sections_holds_every_section():
    def change(s):
        secs = cal_sections(s)
        secs[0].entries[0]["src"] = {"c": "x", "rows": ["not a row"]}
        s.lists["cal"].sections.append(store.Section({"id": "x", "title": "X"}, s.lists["cal"]))
    series = store.Series()
    held = patchcheck.Before(series)
    change(series)
    was, now = held.views(series)
    assert sum(len(x.entries) for x in now.lists["cal"].walk()) == sum(len(x.entries) for x in series.lists["cal"].walk())
    want, got = both(change)
    assert want == got and want[0]


def test_a_card_gone_holds_every_section_against_the_cards_there_were():
    def change(s):
        for cid in list(s.works.cards)[::2]:
            s.works.cards.pop(cid)
    want, got = both(change)
    assert want == got and (want[0] or want[1])


# ---------------------------------------------------------------- the bases, in a history of the test's own

def git(root, *args):
    subprocess.run(["git", "-c", "init.defaultBranch=main", "-c", "commit.gpgsign=false", "-c", "user.name=t",
                    "-c", "user.email=t@t", *args], cwd=root, check=True, capture_output=True)


def entry(eid, c, n="A note.", tags=None):
    e = {"id": eid, "when": "Apr. 1", "date": "1961-04-01", "thread": "cuba", "c": c, "n": n}
    if tags:
        e["tags"] = tags
    return e


def write(root, fn, entries, raw=None):
    path = os.path.join(root, "lists", "cal", fn)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if raw is not None:
        open(path, "w", encoding="utf-8").write(raw)
    else:
        store.dump_yaml({"list": "cal", "section": fn[:-5], "entries": entries}, path)


def rev_of(e):
    return store.rev(store.normalize_entry(copy.deepcopy(e)))


QUOTED_ALONE = "list: cal\nsection: '196106'\nentries:\n- id: 'cal.1961-04-01.cuba'\n  c: Quoted alone.\n  n: A note.\n"
QUOTED_NEAR = ("list: cal\nsection: '196107'\nentries:\n- id: calX1961-04-01.cuba\n  c: A near id.\n"
               "- id: 'cal.1961-04-01.cuba'\n  c: Quoted near.\n  n: A note.\n")


@pytest.fixture
def history(tmp_path):
    """A repository of six commits: an entry changed twice and moved to another file; one written by hand with its id
    quoted (no line the search's pattern matches: never found); one quoted in a file with an id the pattern's dot
    also matches (found, as git grep finds the file); and every version each commit held."""
    root = str(tmp_path)
    git(root, "init", "-q")
    pairs = []
    A, B = "cal.1961-04-01.cuba", "cal.1961-04-01.cuba-2"
    steps = [
        {"196104.yaml": [entry(A, "One."), entry(B, "Two.")]},
        {"196104.yaml": [entry(A, "One, again."), entry(B, "Two.")]},
        {"196104.yaml": [entry(B, "Two, again.")], "196105.yaml": [entry(A, "One, moved.", tags=["polity:us"])]},
        {"196105.yaml": [entry(A, "One, moved."), entry(B, "Two, in May.")]},
        {"196106.yaml": QUOTED_ALONE},
        {"196107.yaml": QUOTED_NEAR},
    ]
    for files in steps:
        for fn, es in files.items():
            if isinstance(es, str):
                write(root, fn, None, raw=es)
                es = store.yaml.load(es, Loader=store._Loader)["entries"]
            else:
                write(root, fn, es)
            pairs += [(e["id"], rev_of(e)) for e in es]
        git(root, "add", "-A")
        git(root, "commit", "-q", "-m", "step")
    basefind.clear()
    yield root, pairs + [(A, "00000000"), (B, "ffffffff"), ("cal.1961-04-01.nothing", "00000000")]
    basefind.clear()


class _None:
    def get(self, eid):
        return None


def slow(root, eid, rev, monkeypatch):
    monkeypatch.setattr(merge, "git", lambda *a, cwd=root: subprocess.run(["git", *a], cwd=root, capture_output=True, text=True))
    return merge._find_base_slow(_None(), eid, rev)


def test_the_same_answer_as_the_old_search(history, monkeypatch):
    root, pairs = history
    found = {}
    for eid, rev in pairs:
        want = slow(root, eid, rev, monkeypatch)
        got = basefind.history_base(eid, rev, root)
        assert got == want and (want is None or list(got) == list(want)), (eid, rev)
        found[(eid, rev)] = got
    cs = {e["c"] for e in found.values() if e}
    assert {"One.", "One, again.", "One, moved.", "Two, in May.", "Quoted near."} <= cs
    assert "Quoted alone." not in cs and "A near id." not in cs


def test_prefetch_gives_what_one_at_a_time_gives(history, monkeypatch):
    root, pairs = history
    basefind.prefetch(pairs, root)
    got = {p: basefind.history_base(*p, root) for p in pairs}
    basefind.clear()
    for p in pairs:
        assert basefind.history_base(*p, root) == got[p] == slow(root, *p, monkeypatch)


def test_kept_between_runs_and_a_fresh_copy_each_call(history, monkeypatch):
    root, pairs = history
    eid, rev = pairs[0]
    a = basefind.history_base(eid, rev, root)
    c = a["c"]
    a["c"] = "changed by a caller"
    assert basefind.history_base(eid, rev, root)["c"] == c
    assert os.listdir(os.path.join(root, ".cache", "base"))
    basefind.clear()
    monkeypatch.setattr(basefind, "_scan", lambda *a: pytest.fail("a blob read: not kept"))
    assert basefind.history_base(eid, rev, root)["c"] == c     # read from .cache/base


def test_a_new_commit_is_walked(history, monkeypatch):
    root, pairs = history
    eid = "cal.1961-04-01.cuba-2"
    new = entry(eid, "Two, a third time.")
    rev = store.rev(store.normalize_entry(copy.deepcopy(new)))
    assert basefind.history_base(eid, rev, root) is None   # walked, and kept: not there
    write(root, "196104.yaml", [new])
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "later")
    write(root, "196104.yaml", [entry(eid, "Two, a fourth time.")])
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "later still")
    basefind.clear()
    got = basefind.history_base(eid, rev, root)
    assert got is not None and got == slow(root, eid, rev, monkeypatch) and got["c"] == "Two, a third time."


def test_a_damaged_file_is_read_afresh(history, monkeypatch):
    root, pairs = history
    eid, rev = pairs[1]
    want = basefind.history_base(eid, rev, root)
    for fn in os.listdir(os.path.join(root, ".cache", "base")):
        open(os.path.join(root, ".cache", "base", fn), "wb").write(b"not a pickle")
    basefind.clear()
    assert basefind.history_base(eid, rev, root) == want == slow(root, eid, rev, monkeypatch)


def test_an_id_the_pattern_reads_otherwise_takes_the_old_search(history, monkeypatch):
    root, _ = history
    called = []
    monkeypatch.setattr(basefind, "_slow", lambda e, r, root: called.append(e))
    basefind.history_base("cal.1961-04-01.a..b", "00000000", root)
    basefind.history_base("cal.1961-04-01.a*b", "00000000", root)
    assert called == ["cal.1961-04-01.a..b", "cal.1961-04-01.a*b"]


def test_find_base_from_the_tree_first(monkeypatch):
    series = store.Series()
    lst = series.lists["cal"]
    e = next(e for _, e in lst.entries() if not e["id"].startswith("cal.thread."))
    monkeypatch.setattr(basefind, "history_base", lambda *a: pytest.fail("the tree holds it"))
    assert merge.find_base(series, e["id"], store.rev(e)) is e
