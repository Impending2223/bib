"""runstate.py: runs that survive an interruption. The fingerprint (any input changed, another; build/ and .cache/ not
inputs); the record of a build's stages (taken up on the same inputs, dropped on others or when a page it wrote is
gone); the lock; ./bib prcheck (the steps passed skipped, the run starting at the first not passed). And the proof:
a build of the fixture killed (SIGKILL) and resumed writes the same files, byte for byte, as one run whole (the
golden, tests/golden/expected/build-files.txt)."""
import argparse
import hashlib
import os
import shutil
import signal
import subprocess
import sys

import pytest

from conftest import EXPECTED, REPO, fixture_copy, normalize
from bib import cli, runstate


# ---------------------------------------------------------------- the fingerprint (STYLE 1)

def test_fingerprint_of_a_tree_outside_git(tmp_path):
    root = tmp_path / "t"
    (root / "lists").mkdir(parents=True)
    (root / "lists" / "a.yaml").write_text("- id: a\n")
    fp = runstate.fingerprint(str(root))
    assert runstate.fingerprint(str(root)) == fp                       # the same files, the same
    for d in ("build", ".cache", "__pycache__"):                       # not inputs
        (root / d).mkdir()
        (root / d / "x").write_text("y")
    assert runstate.fingerprint(str(root)) == fp
    (root / "lists" / "a.yaml").write_text("- id: b\n")
    assert runstate.fingerprint(str(root)) != fp                       # a change
    (root / "lists" / "a.yaml").write_text("- id: a\n")
    assert runstate.fingerprint(str(root)) == fp                       # put back
    (root / "notes.md").write_text("x")
    assert runstate.fingerprint(str(root)) != fp                       # a new file


def _git(root, *args):
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@t")
    subprocess.run(["git", "-c", "init.defaultBranch=main", "-c", "commit.gpgsign=false", *args], cwd=root, env=env,
                   check=True, capture_output=True)


def test_fingerprint_of_a_git_tree(tmp_path):
    root = tmp_path / "g"
    root.mkdir()
    _git(root, "init", "-q")
    (root / ".gitignore").write_text("build/\n.cache/\n")
    (root / "a.yaml").write_text("one\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "one")
    fp = runstate.fingerprint(str(root))
    (root / "build").mkdir()
    (root / "build" / "x.html").write_text("page")                     # ignored: not an input
    assert runstate.fingerprint(str(root)) == fp
    (root / "a.yaml").write_text("two\n")                              # a tracked file changed, not committed
    two = runstate.fingerprint(str(root))
    assert two != fp
    (root / "a.yaml").write_text("three\n")                            # changed again: another
    assert runstate.fingerprint(str(root)) not in (fp, two)
    (root / "a.yaml").write_text("one\n")
    assert runstate.fingerprint(str(root)) == fp
    (root / "new.yaml").write_text("x\n")                              # untracked, not ignored
    assert runstate.fingerprint(str(root)) != fp
    os.remove(root / "new.yaml")
    os.remove(root / "a.yaml")                                         # deleted
    assert runstate.fingerprint(str(root)) != fp
    (root / "a.yaml").write_text("one\n")
    (root / "b.yaml").write_text("b\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "two")                                 # committed: another tree
    assert runstate.fingerprint(str(root)) != fp


# ---------------------------------------------------------------- the record of a build (STYLE 3)

@pytest.fixture
def here(tmp_path, monkeypatch):
    """The records in a folder of the test's own, the pages under tmp_path."""
    monkeypatch.setattr(runstate, "folder", lambda: str(tmp_path / "run"))
    monkeypatch.setattr(runstate.store, "ROOT", str(tmp_path))
    return tmp_path


def test_build_record_taken_up_on_the_same_inputs(here):
    page = here / "build" / "a.html"
    page.parent.mkdir()
    page.write_text("aaa")
    b = runstate.Build(None, "fp1")
    assert not b.resumed and not b.skip("one")
    b.put("one:part", ("<html>", [("t", "label", "1961-04-01")]))
    b.finish("one:part", [], {"n": 1})
    b.finish("one", [str(page)], {"n": 2})
    lines = []
    r = runstate.Build(None, "fp1", resume=True, say=lines.append)
    assert r.resumed and r.skip("one:part") and r.skip("one") and not r.skip("two")
    assert r.restore() == {"n": 2}
    assert r.get("one:part") == ("<html>", [("t", "label", "1961-04-01")])
    assert lines == [f"resuming the build of {b.started}: 2 stages finished"]
    r.drop("one:")
    with pytest.raises(OSError):
        r.get("one:part")
    r.complete({"n": 3})
    assert runstate.build_record(None)["complete"]


def test_build_record_dropped(here):
    page = here / "build" / "a.html"
    page.parent.mkdir()
    page.write_text("aaa")
    runstate.Build(None, "fp1").finish("one", [str(page)], {"n": 1})
    lines = []
    assert not runstate.Build(None, "fp2", resume=True, say=lines.append).skip("one")      # other inputs
    assert lines == ["the inputs changed since the build on record: building from the start"]
    runstate.Build(None, "fp1").finish("one", [str(page)], {"n": 1})
    page.write_text("aaaa")                                           # a page of a finished stage changed
    lines = []
    assert not runstate.Build(None, "fp1", resume=True, say=lines.append).skip("one")
    assert lines == ["build/a.html, written by a stage finished, is gone or changed: building from the start"]
    runstate.Build(None, "fp1").finish("one", [str(page)], {"n": 1})
    assert not runstate.Build(None, "fp1").skip("one")                # no --resume: a new record
    assert not runstate.Build(None, "fp1", resume=True).skip("one")
    assert runstate.Build("feeds", "fp1").path.endswith("build-feeds.pickle")     # a page alone: its own record


def test_check_record(here):
    assert runstate.check_passed("fp1") is None
    runstate.record_check("fp1")
    assert runstate.check_passed("fp1")["fingerprint"] == "fp1"
    assert runstate.check_passed("fp2") is None


def test_lock(here):
    assert runstate.holder() == ""
    with runstate.lock("./bib prcheck"):
        assert runstate.holder().startswith(f"pid {os.getpid()}, ./bib prcheck, since ")
        with runstate.lock("./bib build --resume"):                   # the same process: taken again
            pass
        code = ("import fcntl, sys; f = open(sys.argv[1], 'a+'); "
                "fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)")
        p = subprocess.run([sys.executable, "-c", code, os.path.join(runstate.folder(), "lock")], capture_output=True)
        assert p.returncode != 0                                       # another process: refused
    assert runstate.holder() == ""


# ---------------------------------------------------------------- ./bib prcheck (STYLE 4)

@pytest.fixture
def steps(here, monkeypatch):
    """The seven steps stubbed: each call recorded, each step's exit status set by the test. The tests' suite (cli.Tests)
    ends as soon as it is begun, unless rc["tests"] is None: then when it is stopped or its result asked for."""
    calls, rc = [], {}
    for step, fn in (("tidy", "cmd_tidy"), ("readme", "cmd_readme"), ("check", "cmd_check"), ("build", "cmd_build"), ("pages", "cmd_pages"),
                     ("links", "cmd_links")):
        monkeypatch.setattr(cli, fn, lambda series, a, step=step: calls.append(step) or rc.get(step, 0))

    class Suite:
        def __init__(self, ended):
            calls.append("tests begun")
            self.p, self.ended, self.over = self, ended, False
            if rc.get("tests", 0) is not None:
                self.end(rc.get("tests", 0))

        def end(self, status):
            self.over = True
            self.ended(status, 1)

        def poll(self):
            return 0 if self.over else None

        def result(self):
            calls.append("tests")
            if not self.over:
                self.end(0)
            return rc.get("tests") or 0

        def stop(self):
            calls.append("tests stopped")
            self.over = True
    monkeypatch.setattr(cli, "Tests", Suite)
    return calls, rc


ALL = ["tidy", "readme", "tests begun", "check", "build", "tests", "pages", "links"]


def prcheck(fp, fresh=False):
    return cli.cmd_prcheck(lambda: "series", argparse.Namespace(status=False, fresh=fresh, fingerprint=fp))


def test_prcheck_starts_at_the_first_step_not_passed(steps, capsys):
    calls, rc = steps
    rc["build"] = 1                                                     # killed, or failed
    assert prcheck("fp1") == 1
    assert calls == ["tidy", "readme", "tests begun", "check", "build"]
    assert "prcheck: build failed" in capsys.readouterr().out
    rc["build"] = 0
    calls.clear()
    assert prcheck("fp1") == 0
    assert calls == ["build", "pages", "links"]                        # readme, check, tests passed on these inputs
    out = capsys.readouterr().out
    assert "prcheck: readme: passed on these inputs at" in out and "all seven steps passed" in out
    calls.clear()
    assert prcheck("fp1") == 0 and calls == []                          # all passed: nothing again
    assert prcheck("fp2") == 0 and calls == ALL          # other inputs: every step
    calls.clear()
    assert prcheck("fp2", fresh=True) == 0 and calls == ALL


def test_prcheck_a_step_again_and_all_after_it(steps):
    calls, rc = steps
    rc["pages"] = 1
    assert prcheck("fp1") == 1
    rec = runstate.read_json("prcheck.json")
    assert {s: r["result"] for s, r in rec["steps"].items()} == {"tidy": "passed", "readme": "passed", "check": "passed",
                                                                 "build": "passed", "tests": "passed", "pages": "failed"}
    rc["pages"] = 0
    calls.clear()
    assert prcheck("fp1") == 0 and calls == ["pages", "links"]


def test_prcheck_a_killed_step_is_run_again(steps):
    calls, rc = steps
    runstate.write_json("prcheck.json", {"fingerprint": "fp1", "steps": {
        "tidy": {"result": "passed", "ended": "x"},
        "readme": {"result": "passed", "ended": "x"}, "check": {"result": "passed", "ended": "x"},
        "build": {"result": "running", "started": "x", "pid": 1}}})       # the record a kill leaves
    assert prcheck("fp1") == 0 and calls == ["tests begun", "build", "tests", "pages", "links"]


def results():
    return {s: r["result"] for s, r in runstate.read_json("prcheck.json")["steps"].items()}


def test_prcheck_the_tests_failed(steps, capsys):
    """Failed before the build begins: said at once, the build not run; on record; the next run begins them again beside
    the build. Failed while the build runs: after it."""
    calls, rc = steps
    rc["tests"] = 1
    assert prcheck("fp1") == 1 and calls == ["tidy", "readme", "tests begun", "check", "tests"]
    assert "prcheck: tests failed: read the failures above" in capsys.readouterr().out
    assert results() == {"tidy": "passed", "readme": "passed", "check": "passed", "tests": "failed"}
    calls.clear()
    rc["tests"] = 0
    assert prcheck("fp1") == 0 and calls == ["tests begun", "build", "tests", "pages", "links"]
    assert set(results().values()) == {"passed"} and set(results()) == set(cli.PRSTEPS)


def test_prcheck_the_tests_still_running(steps):
    """A step that fails while the tests run: they are stopped, and nothing stands on record for them. A run that passes
    waits for them after the build."""
    calls, rc = steps
    rc.update(tests=None, check=1)
    assert prcheck("fp1") == 1 and calls == ["tidy", "readme", "tests begun", "check", "tests stopped"]
    assert results() == {"tidy": "passed", "readme": "passed", "check": "failed"}
    calls.clear()
    rc["check"] = 0
    assert prcheck("fp1") == 0 and calls == ALL[2:]


def test_prcheck_tidy_runs_alone(steps, monkeypatch, capsys):
    """tidy writes files: before the tests begin and the series is read. Where it failed the run stops; where it wrote
    only a record of its own, the run goes on, and its results stand on the files as they then are."""
    calls, rc = steps
    rc["tidy"] = 1
    assert prcheck("before") == 1 and calls == ["tidy"] and results() == {"tidy": "failed"}
    assert "prcheck: tidy failed: read what it changed" in capsys.readouterr().out
    rc["tidy"] = 0
    fps, seen = iter(("before", "after")), []
    monkeypatch.setattr(runstate, "fingerprint", lambda *a: next(fps))
    monkeypatch.setattr(runstate, "context", lambda *a: "context after")
    monkeypatch.setattr(cli, "cmd_check", lambda s, a: seen.append((a.fingerprint, a.context)))
    assert prcheck("before") == 0 and seen == [("after", "context after")]
    assert runstate.read_json("prcheck.json")["fingerprint"] == "after"
    calls.clear()
    assert prcheck("after") == 0 and calls == []


def test_the_suite_beside(here, monkeypatch):
    """cli.Tests itself, on a suite of the test's own: its end recorded as it comes, its log kept; stopped, its processes
    are gone and nothing is recorded."""
    suite = here / "suite"
    suite.mkdir()
    (suite / "test_a.py").write_text("def test_a():\n    assert 1 == 2, 'one is not two'\n")
    monkeypatch.setattr(runstate, "CODE", str(suite))
    got = []
    t = cli.Tests(lambda rc, secs: got.append((rc, secs)))
    assert t.result() == 1 and got[0][0] == 1 and got[0][1] > 0
    assert "one is not two" in open(t.log, encoding="utf-8").read()
    (suite / "test_a.py").write_text("import time\ndef test_a():\n    time.sleep(60)\n")
    t = cli.Tests(lambda rc, secs: got.append((rc, secs)))
    t.stop()
    assert t.p.poll() is not None and len(got) == 1


def test_prcheck_refused_while_another_runs(steps, capsys):
    calls, _ = steps
    code = ("import fcntl, sys, time; f = open(sys.argv[1], 'a+'); fcntl.flock(f, fcntl.LOCK_EX); "
            "f.write('pid x, ./bib prcheck, since now'); f.flush(); print('held', flush=True); time.sleep(30)")
    os.makedirs(runstate.folder(), exist_ok=True)
    p = subprocess.Popen([sys.executable, "-c", code, os.path.join(runstate.folder(), "lock")], stdout=subprocess.PIPE,
                         text=True)
    try:
        assert p.stdout.readline().strip() == "held"
        assert prcheck("fp1") == 1 and calls == []
        assert "prcheck refused: another build or prcheck is running in this tree (pid x, ./bib prcheck" \
               in capsys.readouterr().out
    finally:
        p.kill()
        p.wait()


# ---------------------------------------------------------------- the proof: killed and resumed, the same files

def files(out):
    """Every file under build/, by its sha256, as the golden has them (test_golden.test_build_files)."""
    lines = []
    for d, _, fs in sorted(os.walk(out)):
        for f in sorted(fs):
            if f.endswith(".tmp"):                    # a write the kill cut short, never renamed into place
                continue
            p = os.path.join(d, f)
            data = open(p, "rb").read()
            try:
                data = normalize(data.decode("utf-8")).encode("utf-8")
            except UnicodeDecodeError:
                pass
            lines.append(f"{hashlib.sha256(data).hexdigest()[:16]}  {len(data):9}  {os.path.relpath(p, out)}")
    return "\n".join(lines) + "\n"


def killed_and_resumed(root, after):
    """A build of root killed (SIGKILL) as it reports the stage `after` finished, then resumed; the resume's output."""
    env = dict(os.environ, BIB_ROOT=str(root), PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.Popen([os.path.join(REPO, "bib"), "build", "--force"], cwd=root, env=env, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, text=True)
    seen = []
    for line in p.stdout:
        seen.append(line)
        if f"-- {after}: done" in line:
            p.send_signal(signal.SIGKILL)
            break
    p.wait()
    assert p.returncode == -signal.SIGKILL, "".join(seen)[-2000:]
    r = subprocess.run([os.path.join(REPO, "bib"), "build", "--force", "--resume"], cwd=root, env=env,
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]
    return r.stdout


def test_killed_in_the_calendar_and_resumed_the_same(tmp_path):
    """Killed between the calendar's two parts: the first part taken up from the record, the rest built; every file
    as the golden has it."""
    root = fixture_copy(tmp_path / "f")
    out = killed_and_resumed(root, "cal:cal1961H1")
    assert "resuming the build of" in out and "-- cal:cal1961H1: finished before on these inputs, skipped" in out
    assert "-- kja: finished before" in out and "-- cal: done in" in out
    assert files(os.path.join(root, "build")) == open(os.path.join(EXPECTED, "build-files.txt")).read()


STAGES = ["cut", "kja", "kjc", "opp", "cal:cal1961H2", "cal", "l68", "vn", "series", "congress", "executive", "maps",
          "indicators", "works", "names", "places", "threads", "ebooks", "feeds", "read marks"]


@pytest.mark.slow
@pytest.mark.parametrize("after", STAGES)
def test_killed_after_each_stage_and_resumed_the_same(tmp_path, after):
    root = fixture_copy(tmp_path / "f")
    killed_and_resumed(root, after)
    assert files(os.path.join(root, "build")) == open(os.path.join(EXPECTED, "build-files.txt")).read()


def test_resumed_on_changed_inputs_starts_again(tmp_path):
    root = fixture_copy(tmp_path / "f")
    env = dict(os.environ, BIB_ROOT=str(root), PYTHONDONTWRITEBYTECODE="1")
    subprocess.run([os.path.join(REPO, "bib"), "build", "kja", "--force", "--resume"], cwd=root, env=env, check=True,
                   capture_output=True)
    with open(os.path.join(root, "series.yaml"), "a", encoding="utf-8") as f:
        f.write("\n# changed\n")
    r = subprocess.run([os.path.join(REPO, "bib"), "build", "kja", "--force", "--resume"], cwd=root, env=env,
                       capture_output=True, text=True)
    assert "the inputs changed since the build on record: building from the start" in r.stdout
    assert "build/kja.html" in r.stdout
    r = subprocess.run([os.path.join(REPO, "bib"), "build", "kja", "--force", "--resume"], cwd=root, env=env,
                       capture_output=True, text=True)
    assert "-- kja: finished before on these inputs, skipped" in r.stdout and "build/kja.html" not in r.stdout
    shutil.rmtree(os.path.join(root, "build"))                        # the pages gone: built again
    r = subprocess.run([os.path.join(REPO, "bib"), "build", "kja", "--force", "--resume"], cwd=root, env=env,
                       capture_output=True, text=True)
    assert "build/kja.html, written by a stage finished, is gone or changed: building from the start" in r.stdout
    assert "build/kja.html 56 KB" in r.stdout


def test_build_writes_not_inputs(tmp_path):
    """A tracked file the build rewrites (BUILD_WRITES) does not change the fingerprint."""
    import subprocess
    from bib import runstate
    rel = next(iter(runstate.BUILD_WRITES))
    p = tmp_path / rel
    p.parent.mkdir(parents=True)
    p.write_text("a\n")
    (tmp_path / "x.yaml").write_text("x\n")
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "add", "."], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "t"], check=True)
    before = runstate.fingerprint(str(tmp_path))
    p.write_text("b\n")
    assert runstate.fingerprint(str(tmp_path)) == before
    (tmp_path / "x.yaml").write_text("y\n")
    assert runstate.fingerprint(str(tmp_path)) != before
