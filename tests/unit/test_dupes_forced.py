"""dupes.py STYLE 8 and patchcheck.py STYLE 17 (the duplicate trials, Dec. 16, 2026): `./bib dupes ID` writes the id to
a run log; where the worktree holds the mark `inbox/.require-dupes`, patch-check refuses an `add` the log lacks. On the
fixture (April 1961), with the log and the mark in a temporary folder."""
from bib import dupes, patchcheck, store

ADD = ("  - add:\n      section: '196104'\n      entry: {id: cal.1961-04-29.fx, when: Apr. 29, date: '1961-04-29', "
       "thread: cuba-bay-of-pigs, c: An event., n: A note.}\n")
FORCED = "add cal.1961-04-29.fx: `./bib dupes cal.1961-04-29.fx` not run on it"


def paths(tmp_path, monkeypatch, mark):
    log = tmp_path / "dupes-runs.tsv"
    flag = tmp_path / ".require-dupes"
    if mark:
        flag.write_text("")
    monkeypatch.setattr(dupes, "RUNLOG", str(log))       # absolute: os.path.join(ROOT, it) is it
    monkeypatch.setattr(dupes, "FORCE_MARK", str(flag))
    return log


def forced_errors(tmp_path):
    series = store.Series()
    p = tmp_path / "2026-12-16-fx.yaml"
    p.write_text("patch: fx-forced\nby: tests\nops:\n" + ADD, encoding="utf-8")
    errors, _ = patchcheck.check(series, str(p))
    return [x for x in errors if "not run on it" in x]


def test_id_alone_is_logged_patch_is_not(tmp_path, monkeypatch):
    log = paths(tmp_path, monkeypatch, mark=False)
    series = store.Series()
    eid = "cal.1961-04-30.cuba-bay-of-pigs"
    dupes.report(series, [eid])
    assert dupes.logged_ids() == {eid}
    p = tmp_path / "2026-12-16-fx.yaml"
    p.write_text("patch: fx\nby: tests\nops:\n" + ADD, encoding="utf-8")
    dupes.report(series, [str(p)])                        # a whole patch at once: not logged
    assert dupes.logged_ids() == {eid}
    assert log.read_text().count("\n") == 1


def test_no_mark_no_error(tmp_path, monkeypatch):
    paths(tmp_path, monkeypatch, mark=False)
    assert forced_errors(tmp_path) == []


def test_mark_and_no_run_is_an_error(tmp_path, monkeypatch):
    paths(tmp_path, monkeypatch, mark=True)
    errs = forced_errors(tmp_path)
    assert len(errs) == 1 and errs[0].startswith(FORCED)


def test_mark_and_a_run_passes(tmp_path, monkeypatch):
    log = paths(tmp_path, monkeypatch, mark=True)
    log.write_text("2026-12-16T18:00:00\tcal.1961-04-29.fx\t1961-04-29\t3\n")
    assert forced_errors(tmp_path) == []


def test_mark_naming_other_patches_holds_only_those(tmp_path, monkeypatch):
    paths(tmp_path, monkeypatch, mark=True)
    (tmp_path / ".require-dupes").write_text("2026-12-17-frus-1961-03-3\n")
    assert forced_errors(tmp_path) == []
    (tmp_path / ".require-dupes").write_text("2026-12-17-frus-1961-03-3\n2026-12-16-fx\n")
    assert len(forced_errors(tmp_path)) == 1
