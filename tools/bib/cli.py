"""./bib — work on the series without reading all of it. See CLAUDE.md."""
import argparse
import hashlib
import json
import os
import re
import sys

from . import store
from . import smart
from .markup import plain

HERE = store.ROOT


# ---------------------------------------------------------------- helpers

_lines = {}


def line_of(lst, sec, eid):
    path = os.path.join("lists", lst.key, sec.file)
    if path not in _lines:
        m = {}
        with open(os.path.join(HERE, path), encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                mm = re.match(r"^\s*- id: (\S+)", line)
                if mm:
                    m[mm.group(1).strip("'\"")] = n
        _lines[path] = m
    return f"{path}:{_lines[path].get(eid, 1)}"


def label(lst, e):
    from .build import entry_subject
    s = entry_subject(lst, e)
    return plain(s) if s else plain(store.as_list(e.get("c"))[0] if e.get("c") else "")


def snippet(lst, e, width=110):
    head = label(lst, e)
    rest = plain(store.as_list(e.get("c"))[0]) if e.get("c") and e.get("s") or "when" in e else plain(e.get("r") or e.get("n") or "")
    t = f"{head} — {rest}" if rest and rest != head else head
    return t if len(t) <= width else t[: width - 1] + "…"


_derived_cache = {}


def derived_tags(series, lst, sec, e):
    """Tags the tools compute; never stored. Searchable like stored tags."""
    if not _derived_cache:
        from .build import Linker
        _derived_cache["linker"] = Linker(series)
    linker = _derived_cache["linker"]
    from .merge import pub_year
    t = [f"list:{lst.key}", f"section:{sec.code or sec.id}"]
    text = " ".join(plain(x) for x in [e.get("s"), e.get("r"), e.get("n")] + store.as_list(e.get("c")) if x)
    if re.search(r"\bCheck\b", text):
        t.append("check")
    if lst.kind == "calendar":
        if "thread" in e:
            t += [f"thread:{e['thread']}"] + [f"thread:{x}" for x in e.get("also", [])]
            t += ["event"] + ([f"month:{e['date'][:7]}"] if len(str(e.get("date") or "")) >= 7 else [])
        else:
            t.append("thread")
    else:
        t.append("person" if linker.refs.is_person(lst, sec, e) else "work")
        y = pub_year(e)
        if y:
            t.append(f"pub:{y // 10 * 10}s")
        others = set()
        keys = linker.refs.work_keys(e)
        for k in keys:
            others |= {l.key for l, s, x in linker.works.get(k, []) if l.key != lst.key}
        if linker.refs.is_person(lst, sec, e):
            for k, _ in linker.refs.name_keys(e["s"]):
                others |= {l.key for l, s, x in linker.people.get(k, []) if l.key != lst.key}
        t += [f"in:{k}" for k in sorted(others)]
        if re.search(r"\bCal\.", text) or linker.calendar_entry_citing(e):
            t.append("in:cal")
    if lst.kind == "calendar":
        from . import perhaps
        if perhaps.links(lst).get(e.get("id")):
            t.append("perhaps")     # either side of a perhaps link (perhaps.py, STYLE 4)
    if e.get("conflict"):
        t.append("conflict")
    return t


STORED_ONLY = ("name:", "a:", "i:", "x:", "topic:", "status:", "source:", "ok:")      # never derived (derived_tags)


def resolve_list(series, name):
    if not name:
        return None
    if name in series.lists:
        return series.lists[name]
    for l in series.lists.values():
        if name in (l.abbr, l.abbr.rstrip(".")) or name.lower() == l.abbr.lower().rstrip("."):
            return l
    raise SystemExit(f"no list {name!r}; lists: {', '.join(series.lists)}")


# ---------------------------------------------------------------- commands

def cmd_status(series, a):
    total = 0
    print(f"{series.data['title']}: {len(series.lists)} lists\n")
    for l in series.lists.values():
        n = sum(1 for _ in l.entries())
        total += n
        files = sum(1 for s in l.walk() if s.file)
        print(f"  {l.key:5} {l.abbr:10} {n:4} entries in {files:2} files  {l.meta['title']}, {l.meta.get('span', '')}")
    print(f"\n  {total} entries")
    conf = [(l, e) for l in series.lists.values() for s, e in l.entries() if e.get("conflict")]
    print(f"  {len(conf)} entries with unresolved conflicts" + (" (./bib conflicts)" if conf else ""))
    inbox = os.path.join(HERE, "inbox")
    pending = [f for f in sorted(os.listdir(inbox)) if f.endswith(".yaml")] if os.path.isdir(inbox) else []
    print(f"  {len(pending)} patches waiting in inbox/" + (": " + ", ".join(pending) if pending else ""))
    stale = [k for k, st in publish_state(series).items() if st != "current"]
    print(f"  pages to republish: {', '.join(stale) if stale else 'none'} (./bib publish-plan)")


def cmd_outline(series, a):
    l = resolve_list(series, a.list)
    print(f"{l.abbr} ({l.key}) — {l.data.get('page_title')}")
    for s in l.walk():
        pad = "  " * (s.level - 1)
        n = len(s.entries)
        f = f"  lists/{l.key}/{s.file}  ({n})" if s.file else ""
        print(f"{pad}{s.code or s.id:8} {s.title}{f}")
    if l.kind == "calendar":
        from .build import thread_members
        mem = thread_members(l)
        print("\nthreads (slug: entries):")
        for slug, e in l.threads().items():
            print(f"  {slug}: {len(mem.get(slug, []))}  — {plain(e['s'])}")


def cmd_find(series, a):
    from .cyrillic import folded            # a Russian name in any spelling the tree has had (cyrillic.py, STYLE 8)
    terms = [folded().get(store.fold(t), {store.fold(t)}) for t in a.terms]
    lists = [resolve_list(series, a.list)] if a.list else list(series.lists.values())
    n = 0
    canon_q = None
    for l in lists:
        for s, e in l.entries():
            if a.section and a.section not in (s.code, s.id, (s.file or "").rsplit(".", 1)[0]):
                continue
            if a.thread and not (e.get("thread") == a.thread or a.thread in e.get("also", [])):
                continue
            d = e.get("date", "")
            if a.since and (not d or d < a.since):
                continue
            if a.until and (not d or d[:len(a.until)] > a.until):
                continue
            if terms:
                hay = store.fold(" ".join([e["id"]] + [plain(x) for x in [e.get("s"), e.get("r"), e.get("n"), e.get("when")] + store.as_list(e.get("c")) if x]))
                if not all(any(x in hay for x in t) for t in terms):
                    continue
            if a.tag:
                if canon_q is None:                       # a polity asked for by its old id (ruling 67)
                    f = store.polity_canon() or str
                    canon_q = [f(t) for t in a.tag]
                def has(tags, t):
                    return any(t == x or t.endswith(":") and x.startswith(t) for x in tags)
                left = [t for t in canon_q if not has(e.get("tags", []), t)]      # the stored tags first: the derived
                if any(t.startswith(STORED_ONLY) for t in left):                  # ones cost far more
                    continue
                if left:
                    derived = derived_tags(series, l, s, e)
                    if not all(has(derived, t) for t in left):
                        continue
            n += 1
            if n > a.limit:
                continue
            if a.ids:
                print(e["id"])
            else:
                print(f"{e['id']}\n    {line_of(l, s, e['id'])}  {snippet(l, e)}")
    if n > a.limit:
        print(f"... {n - a.limit} more (use --limit)")
    if not a.ids:
        print(f"{n} entries")


def cmd_show(series, a):
    from .merge import backlinks
    for eid in a.ids:
        hit = series.get(eid)
        if not hit:
            print(f"# {eid}: no such entry")
            continue
        l, s, e = hit
        print(f"# {line_of(l, s, e['id'])}   {l.abbr} {s.code or s.id} {s.title}")
        print(f"# rev: {store.rev(e)}   (quote this as `base:` when you write an edit patch)")
        print(f"# derived tags: {' '.join(derived_tags(series, l, s, e))}")
        bl = backlinks(series, e["id"])
        if bl:
            print(f"# linked from: {' '.join(bl)}")
        for cid in store.as_list(e.get("work")):
            card = series.works.get(cid)
            print(f"# {cid}: {plain(series.works.render(cid)) if card else 'NO SUCH CARD'}")
            if card and card.get("n"):
                print(f"#   card note: {plain(card['n'])}")
        if l.kind == "calendar" and not e["id"].startswith(f"{l.key}.thread.") and isinstance(e.get("c"), str):
            from . import vis                # each claim's visibility at the time (tools/bib/vis.py)
            try:
                for ln in vis.show_lines(series, l, e):
                    print(ln)
            except Exception as x:
                print(f"# visibility: failed ({type(x).__name__}: {x})")
        print(store._emit([store.stored_form(e)], 0))
        print()


DEPLOYED = {"patches.html"}      # the pages the site's own build adds beside these (.github/workflows/pages.yml)


def cmd_links(series, a):
    """Every link between the built pages whose anchor is missing (a page built before its target changed)."""
    import collections
    import glob
    import html as H
    pages = {os.path.basename(p): p for p in glob.glob(os.path.join(OUT_DIR(), "*.html"))}
    ids = {}

    def ids_of(name):
        if name not in ids:
            text = page_text(pages[name]) if name in pages else ""
            ids[name] = set(re.findall(r'\sid="([^"]+)"', text)) | set(re.findall(r"\sname=\"([^\"]+)\"", text))
        return ids[name]
    from . import lazydays, permalink
    emap = permalink.load(OUT_DIR())

    def page_text(path):                  # the page and its days' month files (tools/bib/lazydays.py)
        text = open(path, encoding="utf-8").read()
        return text + lazydays.fragments(path)
    bad = collections.Counter()
    gone = collections.Counter()          # links to a page the build did not write
    shown = collections.defaultdict(list)
    for name, path in sorted(pages.items()):
        if name.startswith("lives"):
            continue                      # the old addresses, forwarding to the names
        text = page_text(path)
        for href in re.findall(r'href="([^"#:]*\.html)?#([^"]+)"', text):
            target, frag = href[0] or name, H.unescape(href[1])
            if "'" in frag or "{" in target:                  # (a script's template, not a link)
                continue
            if target not in pages and "/" not in target:     # a page of the site that was not built (pages.py: a split)
                gone[(name, target)] += 1
                continue
            if target == permalink.PAGE and target in pages:      # a permalink: the resolver's map (permalink.py)
                if emap is not None and permalink.resolve(emap, frag):
                    continue
            elif target not in pages or frag in ids_of(target):
                continue
            bad[(name, target)] += 1
            if len(shown[(name, target)]) < 3:
                shown[(name, target)].append(frag)
        for target in re.findall(r'href="([^"#:/]+\.html)"', text):
            if target not in pages and target not in DEPLOYED:
                gone[(name, target)] += 1
    for (src, dst), n in sorted(bad.items()):
        print(f"{src} -> {dst}: {n} missing, e.g. {', '.join(shown[(src, dst)])}")
    for (src, dst), n in sorted(gone.items()):
        print(f"{src} -> {dst}: no such page ({n} links)")
    print(f"{sum(bad.values())} links to missing anchors; {sum(gone.values())} to missing pages")
    return 1 if bad or gone else 0


def cmd_pages(series, a):
    """Every built page's size against its budget, and the splits it directs (tools/bib/pages.py); exit 1 while a page
    not exempt is over budget and a split could bring it in (a page of one year of one person's Names entry, which no
    split by years divides, reported)."""
    from . import pages
    rows = pages.measure(OUT_DIR())
    if not rows:
        print("no built pages: ./bib build first")
        return 1
    if a.plan:
        prop, cal = pages.plan(OUT_DIR())
        print(pages.report(rows, prop))
        print("\nwritten: pages.yaml" + (", lists/cal/list.yaml (" + ", ".join(cal) + ")" if cal else "")
              + "; now ./bib build, ./bib links, ./bib pages")
        return 0
    prop = pages.propose(OUT_DIR(), rows)
    if a.all:
        for r in rows:
            r["stub"] = False
    print(pages.report(rows, prop))
    return 1 if any(r["over"] and not r.get("alone") for r in rows) else 0     # a page a split could bring in


def OUT_DIR():
    from .build import OUT
    return OUT


def cmd_audit_cal(series, a):
    from . import calaudit
    path, total, names, event, none, unlinked, threads = calaudit.report(series)
    print(f"{os.path.relpath(path)}: {total} dated entries; names missing in {names}; no bibliography or See in "
          f"{event}; no primary record in {none}; one named, not linked, in {unlinked}; {threads} threads")
    return 0


def cmd_check(series, a):
    from . import check
    probs = check.run(series, only=a.list, context=getattr(a, "context", None))
    if a.quiet:
        probs = [p for p in probs if p[0] == check.ERROR]
    txt, nerr = check.report(probs, a.limit)
    print(txt)
    from . import faults
    if faults.FAULTS:                    # a data file that would not load, counted not fatal (faults.py): still a failure
        print(faults.report(), file=sys.stderr)
        return 1
    if not nerr and not a.list:          # the whole check passed: recorded on these inputs (runstate.py, STYLE 2)
        from . import runstate
        runstate.record_check(fingerprint_of(a))
    return 1 if nerr else 0


def fingerprint_of(a):
    """The inputs' fingerprint, taken before the series was read (_run), else now (runstate.py, STYLE 1)."""
    from . import runstate
    if not getattr(a, "fingerprint", None):
        a.fingerprint = runstate.fingerprint()
    return a.fingerprint


def say(line):
    """A line of a long run's log: the time first, written at once (a killed run's log shows how far it got)."""
    from . import runstate
    print(f"[{runstate.clock()}] {line}", flush=True)


def cmd_build(series, a):
    """The pages; each told as it is written, with the time. The check first unless --force; with --resume, not where
    one passed on the same inputs, and the stages a build on the same inputs finished are skipped (runstate.py)."""
    from . import build, check, runstate, vis, vispage
    resume = getattr(a, "resume", False)
    vis.keep(series)                     # the claims computed once, for the check and the pages (vispage.py, STYLE 1)
    if not a.force:
        on = runstate.check_passed(fingerprint_of(a)) if resume else None
        if on:
            say(f"check: passed on these inputs at {on['at']}; not run again")
        else:
            from . import faults
            n = len(faults.FAULTS)
            errs = [p for p in check.run(series, context=getattr(a, "context", None)) if p[0] == check.ERROR]
            if errs:
                print(check.report(errs, 20)[0])
                print("build refused: fix the errors (or --force)")
                return 1
            if len(faults.FAULTS) == n:
                runstate.record_check(fingerprint_of(a))
            say("check: 0 errors")
    build.PROGRESS = lambda p: say(f"{os.path.relpath(p, HERE)} {os.path.getsize(p) // 1024} KB")
    build.STAGE = lambda name, secs: say(f"-- {name}: " + ("finished before on these inputs, skipped" if secs is None
                                                           else f"done in {secs:.0f} s"))
    try:
        if resume or a.which is None:    # a record of the stages (runstate.py, STYLE 3, 4)
            try:
                with runstate.lock("./bib build" + (f" {a.which}" if a.which else "") + (" --resume" if resume else "")):
                    state = runstate.Build(a.which, fingerprint_of(a), resume=resume, say=say)
                    build.run(series, a.which, state=state)
            except runstate.Busy as held:
                if resume:
                    print(f"build refused: another build or prcheck is running in this tree ({held})")
                    return 1
                say(f"another build or prcheck holds the record ({held}): building without one")
                build.run(series, a.which)
        else:
            build.run(series, a.which)
    finally:
        build.PROGRESS = build.STAGE = None
    if vispage.STATS["entries"]:
        print(vispage.report())
    from . import unprocured              # the most-cited works not on hand, rewritten (tools/bib/unprocured.py)
    said = unprocured.after_build(series, a.which)
    if said:
        print(said)
    from . import readmarks
    if readmarks.report():
        print(readmarks.report())
    from . import faults
    if faults.FAULTS:                    # content left out of a page (faults.py): the other pages are written; exit 1
        print(faults.report(), file=sys.stderr)
        return 1


PRSTEPS = ("tidy", "readme", "check", "build", "tests", "pages", "links")


def ci_python():
    """A Python with the packages of GitHub's build and no others (requirements*.txt, .github/workflows/pages.yml), kept in
    ~/.cache: a test that needs a package only this machine has fails here, not after the merge (Jan. 2, 2027: numpy). This
    machine's own where uv or Python 3.12 is missing, and said so."""
    import hashlib
    import shutil
    import subprocess
    repo = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))      # the code's, not store.ROOT: a test moves that
    files = [os.path.join(repo, f) for f in ("requirements.txt", "requirements-dev.txt")]
    key = hashlib.sha256(b"".join(open(f, "rb").read() for f in files)).hexdigest()[:12]
    home = os.path.join(os.path.expanduser("~"), ".cache", f"bib-ci-{key}")
    py, done = os.path.join(home, "bin", "python"), os.path.join(home, "whole")
    if not os.path.exists(done):
        uv = shutil.which("uv")
        if not uv or not shutil.which("python3.12") or subprocess.run(
                [uv, "venv", "-q", "--clear", "--python", "3.12", home]).returncode or subprocess.run(
                [uv, "pip", "install", "-q", "--python", py, *(x for f in files for x in ("-r", f))]).returncode:
            say("prcheck: tests: no Python like GitHub's could be made (uv, Python 3.12); run on this machine's, whose packages may be more")
            return sys.executable
        open(done, "w").close()
    return py


class Tests:
    """The whole test suite (tests/README.md), the slow tests too, in a process of its own beside prcheck's other steps:
    the tests write only in temporary directories, so neither they nor the check and the build can change what the other
    reads. ended(rc, seconds) is called when it ends by itself. A test may take longer beside a build than alone, so
    each has more time before it is stopped than pytest.ini gives it."""

    def __init__(self, ended):
        import subprocess
        import threading
        import time
        from . import runstate
        self.log = os.path.join(runstate.folder(), "tests.log")
        self.stopped = False
        os.makedirs(runstate.folder(), exist_ok=True)
        t0 = time.time()
        with open(self.log, "w", encoding="utf-8") as f:
            self.p = subprocess.Popen([ci_python(), "-m", "pytest", "-q", "--timeout=900"], cwd=runstate.CODE, stdout=f,
                                      stderr=subprocess.STDOUT, start_new_session=True, preexec_fn=_with_parent)

        def wait():
            rc = self.p.wait()
            if not self.stopped:
                ended(rc, time.time() - t0)
        self.thread = threading.Thread(target=wait, daemon=True)
        self.thread.start()

    def result(self):
        """The exit status, once the suite has ended; its last line shown, and where it failed, what failed."""
        self.thread.join()
        with open(self.log, encoding="utf-8", errors="replace") as f:
            lines = f.read().rstrip().split("\n")
        print("\n".join(lines[-60:] if self.p.returncode else lines[-1:]))
        return self.p.returncode

    def stop(self):
        import signal
        self.stopped = True
        if self.p.poll() is None:
            try:
                os.killpg(self.p.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
        self.thread.join()


def _with_parent():
    """In a child just started: end with its parent, however that ends (Linux's PR_SET_PDEATHSIG)."""
    import ctypes
    import signal
    try:
        ctypes.CDLL(None).prctl(1, signal.SIGTERM)
    except (OSError, AttributeError):
        pass


def _asks_test():
    """The owner's requests called done: each one's count of cases left is run again (asks.py)."""
    from . import asks
    return asks.test()


def cmd_prcheck(series, a):
    """The steps before a pull request (rules/running.md, S17): `./bib tidy --check`, `./bib readme --check`, `./bib check`,
    `./bib build`, the whole test suite, `./bib pages`, `./bib links`, in that order, stopping at the first that fails.
    tidy runs by itself, before the series is read: it writes files. Where it changed a list, a card or a source, the
    step fails; where only a record of its own (notes/), the run goes on, on the files as they then are (tidied). The
    tests run beside
    the others (Tests), from the check on, or from the first step after it that is run; their result is recorded when
    they end, and asked for after the build. Each step's result is recorded on the inputs' fingerprint; run again on the
    same inputs, the steps passed are skipped and the run starts at the first that did not pass, the build taking up its
    own stages (runstate.py). --status: the record, nothing run; --fresh: the record and the build's dropped first.
    `series` is read only when a step needs it."""
    import argparse as ap
    import threading
    import time
    import traceback
    from . import runstate
    if a.status:
        return prcheck_status()
    beside = []                           # the tests, once begun
    try:
        with runstate.lock("./bib prcheck"):
            fp = fingerprint_of(a)
            rec = runstate.read_json("prcheck.json")
            if a.fresh or rec.get("fingerprint") != fp:
                if rec and not a.fresh:
                    say("prcheck: the inputs changed since the last run: every step again")
                rec = {"fingerprint": fp, "steps": {}}
            if a.fresh:
                runstate.Build(None, fp)      # the build on record dropped: a new one
            got, writing = {}, threading.Lock()

            def the_series():
                if "s" not in got:
                    say("prcheck: reading the series")
                    got["s"] = quietly(series) if callable(series) else series
                return got["s"]

            def note(step, **what):           # the record written: by this thread, and by the tests' when they end
                with writing:
                    if what:
                        rec["steps"][step] = what
                    else:
                        rec["steps"].pop(step, None)
                    runstate.write_json("prcheck.json", rec)

            def begin(step):
                started = runstate.now()
                note(step, result="running", started=started, pid=os.getpid())
                return lambda rc, secs: note(step, result="failed" if rc else "passed", started=started,
                                             ended=runstate.now(), seconds=round(secs))

            def passed(step):
                return (rec["steps"].get(step) or {}).get("result") == "passed"

            def tidied():
                nonlocal fp
                before = runstate.fingerprint()
                rc, now = cmd_tidy(None, ap.Namespace(check=True, only=None)), runstate.fingerprint()
                if not rc and now != before:      # a pass's list for a reader: the records, and the check's sheets, on
                    fp = rec["fingerprint"] = now           # the files as they are from here on
                    a.context = runstate.context()
                    say("prcheck: tidy wrote a record of its own: commit it (git status)")
                return rc
            run = {"tidy": tidied,
                   "readme": lambda: cmd_readme(the_series(), ap.Namespace(check=True)) or _asks_test(),
                   "check": lambda: cmd_check(the_series(), ap.Namespace(list=None, quiet=True, limit=None,
                                                                         fingerprint=fp,
                                                                         context=getattr(a, "context", None))),
                   "build": lambda: cmd_build(the_series(), ap.Namespace(which=None, force=False, resume=True,
                                                                         fingerprint=fp)),
                   "tests": lambda: beside[0].result(),
                   "pages": lambda: cmd_pages(the_series(), ap.Namespace(plan=False, all=False)),
                   "links": lambda: cmd_links(the_series(), ap.Namespace())}
            advice = {"tidy": "read what it changed, and commit it",
                      "readme": "run ./bib readme, commit README.md",
                      "check": "fix the errors",
                      "build": "read the log above",
                      "tests": "read the failures above (all of them: .cache/run/tests.log)",
                      "pages": "run ./bib pages --plan (the build then runs again)",
                      "links": "read the missing anchors above"}
            going = False
            for step in PRSTEPS:
                first = None
                if passed(step) and (not going or step == "tests" and not beside):
                    say(f"prcheck: {step}: passed on these inputs at {rec['steps'][step].get('ended')}; skipped")
                    continue
                if not going:
                    going = True
                    for later in PRSTEPS[PRSTEPS.index(step):]:
                        if later != "tests" or not passed(later):      # (the tests ask nothing of the other steps)
                            note(later)
                if beside and (rec["steps"].get("tests") or {}).get("result") == "failed":
                    first, step = step, "tests"               # they failed already: said now, not after the build
                if step not in ("tidy", "readme") and not beside and not passed("tests"):
                    say("prcheck: tests: begun beside the other steps")
                    beside.append(Tests(begin("tests")))
                end = begin(step) if step != "tests" else None         # (the tests' record is their own)
                say(f"prcheck: {step}")
                t0 = time.time()
                try:
                    rc = run[step]() or 0
                except Exception:                 # noqa: BLE001: a step that raised failed; the record says so
                    traceback.print_exc()
                    rc = "raised"
                if end:
                    end(rc, time.time() - t0)
                if rc:
                    say(f"prcheck: {step} failed: " + ("it raised the error above" if rc == "raised" else advice[step])
                        + f"; then ./bib prcheck again (it starts at {first or step})")
                    return 1
                say(f"prcheck: {step} passed ({rec['steps'][step].get('seconds')} s)")
            say("prcheck: all seven steps passed on these inputs; the pull request may be made")
            return 0
    except runstate.Busy as held:
        print(f"prcheck refused: another build or prcheck is running in this tree ({held})")
        return 1
    finally:
        for t in beside:                      # still running where a step failed: ended, and nothing on record for it
            if t.p.poll() is None:
                t.stop()
                note("tests")


def cmd_tidy(series, a):
    """Every permanent cleanup script over the calendar (tools/tidy.py). `series` is not read: each script reads it."""
    import subprocess
    args = (["--check"] if a.check else []) + (["--only", a.only] if a.only else [])
    return subprocess.run([sys.executable, "-I", os.path.join(store.ROOT, "tools", "tidy.py"), *args]).returncode


def prcheck_status():
    """What ./bib prcheck has on record, against the inputs as they are now; nothing run."""
    from . import runstate
    rec = runstate.read_json("prcheck.json")
    fp = runstate.fingerprint()
    who = runstate.holder()
    print(f"running now: {who}" if who else "running now: nothing")
    if not rec:
        print("prcheck: nothing on record")
    else:
        print("prcheck: on record for " + ("these inputs" if rec.get("fingerprint") == fp else
                                           "other inputs (the files changed since): every step will run again"))
        for step in PRSTEPS:
            r = rec["steps"].get(step)
            if not r:
                print(f"  {step:7} not run")
                continue
            line = f"  {step:7} {r['result']:8} started {r.get('started')}"
            if r.get("ended"):
                line += f", ended {r['ended']} ({r.get('seconds')} s)"
            if r["result"] == "running" and not who:
                line += " (no process holds it now: killed)"
            print(line)
    b = runstate.build_record(None)
    if b:
        print(f"build: started {b.get('started')}, {len(b.get('done') or {})} stages finished"
              + (f", complete at {b['complete']}" if b.get("complete") else "")
              + ("" if b.get("fingerprint") == fp else " (other inputs)")
              + (f"; last: {list(b['done'])[-1]}" if b.get("done") else ""))
    c = runstate.check_passed(fp)
    print(f"check: passed on these inputs at {c['at']}" if c else "check: no pass on record for these inputs")
    return 0


def cmd_hearings(series, a):
    """The printed nomination hearings' nominees and who each is (tools/bib/hearings.py): all, or the open ones."""
    from . import hearings
    read = {(r["package"], r["name"]) for r in hearings.hand_open()}
    for h, n, p, how, hd in hearings.matches(series):
        if a.action == "open" and (p or how == "no name entry fits"):
            continue
        if (h["package"], n["name"]) in read:
            how += "; read, left open (sources/nomination-hearing-matches.yaml)"
        day = (h.get("held") or [h.get("issued")])[0]
        print(f"{h['package']}  {day}  {n['name']}  ({n.get('office') or ''})  -> {p or '-'}  [{how}]"
              + (f"  holder {hd[0]}.{hd[1]}" if hd else ""))


def cmd_executive(series, a):
    from . import executive
    units = executive.load()
    if a.action == "check":
        probs = executive.problems(series)
        for w, m in probs:
            print(f"error  {w}: {m}")
        print(f"{len(probs)} errors in executive/ ({len(units)} units, "
              f"{sum(len(u.get('offices') or []) for u in units.values())} offices, "
              f"{sum(len(o.get('holders') or []) for u in units.values() for o in u.get('offices') or [])} tenures)")
        return 1 if probs else 0
    if a.action == "who":
        q = store.fold(" ".join(a.args))
        for u in units.values():
            for o in u.get("offices") or []:
                for h in o.get("holders") or []:
                    if all(w in store.fold(h["name"]) for w in q.split()):
                        print(f"{h['name']:32} {u['unit']}.{o['id']:34} {h.get('from')}–{h.get('to') or ''}"
                              + (" (acting)" if h.get("acting") else ""))
        return 0
    if a.action == "sources":
        from . import executive_sources
        from collections import Counter
        un = executive_sources.unlinked(units)
        for (w, src), n in Counter(un).most_common() if "all" in a.args else []:
            print(f"{w}: {src}")
        for src, n in Counter(s for _, s in un).most_common():
            print(f"{n:5}  {src}")
        print(f"{len(un)} holder sources not linked")
        return 0
    if a.action == "names":
        from . import executive_names
        executive_names.report(series, units, a.args)
        return 0


def cmd_names(series, a):
    from . import lives
    from .build import Linker, TEMPLATES, OUT
    lives.SITE = a.site or ""
    os.makedirs(OUT, exist_ok=True)
    if not a.names:                      # everyone: build/names.html and a page a letter
        for name, page in lives.pages(series, Linker(series), os.path.join(TEMPLATES, "list.html")).items():
            smart.write(os.path.join(OUT, name), page)
            print(name, f"{len(page.encode()) // 1024} KB")
        return 0
    page = lives.page(series, Linker(series), os.path.join(TEMPLATES, "list.html"), a.names)
    path = a.out or os.path.join(OUT, "names.html")
    smart.write(path, page)
    print(os.path.relpath(path, HERE), f"{os.path.getsize(path) // 1024} KB")
    return 0



cmd_lives = cmd_names                  # the old name

def cmd_merge(series, a):
    """One merge at a time (merge.lock): a second waits, then reads the series afresh."""
    from . import merge
    with merge.lock() as waited:
        return _merge(store.Series() if waited else series, a)


def _merge(series, a):
    from .merge import apply_patch, Report
    rc = 0
    if getattr(a, "auto", False):
        return merge_auto(a)
    for path in a.patches:
        patch = store.load_yaml(path) or {}
        name = patch.get("patch") or os.path.basename(path)
        rep = Report()
        apply_patch(series, patch, name, rep, dry=a.dry_run)
        print(f"== {name}" + (" (dry run)" if a.dry_run else ""))
        print("\n".join("  " + l for l in rep.lines))
        if rep.conflicts:
            print(f"  {rep.conflicts} conflicts recorded in the entries: ./bib conflicts")
        if rep.errors:                   # nothing written (merge.apply_patch: all or nothing); the patch stays
            print(f"  {rep.errors} ops failed: nothing written" + ("" if a.dry_run else
                  f"; {os.path.basename(path)} left in the inbox"))
            rc = 1
            if not a.dry_run:
                series = store.Series()  # the series as the files hold it, for the next patch
            continue
        if not a.dry_run:                # works the patch cited as text become cards (works.adopt)
            from . import works
            series = store.Series()
            targets = [(l, s_, e) for l in series.lists.values() for s_, e in l.entries()
                       if works.adoptable(series, l, s_, e)]
            done = works.adopt(series, targets)
            if done:
                for s_ in {id(s_): s_ for l, s_, e in targets if any(d[0] == e["id"] for d in done)}.values():
                    series.save_section(s_)
                series.works.save()
                print(f"  {len(done)} entries' works made cards: " + ", ".join(d[0] for d in done))
        if not a.dry_run and a.archive:
            done = os.path.join(HERE, "inbox", "merged")
            os.makedirs(done, exist_ok=True)
            os.replace(path, os.path.join(done, os.path.basename(path)))
    return rc


def keep_people(series, path):
    """The persons with a name entry as an earlier run made them (sheets.People), for a patch that leaves them as the
    tree has them: every op on a calendar entry, or naming none."""
    from . import lives, patchcheck, runstate, sheets
    lives.KEPT = None
    try:
        ops = (store.load_yaml(path) or {}).get("ops") or []
    except Exception:                    # noqa: BLE001: patchcheck.check says what is wrong with it
        return
    if series.lists.get("cal") and not patchcheck.people_ops(ops, series.lists["cal"]):
        lives.KEPT = sheets.People(sheets.surroundings(series, runstate.context()))


def cmd_patch_check(series, a):
    """A patch held to the rules before it is handed in (tools/bib/patchcheck.py)."""
    from . import patchcheck
    bad = False
    for k, path in enumerate(a.patches):     # the series loaded for the command serves the first patch (the dry run
        series = series if k == 0 else store.Series()                                                # changes it)
        keep_people(series, path)
        text, err = patchcheck.report(series, path, legacy=a.legacy)
        print(text)
        bad = bad or err
    return 1 if bad else 0


def cmd_fields(series, a):
    """R25a's fields: the findings for entries of the tree, or for a patch's calendar adds (tools/bib/fields.py)."""
    from . import fields
    ents = []
    for p in a.patch or []:
        ents += fields.patch_entries(p)
    for i in a.ids:
        hit = series.get(i)
        if not hit:
            print(f"{i}: no such entry")
            continue
        ents.append(hit[2])
    n = 0
    for e in ents:
        fs = fields.findings(e)
        for rule, msg in fs:
            print(f"{fields.LEVEL[rule]:7} {msg}")
        n += len(fs)
    print(f"{len(ents)} entries, {n} findings")
    return 0


def cmd_ledger(series, a):
    """The ledger of new entries (tools/bib/ledger.py)."""
    from . import ledger
    if a.what == "add":
        if len(a.args) != 5:
            print("ledger add DATE THREAD ID \"a few words\" PATCH")
            return 2
        err = ledger.add(series, *a.args)
        print(err or f"claimed {a.args[2]}")
        return 1 if err else 0
    if a.what == "find":
        if not a.args:
            print("ledger find DATE [--until DATE] [--thread T]")
            return 2
        for where, d, t, i, w in ledger.find(series, a.args[0], a.until, a.thread):
            print(f"{d}  {t or '-':28} {i:48} {where}: {w}")
        return 0
    if a.what == "drop":
        if len(a.args) < 2:
            print("ledger drop PATCH ID [ID...]")
            return 2
        gone = ledger.drop(a.args[1:], a.args[0])
        print(f"released {len(gone)}: " + " ".join(gone) if gone else "released none (no line names those ids under that patch)")
        return 0 if gone else 1
    print(f"pruned {ledger.prune(series)} lines")
    return 0


def cmd_dupes(series, a):
    """The likely duplicates of an entry, or of each entry a patch adds (tools/bib/dupes.py)."""
    from . import dupes
    if a.tally:
        print(dupes.tally_text(series), end="")
        return 0
    if not a.what:
        print("dupes ID|PATCH..., or --tally")
        return 2
    text, bad = quietly(lambda: dupes.report(series, a.what))
    print(text, end="")
    return 1 if bad else 0


def cmd_plan_readers(series, a):
    """Works grouped by the entries they share (tools/bib/planreaders.py)."""
    from . import planreaders
    print(planreaders.report(series, a.cards, a.min))
    return 0


def merge_auto(a):
    """The rolling merge (volume memo §6): each patch checked, applied, the deferred ops retried, the ledger pruned, the
    patch archived; it stops at a patch with errors. Prints the conflicts and a sample (one touched entry in ten) to
    read."""
    import hashlib
    from . import addops, ledger, patchcheck
    from .merge import apply_patch, Report
    rc = 0
    for path in a.patches:
        text, err = patchcheck.report(store.Series(), path, legacy=a.legacy)
        if err:
            print(text)
            print(f"  refused: {os.path.basename(path)} left in the inbox")
            return 1
        series = store.Series()
        patch = store.load_yaml(path) or {}
        name = patch.get("patch") or os.path.basename(path)
        rep = Report()
        touched = apply_patch(series, patch, name, rep, dry=a.dry_run)
        if rep.errors:                   # nothing written (merge.apply_patch: all or nothing): stop, the patch stays
            print(f"== {name} (auto" + (", dry run)" if a.dry_run else ")"))
            print("\n".join("  " + l for l in rep.lines if l.startswith("error")))
            print(f"  refused: {rep.errors} ops failed, nothing written; {os.path.basename(path)} left in the inbox")
            return 1
        ready = [] if a.dry_run else addops.take_deferred(store.Series())
        if ready:
            series = store.Series()
            done = []
            for r in ready:              # each deferred op applied on its own; removed from the file once it has
                before = rep.errors
                touched |= apply_patch(series, {"ops": [r["op"]]}, r["from"], rep)
                if rep.errors == before:
                    done.append(r)
            addops.drop_deferred(done)
            if len(done) < len(ready):
                print(f"  {len(ready) - len(done)} deferred ops failed: kept in inbox/deferred.yaml")
                rc = 1
        print(f"== {name} (auto" + (", dry run)" if a.dry_run else ")"))
        shown = [l for l in rep.lines if not l.startswith(("same", "added-to", "edited", "added ", "tagged"))]
        if shown:
            print("\n".join("  " + l for l in shown))
        ids = sorted({l.split()[1].rstrip(":") for l in rep.lines if l.split()[0] in ("added-to", "edited", "added", "tagged", "placed")})
        sample = [i for i in ids if int(hashlib.sha1(i.encode()).hexdigest(), 16) % 10 == 0] or ids[:1]
        print(f"  {len(ids)} entries changed; read: {' '.join(sample)}")
        joined, left = ([], rep.conflicts) if a.dry_run else addops.join_clean(store.Series(), name)
        if joined:
            print(f"  {len(joined)} notes or maps joined, both sides kept (read): {' '.join(joined)}")
        if left:
            print(f"  {left} conflicts left in the entries: ./bib conflicts, ./bib reconcile")
            rc = 1
        if not a.dry_run:
            ledger.prune(store.Series())
            done = os.path.join(HERE, "inbox", "merged")
            os.makedirs(done, exist_ok=True)
            os.replace(path, os.path.join(done, os.path.basename(path)))
    return rc


def cmd_audit_patches(series, a):
    """Pending patches read together before any is merged (tools/bib/patchaudit.py)."""
    from . import patchaudit
    print(patchaudit.report(series, a.patches))
    return 0


def cmd_notes_coverage(series, a):
    """The pages the calendar cites for a work against the pages its notes are registered for (tools/bib/notescov.py)."""
    from . import notescov
    for card in a.cards:
        print(notescov.report(card, a.limit))
    return 0


def cmd_loose_dates(series, a):
    """`at` set on month-dated calendar entries from their `when` (tools/bib/loosedates.py): a dry run by default."""
    from . import loosedates
    print(loosedates.run(series, apply=a.apply, listing=a.list))
    return 0


def cmd_stemma(series, a):
    """Each unit's tree of witnesses, from the note's items to the roots (tools/bib/witnesses.py); --leads the open
    upstreams."""
    from . import witnesses, claims
    if a.leads:
        for why, wid, what, where in witnesses.leads():
            print(f"{why:16} {wid}  {what}" + (f"  ({where})" if where else ""))
        return 0
    for eid in a.ids:
        unit = a.unit
        if getattr(a, "part", None):      # a part's number: its units' letters, each printed
            hit = series.get(eid)
            ls = sorted(claims.named_letters(hit[2], a.part) or []) if hit else []
            for L in ls or [None]:
                print("\n".join(witnesses.stemma(series, eid, L)))
            continue
        print("\n".join(witnesses.stemma(series, eid, unit)))
    return 0


def claims_untied(series, a):
    """`./bib claims untied [IDS] [--lower | --reset WHY]`: the entries with some sources tied to a sentence and others to
    none, and their ceiling (claims.py, STYLE 12)."""
    from . import claims
    got = [(e["id"], claims.untied(e)) for _, e in claims.calendar(series) if not a.ids or e["id"] in a.ids]
    got = [x for x in got if x[1]]
    if a.ids:
        for eid, rows in got:
            print(eid, *rows, sep="\n    ")
        return 0
    top = (claims.ceiling() or {}).get("untied")
    n = len(got)
    if a.reset or (a.lower and (top is None or n < top)):
        why = a.reset or "lowered by ./bib claims untied --lower"
        store.dump_yaml({"untied": n, "why": why}, os.path.join(store.ROOT, claims.CEILING), header=[
            "The most calendar entries that may tie some of their sources to a sentence and leave others tied to none",
            "(tools/bib/claims.py, STYLE 12). ./bib check fails above it. Written by ./bib claims untied --lower."])
        top = n
    for eid, _ in got:
        print(eid)
    print(f"{n:,} entries, {sum(len(r) for _, r in got):,} sources tied to none; the ceiling {top if top is None else f'{top:,}'}")
    return 0


def cmd_claims(series, a):
    """Each calendar entry's units and the sources for each (tools/bib/claims.py): show, stats, remap."""
    from . import claims
    if a.what == "stats":
        for k, v in claims.stats(series).items():
            print(f"{v:8,}  {k}")
        return 0
    if a.what == "untied":
        return claims_untied(series, a)
    if a.what == "seed":
        for eid in a.ids:
            hit = series.get(eid)
            m = claims.mechanical(hit[2]) if hit else None
            print(f"# {eid}" + ("" if hit else ": no such entry"))
            if m:
                print(store._emit({"src": m}, 0))
        return 0
    for eid in a.ids:
        hit = series.get(eid)
        if not hit:
            print(f"# {eid}: no such entry")
            continue
        e = hit[2]
        print(f"# {eid}   map: {'by a reader' if e.get('src') else 'mechanical' if claims.mechanical(e) else 'none'}"
              + ("" if not e.get("src") or claims.current(e["src"], e.get("c")) else "   STALE"))
        us = claims.units(e.get("c") or "")
        if e.get("cuts"):                 # the parts, each with its number; the units' letters beside, as labels
            from . import cuts
            for num, idx in cuts.parts(e["c"], e["cuts"]) or []:
                label = claims.LETTERS[idx[0]] + (f"-{claims.LETTERS[idx[-1]]}" if len(idx) > 1 else "")
                print(f"  {num:>3}  ({label})  {' '.join(us[i] for i in idx)}")
        else:
            for k, u in enumerate(us):
                print(f"  {claims.LETTERS[k]:>2}  {u}")
        for row in (e.get("src") or {}).get("rows") or []:
            print(f"   src  {row}")
        pu = claims.public_units(e)                # "Made public:" by part (claims.py, STYLE 10): each item's units
        if any(u is not None for u in pu):
            for (_, _, it), u in zip(claims.public_items(e.get("n")), pu):
                where = "the whole line" if u is None else ", ".join(sorted(u, key=claims.LETTERS.index))
                print(f"   made public  {where}: {it[:70]}")
        text, notes, other = claims.verbose(series, e, inline=a.inline)
        print()
        print(text)
        for i, x in enumerate(notes):
            print(f"  [^{i + 1}] {x}")
        if other:
            print("  " + " ".join(other))
        print()
    return 0


def cmd_reconcile(series, a):
    """Conflicts on a note, two patches' citations joined (tools/bib/notemerge.py): shown; --write applies those with
    no problem, after a person has read them."""
    import difflib
    from . import notemerge
    done = 0
    for sec, e, c, text, probs in notemerge.conflicts(series):
        if a.ids and e["id"] not in a.ids:
            continue
        print(f"== {e['id']} (from {c.get('from')})")
        for line in difflib.unified_diff(notemerge.sentences(e.get("n") or ""), notemerge.sentences(text),
                                         "ours", "proposed", lineterm="", n=0):
            if not line.startswith(("---", "+++", "@@")):
                print("  " + line)
        for p in probs:
            print("  PROBLEM " + p)
        if a.write and not probs:
            e["n"] = text
            e["conflict"] = [x for x in e["conflict"] if x is not c]
            if not e["conflict"]:
                del e["conflict"]
            series.save_section(sec)
            done += 1
    if a.write:
        print(f"{done} notes joined")
    return 0


def cmd_conflicts(series, a):
    n = 0
    for l in series.lists.values():
        for s, e in l.entries():
            for c in e.get("conflict", []):
                n += 1
                print(f"{e['id']}   {line_of(l, s, e['id'])}")
                if "field" in c:
                    print(f"  field {c['field']!r} from {c.get('from')}")
                    for side in ("ours", "theirs", "base"):
                        v = c.get(side)
                        v = plain(" | ".join(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
                                             for x in store.as_list(v))) if v is not None else "(none)"
                        print(f"    {side:6} {v[:300]}")
                else:
                    print(f"  {c.get('kind')} from {c.get('from')}" + (f": of {', '.join(store.as_list(c.get('of')))}" if c.get("of") else ""))
    print(f"{n} conflicts")
    if n:
        print("Resolve: ./bib resolve ID --take ours|theirs|both|base [--field F]; "
              "a duplicate: ./bib combine KEEP DROP, or ./bib resolve ID --take keep; or edit the YAML and delete `conflict:`.")


def cmd_resolve(series, a):
    from .merge import resolve
    print(a.id, resolve(series, a.id, a.take, a.field))


def cmd_combine(series, a):
    from .merge import combine, resolve, Report
    if a.pairs:                          # a list of pairs in one load (Jan. 1, 2027: 31 of them, a minute each alone)
        rows = [x.split("\t")[:2] for x in open(a.pairs, encoding="utf-8").read().splitlines() if x.strip()]
    elif a.keep and a.drop:
        rows = [(a.keep, a.drop)]
    else:
        raise SystemExit("combine KEEP DROP, or combine --pairs FILE (KEEP, a tab, DROP)")
    for keep, drop in rows:
        rep = Report()
        touched = set()
        combine(series, keep, drop, "combine", rep, touched)
        for s in touched:
            series.save_section(s)
        series.invalidate()
        print("\n".join(rep.lines))
        if a.take and (series.get(keep) or (0, 0, {}))[2].get("conflict"):
            print(keep, resolve(series, keep, a.take))
            series.invalidate()


def cmd_tag(series, a):
    from .merge import op_tag, Report
    rep = Report()
    touched = set()
    adds = [t[1:] for t in a.changes if t.startswith("+")]
    rems = [t[1:] for t in a.changes if t.startswith("-")]
    bad = [t for t in a.changes if t[:1] not in "+-"]
    if bad:
        raise SystemExit("write tags as +name or -name")
    for eid in a.ids:
        op_tag(series, {"id": eid, "add": adds, "remove": rems}, "tag", rep, touched)
        series.invalidate()
    for s in touched:
        series.save_section(s)
    print("\n".join(rep.lines))


def cmd_tags(series, a):
    from collections import Counter
    stored, derived = Counter(), Counter()
    for l in series.lists.values():
        if a.list and l.key != a.list:
            continue
        for s, e in l.entries():
            stored.update(e.get("tags", []))
            if a.derived:
                derived.update(t for t in derived_tags(series, l, s, e) if not t.startswith(("section:", "list:")))
    print("stored tags:" if stored else "stored tags: none yet")
    for t, n in sorted(stored.items()):
        print(f"  {t}  {n}")
    if a.derived:
        print("derived tags:")
        for t, n in sorted(derived.items()):
            print(f"  {t}  {n}")


WORKS_HELP = """The works catalogue (works/*.yaml; tools/bib/works.py).

  ./bib works list [-t ATTR]... [--any ATTR]... [--not ATTR]... [--sort author|year|title|id] [--limit N]
        the cards answering every -t, at least one --any, and no --not. ATTR is a stored tag (topic:berlin) or a
        worked-out one: in:kja, section:vn.II.C.1, author:logevall, year:1991, pub:1990s, kind:film,
        form:verbatim; 'in:' alone is any list, 'section:vn.II.C*' a prefix. Tags pass down from containers.
  ./bib works show ID...         a card, its citation, and every place it is listed
  ./bib works where ID           the places only
  ./bib works tag ID... +TAG -TAG
  ./bib works set ID FIELD=VALUE ...   change a card's field (title=..., year=..., n=...; FIELD= to remove it)
  ./bib works attrs              the attributes in use, with counts
  ./bib works new --author "A[; B]" --title "T: S" --year Y [--editor E] [--n NOTE] [--kind K] [--force --why W]
                                 a new card, under a lock: refused, naming the card, where one already matches the
                                 first author and main title (a reader makes the card before citing: R53)
  ./bib works adopt ID... | --all   an entry citing works as text (c): make the cards (or find them), point to them
  ./bib works combine KEEP DROP  one work on two cards: fold DROP into KEEP (DROP stays an alias; listings, notes,
                                 [[w.…]] links and containers follow)
  ./bib works inventory          rewrite notes/works-inventory.md
  ./bib works unprocured [--top N]   rewrite notes/proposals/most-cited-unprocured.csv (the cited works no record
                                 shows on hand; tools/bib/unprocured.py), and print the first N (20)
  ./bib works WORDS              every entry whose title or person matches, the old search
"""


def cmd_works(series, a):
    from . import works
    args = list(a.args)
    if not args:
        raise SystemExit(WORKS_HELP)
    cmd, rest = args[0], args[1:]
    cat = series.works
    if cmd == "list":
        opts = {"-t": [], "--any": [], "--not": []}
        sort, limit, i = "author", None, 0
        while i < len(rest):
            k = rest[i]
            if k in opts:
                opts[k].append(rest[i + 1]); i += 2
            elif k == "--sort":
                sort = rest[i + 1]; i += 2
            elif k == "--limit":
                limit = int(rest[i + 1]); i += 2
            else:
                raise SystemExit(f"works list: unknown option {k}")
        hits = sorted(works.query(series, opts["-t"], opts["--any"], opts["--not"]), key=works.sort_key(series, sort))
        for cid in hits[:limit]:
            print(works.line(series, cid))
        print(f"{len(hits)} cards")
        return
    if cmd in ("show", "where"):
        for cid in rest:
            card = cat.get(cid)
            if card is None:
                print(f"# {cid}: no such card")
                continue
            if cmd == "show":
                print(f"# {cat.file_of.get(card['id'])}   {plain(cat.render(card['id']))}")
                print(store._emit([works.order(card)], 0))
            for l, s, e in works.where(series).get(card["id"], []):
                print(f"  {l.abbr} {s.code}  {e['id']}   {line_of(l, s, e['id'])}")
            print()
        return
    if cmd == "tag":
        ids = [x for x in rest if x[:1] not in "+-"]
        adds = [x[1:] for x in rest if x.startswith("+")]
        rems = [x[1:] for x in rest if x.startswith("-")]
        for cid in ids:
            card = cat.get(cid)
            if card is None:
                raise SystemExit(f"{cid}: no such card")
            tags = [t for t in store.as_list(card.get("tags")) if t not in rems]
            tags += [t for t in adds if t not in tags]
            if tags:
                card["tags"] = tags
            else:
                card.pop("tags", None)
            cat.save(card["id"])
            print(f"{card['id']}: {' '.join(tags) or 'no tags'}")
        return
    if cmd == "set":
        card = cat.get(rest[0]) if rest else None
        if card is None:
            raise SystemExit("works set ID FIELD=VALUE ...")
        for kv in rest[1:]:
            k, _, v = kv.partition("=")
            if k in ("author", "editor", "translator", "director", "tags", "aliases"):
                v = [x.strip() for x in v.split(";") if x.strip()] if v else None
            if v in (None, "", []):
                card.pop(k, None)
            else:
                card[k] = v
        cat.save(card["id"])
        print(f"{card['id']}: {plain(works.render(card))}")
        return
    if cmd == "attrs":
        from collections import Counter
        n = Counter({k: len(v) for k, v in works.index(series).items()})
        for k, v in sorted(n.items()):
            print(f"  {k}  {v}")
        return
    if cmd == "adopt":
        targets = []
        for l in series.lists.values():
            for s_, e in l.entries():
                if "--all" in rest or e["id"] in rest:
                    targets.append((l, s_, e))
        done = works.adopt(series, targets)
        secs = {id(s_): s_ for l, s_, e in targets if any(d[0] == e["id"] for d in done)}
        for s_ in secs.values():
            series.save_section(s_)
        cat.save()
        for eid, ids, new in done:
            print(f"{eid}: {' '.join(ids)}" + (f"   (new: {' '.join(new)})" if new else ""))
        print(f"{len(done)} entries adopted")
        return
    if cmd == "new":
        # A card a reader makes before citing a work (the owner, Nov. 5, 2026: a card first, never conflicting pointers):
        # under a lock, the catalogue re-read; a card already matching the first author and the main title is named
        # and nothing written (--force to write all the same, with the reason in --why).
        import fcntl
        f, i, why = {}, 0, None
        while i < len(rest):
            k = rest[i].lstrip("-")
            v = rest[i + 1] if i + 1 < len(rest) else ""
            if k in ("author", "editor", "translator", "director"):
                f[k] = [x.strip() for x in v.split(";") if x.strip()]
            elif k in ("title", "year", "n", "journal", "vol", "page", "link", "in", "online", "kind", "paren", "c"):
                f[k] = v
            elif k == "why":
                why = v
            elif k == "force":
                f["_force"] = True; i -= 1
            else:
                raise SystemExit(f"works new: unknown option {rest[i]}")
            i += 2
        if not (f.get("title") or f.get("c")):
            raise SystemExit('works new --author "Given Surname[; ...]" --title "Title: Subtitle" --year 1989 [--n note]')
        os.makedirs(os.path.join(store.ROOT, "works"), exist_ok=True)
        with open(os.path.join(store.ROOT, "works", ".lock"), "w") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            fresh = works.Catalogue()
            hits = works.likely_same(fresh, f)
            if hits and not f.get("_force"):
                for h in hits:
                    print(f"{h}   {plain(fresh.render(h))}")
                raise SystemExit("works new: a card already matches (above): cite it; --force --why '...' if it is another work")
            card = {k: v for k, v in f.items() if not k.startswith("_")}
            card["id"] = works.new_id((works.fields_of(card["c"]) or card) if card.get("c") and not card.get("title") else card,
                                      set(fresh.cards) | set(fresh.alias))
            if f.get("_force") and not why:
                raise SystemExit("works new --force: say why it is another work (--why '...')")
            fresh.cards[card["id"]] = card
            fresh.file_of[card["id"]] = f"{works.letter(card['id'])}.yaml"
            fresh.save(card["id"])
        print(f"{card['id']}   {plain(works.render(card))}")
        return
    if cmd == "combine":
        if len(rest) != 2:
            raise SystemExit("works combine KEEP DROP")
        # under the works lock, the catalogue re-read, and only the card files the fold touches written (Nov. 18,
        # 2026: a whole-catalogue save here could overwrite cards other readers were writing at the same moment)
        import fcntl
        with open(os.path.join(store.ROOT, "works", ".lock"), "w") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            series = store.Series()
            cat = series.works
            k, d = cat.get(rest[0]), cat.get(rest[1])
            if k is None or d is None:
                raise SystemExit(f"works combine: no card {rest[0] if k is None else rest[1]}")
            drop_file = cat.file_of.get(d["id"])
            pointing = [c["id"] for c in cat.cards.values()
                        if any(c.get(f) == d["id"] for f in ("in", "edition_of", "translates"))]
            for s_ in works.combine(series, rest[0], rest[1]):
                series.save_section(s_)
            for cid in {k["id"], *pointing}:
                cat.save(cid)
            if drop_file and drop_file != cat.file_of.get(k["id"]):
                left = [c for c in cat.cards.values() if cat.file_of.get(c["id"]) == drop_file]
                if left:
                    cat.save(left[0]["id"])
        print(f"{rest[1]} -> {rest[0]}: {plain(cat.render(rest[0]))}")
        return
    if cmd == "unprocured":
        from . import unprocured
        top = int(rest[rest.index("--top") + 1]) if "--top" in rest else 20
        rows, cited, have, _ = unprocured.unprocured(series)
        for r in rows[:top]:
            print(f"{r[0]:5}  {r[1]:4} {r[2]:5}  {r[5]}   {r[6][:90]}")
        path, said = unprocured.write(series, rows=(rows, cited, have))
        print(said or "no notes/proposals/ here: nothing written")
        return
    if cmd == "inventory":
        path = os.path.join(store.ROOT, "notes", "works-inventory.md")
        from .mdwrap import unwrap
        open(path, "w", encoding="utf-8").write(unwrap(works.inventory(series)))
        print(f"wrote {path}")
        return
    a.query = args
    return cmd_works_find(series, a)


def cmd_works_find(series, a):
    """Where a title or a person appears across the series."""
    from .build import Linker
    linker = Linker(series)
    q = store.fold(" ".join(a.query))
    hits = []
    for l in series.lists.values():
        for s, e in l.entries():
            titles = linker.refs.full_titles(e)
            names = [k for k, _ in linker.refs.name_keys(e["s"])] if linker.refs.is_person(l, s, e) else []
            notes = store.fold(plain(e.get("n") or ""))
            how = None
            if any(q in t for t in titles) or any(q in n for n in names):
                how = "entry"
            elif q in notes or any(q in store.fold(plain(c)) for c in store.as_list(e.get("c"))):
                how = "cited"
            if how:
                hits.append((how, l, s, e))
    for how, l, s, e in sorted(hits, key=lambda h: h[0] != "entry"):
        print(f"{how:6} {l.abbr:9} {s.code or s.id:8} {e['id']}\n       {snippet(l, e, 100)}")
    print(f"{len(hits)} places")


def cmd_new_id(series, a):
    l = resolve_list(series, a.list)
    base = f"{l.key}." + ".".join(store.slug(x, 6) for x in a.words)
    from . import ledger                 # an id another reader has claimed in the ledger is taken too
    claimed = {r["id"] for r in ledger.rows()}
    eid, n = base, 2
    while series.get(eid) or eid in claimed:
        eid, n = f"{base}-{n}", n + 1
    print(eid)


def published_path():
    return os.path.join(HERE, "published.yaml")


def publish_state(series):
    from . import build
    rec = store.load_yaml(published_path()) if os.path.exists(published_path()) else {}
    rec = rec or {}
    out = {}
    for key in list(series.lists) + ["series"]:
        p = os.path.join(build.OUT, f"{key}.html")
        if not os.path.exists(p):
            out[key] = "not built"
            continue
        h = hashlib.sha1(open(p, "rb").read()).hexdigest()[:12]
        out[key] = "current" if (rec.get(key) or {}).get("hash") == h else "changed"
    return out


def cmd_publish_plan(series, a):
    st = publish_state(series)
    rec = (store.load_yaml(published_path()) if os.path.exists(published_path()) else {}) or {}
    for key, state in st.items():
        url = series.data["compiled_artifact"] if key == "series" else series.lists[key].meta.get("artifact")
        last = (rec.get(key) or {}).get("date", "never")
        url = url or "(no artifact yet: publish without a url, then put the new URL in series.yaml)"
        print(f"{key:6} {state:9} build/{key}.html -> {url}   (last recorded publish: {last})")
    print("\nAfter publishing a page with the Artifact tool, record it: ./bib mark-published KEY")


def cmd_mark_published(series, a):
    import datetime
    from . import build
    rec = (store.load_yaml(published_path()) if os.path.exists(published_path()) else {}) or {}
    for key in a.keys:
        p = os.path.join(build.OUT, f"{key}.html")
        h = hashlib.sha1(open(p, "rb").read()).hexdigest()[:12]
        rec[key] = {"hash": h, "date": datetime.date.today().isoformat()}
        print(f"{key}: recorded {h}")
    store.dump_yaml(rec, published_path(), header=["Hash of each build/ page as last published. Written by ./bib mark-published."])


def cmd_setup(series, a):
    import subprocess
    cmd = "python3 tools/bibcli.py git-merge %O %A %B %P"
    subprocess.run(["git", "config", "merge.bib.name", "bib entry-level merge"], cwd=HERE, check=True)
    subprocess.run(["git", "config", "merge.bib.driver", cmd], cwd=HERE, check=True)
    print("registered the entry-level merge driver for lists/*/*.yaml, works/*.yaml and sources/witnesses/*.yaml (see .gitattributes)")


def cmd_git_merge(a):
    from .merge import git_merge_driver
    return git_merge_driver(a.base, a.ours, a.theirs, a.name or "")


def cmd_import(a):
    from . import importer
    importer.run(a.path, force=a.force)
    print("imported; run ./bib check and ./bib build")


def cmd_readme(series, a):
    from . import readme
    return readme.run(series, check=a.check)


# ---------------------------------------------------------------- entry point

def main(argv=None):
    p = argparse.ArgumentParser(prog="bib", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="lists, counts, conflicts, inbox, stale pages")
    x = sub.add_parser("readme", help="rewrite README.md's calendar pages and counts (--check: say if stale, exit 1)")
    x.add_argument("--check", action="store_true")
    x = sub.add_parser("outline", help="a list's sections and the files that hold them")
    x.add_argument("list")
    x = sub.add_parser("find", help="search entries; prints id, file:line, and a one-line summary")
    x.add_argument("terms", nargs="*", help="words that must all appear (accents and case ignored)")
    x.add_argument("--list", "-l")
    x.add_argument("--section", "-s", help="section code or id, e.g. II.D or apr")
    x.add_argument("--tag", "-t", action="append", help="stored or derived tag; 'thread:' matches any thread. Repeatable")
    x.add_argument("--thread")
    x.add_argument("--since", help="calendar date, e.g. 1961-04")
    x.add_argument("--until")
    x.add_argument("--limit", type=int, default=60)
    x.add_argument("--ids", action="store_true", help="print ids only")
    x = sub.add_parser("show", help="full YAML of entries, with rev, tags, and backlinks")
    x.add_argument("ids", nargs="+")
    sub.add_parser("links", help="links between the built pages whose anchors are missing")
    x = sub.add_parser("pages", help="every built page's size against the budget (pages.yaml); --plan writes the splits")
    x.add_argument("--plan", action="store_true", help="write the proposed splits (pages.yaml, lists/cal/list.yaml)")
    x.add_argument("--all", action="store_true", help="list the forwarding stubs too")
    sub.add_parser("audit-cal", help="the calendar's entries against the brief: writes notes/calendar-audit.md")
    x = sub.add_parser("check", help="lint the store; exit 1 on errors")
    x.add_argument("--list", "-l")
    x.add_argument("--quiet", "-q", action="store_true", help="errors only")
    x.add_argument("--limit", type=int)
    x = sub.add_parser("build", help="write build/<key>.html and build/series.html")
    x.add_argument("which", nargs="?", help="a list key, or 'series', 'threads', 'places' ...; default all")
    x.add_argument("--force", action="store_true", help="no check first")
    x.add_argument("--resume", action="store_true", help="skip the stages a build on the same inputs finished, "
                   "and the check where one passed on them (tools/bib/runstate.py)")
    x = sub.add_parser("prcheck", help="the steps before a pull request (S17): tidy --check, readme --check, check, build, the "
                       "tests beside them, pages, links; run again, it starts at the first step not passed on the same inputs")
    x.add_argument("--status", action="store_true", help="what is on record; nothing run")
    x.add_argument("--fresh", action="store_true", help="drop the record and the build's, and run every step")
    x = sub.add_parser("tidy", help="every permanent cleanup script over the calendar, in order (tools/tidy.py)")
    x.add_argument("--check", action="store_true", help="exit 1 where one still found work")
    x.add_argument("--only", help="NAME,NAME: some of them")
    x = sub.add_parser("hearings", help="the printed nomination hearings: all | open (a name only, for the hand file)")
    x.add_argument("action", nargs="?", choices=["all", "open"], default="all")
    x = sub.add_parser("executive", help="the Executive Branch roster: check | who NAME | names [cal|part3|daybook] | sources [all]")
    x.add_argument("action", choices=["check", "who", "names", "sources"])
    x.add_argument("args", nargs="*")
    for cmd in ("names", "lives"):       # 'lives', the old name
        x = sub.add_parser(cmd, help="names: a name entry for each person named ('Humphrey, Hubert H.')")
        x.add_argument("names", nargs="*")
        x.add_argument("--site", help="base url for links to the other pages (for a copy read off the site)")
        x.add_argument("--out", help="write here instead of build/names.html")
    x = sub.add_parser("merge", help="apply patch files (see CLAUDE.md for the format)")
    x.add_argument("patches", nargs="+")
    x.add_argument("--dry-run", "-n", action="store_true")
    x.add_argument("--archive", action="store_true", help="move applied patches to inbox/merged/")
    x.add_argument("--auto", action="store_true", help="rolling merge: patch-check, apply, deferred ops, ledger "
                   "pruned, clean joins, archive; stops at an error (tools/bib/addops.py, volume memo §6)")
    x.add_argument("--legacy", action="store_true", help="with --auto: a patch written before the ledger")
    x = sub.add_parser("patch-check", help="a patch held to the rules before it is handed in (tools/bib/patchcheck.py)")
    x.add_argument("patches", nargs="+")
    x.add_argument("--legacy", action="store_true", help="a patch written before the ledger: an unclaimed add warns")
    x = sub.add_parser("fields", help="R25a: a clock time, a loose date's position or a place in an entry without its "
                       "field (tools/bib/fields.py): fields ID... | fields --patch P...")
    x.add_argument("ids", nargs="*")
    x.add_argument("--patch", nargs="+")
    x = sub.add_parser("dupes", help="the likely duplicates: entries of the day and a day either side sharing a thread, "
                       "a name, a place or words: dupes ID|PATCH... (tools/bib/dupes.py)")
    x.add_argument("what", nargs="*", metavar="ID|PATCH")
    x.add_argument("--tally", action="store_true", help="how many of the pairs patch-check marked were one event, by score")
    x = sub.add_parser("ledger", help="the ledger of new entries: add DATE THREAD ID WORDS PATCH | find DATE | drop PATCH ID... | prune")
    x.add_argument("what", choices=["add", "find", "drop", "prune"])
    x.add_argument("args", nargs="*")
    x.add_argument("--until")
    x.add_argument("--thread")
    x = sub.add_parser("readers", help="the two readers of one source: setup SOURCE | merge SOURCE | drop SOURCE (tools/bib/readers.py)")
    x.add_argument("what", choices=["setup", "merge", "drop"])
    x.add_argument("source")
    x.add_argument("--dir", help="where the trees go (default $BIB_READERS_DIR, or readers/ beside the repository)")
    x.add_argument("--one", action="store_true", help="setup: one worktree, for one Sonnet reader")
    x.add_argument("--commit", default="HEAD", help="setup: the commit both trees start from")
    x.add_argument("--dry-run", action="store_true", help="merge: print the plan, write nothing")
    x.add_argument("--force", action="store_true", help="drop: even if not merged")
    x = sub.add_parser("assign", help="an agent's brief and assignment, one sheet: assign reader|auditor|merger|job NAME ... "
                       "(tools/bib/assign.py; S12)")
    x.add_argument("role", choices=["reader", "auditor", "merger", "job"])
    x.add_argument("name", help="the run: it names the sheet, the patch and the tree")
    x.add_argument("--source", nargs=3, action="append", metavar=("CARD", "COPY", "PAGES"), help="reader, auditor: a source")
    x.add_argument("--tree", help="a tree already made; without it, a reader's is made")
    x.add_argument("--patch", action="append", help="auditor, merger: a patch, in merge order")
    x.add_argument("--note", help="auditor: the reader's book-check file")
    x.add_argument("--job")
    x.add_argument("--inputs")
    x.add_argument("--output")
    x.add_argument("--others", default="", help="the other runs on the same days, commas between")
    x.add_argument("--owner", help="a file with the owner's words on this run, whole paragraphs from rules/owner-words/")
    x.add_argument("--dir", help="where trees and sheets go (default $BIB_READERS_DIR, or readers/ beside the repository)")
    x.add_argument("--day", help="reader: the day in the patch's name (default today)")
    x.add_argument("--commit", default="HEAD", help="reader: the commit the tree starts from")
    x = sub.add_parser("plan-readers", help="works grouped by the entries they share, a group a reader (tools/bib/planreaders.py)")
    x.add_argument("cards", nargs="+")
    x.add_argument("--min", type=int, default=10)
    x = sub.add_parser("audit-patches", help="pending patches read together before merging: overlaps, collisions")
    x.add_argument("patches", nargs="+")
    x = sub.add_parser("claims", help="each calendar entry's units and their sources: show IDS [--inline], stats, seed IDS, untied")
    x.add_argument("what", choices=["show", "stats", "seed", "untied"])
    x.add_argument("ids", nargs="*")
    x.add_argument("--inline", action="store_true")
    x.add_argument("--write", action="store_true")
    x.add_argument("--lower", action="store_true", help="untied: bring the ceiling down to the count")
    x.add_argument("--reset", metavar="WHY", help="untied: set the ceiling to the count, up or down, with the reason")
    x = sub.add_parser("notes-coverage", help="pages a work is cited for with no notes registered: notes-coverage CARD...")
    x.add_argument("cards", nargs="+")
    x.add_argument("--limit", type=int, default=60)
    x = sub.add_parser("loose-dates", help="set at: on month-dated calendar entries from their when (dry run; --apply)")
    x.add_argument("--apply", action="store_true")
    x.add_argument("--list", action="store_true", help="name the entries left for a reader")
    x = sub.add_parser("stemma", help="each unit's witnesses to the roots: stemma ID... [--unit B]; --leads")
    x.add_argument("ids", nargs="*")
    x.add_argument("--unit")
    x.add_argument("--part", help="a part's number (./bib claims show ID prints them)")
    x.add_argument("--leads", action="store_true")
    x = sub.add_parser("reconcile", help="conflicts on a note: two patches' citations joined, shown; --write applies")
    x.add_argument("ids", nargs="*")
    x.add_argument("--write", action="store_true")
    sub.add_parser("conflicts", help="list unresolved conflicts")
    x = sub.add_parser("resolve", help="settle an entry's conflicts")
    x.add_argument("id")
    x.add_argument("--take", required=True, choices=["ours", "theirs", "both", "base", "keep"])
    x.add_argument("--field")
    x = sub.add_parser("combine", help="fold duplicate DROP into KEEP (DROP's id becomes an alias)")
    x.add_argument("keep", nargs="?")
    x.add_argument("drop", nargs="?")
    x.add_argument("--pairs", metavar="FILE", help="a list: KEEP, a tab, DROP on each line")
    x.add_argument("--take", choices=["ours", "theirs", "both"], help="settle what the two disagree on: ours is KEEP's")
    x = sub.add_parser("tag", help="add or remove stored tags: ./bib tag ID... +topic:space -todo")
    x.add_argument("ids", nargs="+", help="entry ids, then +tag/-tag")
    x = sub.add_parser("tags", help="the tag vocabulary in use")
    x.add_argument("--list", "-l")
    x.add_argument("--derived", action="store_true")
    x = sub.add_parser("works", help="the works catalogue: list | show | where | tag | set | attrs | inventory | WORDS",
                       description=WORKS_HELP, formatter_class=argparse.RawDescriptionHelpFormatter)
    x.add_argument("args", nargs=argparse.REMAINDER)
    x = sub.add_parser("new-id", help="suggest an unused id: ./bib new-id cal 1961-10-27 berlin-and-vienna")
    x.add_argument("list")
    x.add_argument("words", nargs="+")
    sub.add_parser("publish-plan", help="which built pages differ from what was last published, and where they go")
    x = sub.add_parser("mark-published", help="record that build/KEY.html was published")
    x.add_argument("keys", nargs="+")
    sub.add_parser("setup", help="register the git merge driver in this clone")
    x = sub.add_parser("git-merge", help=argparse.SUPPRESS)
    x.add_argument("base"); x.add_argument("ours"); x.add_argument("theirs"); x.add_argument("name", nargs="?")
    x = sub.add_parser("import", help="(re)build the store from a compiled HTML page")
    x.add_argument("path")
    x.add_argument("--force", action="store_true")

    a = p.parse_args(argv)
    try:
        return _run(a)
    except store.DataError as x:         # a data file that does not load: its message, exit 1 (as a SystemExit did)
        print(x, file=sys.stderr)
        return 1


def quietly(make):
    """make() with Python's collector of unreachable cycles held off, and what it made set aside from it: the series is
    a million small objects that all stay, and the collector would go through them again and again as they are made."""
    import gc
    on = gc.isenabled()
    gc.disable()
    try:
        got = make()
        gc.freeze()
        return got
    finally:
        if on:
            gc.enable()


def _run(a):
    if a.cmd == "git-merge":
        return cmd_git_merge(a)
    if a.cmd == "import":
        return cmd_import(a)
    if a.cmd == "readers":
        from . import readers
        return readers.main(a)
    if a.cmd == "assign":
        from . import assign
        return assign.main(a)
    if a.cmd == "tag":
        a.changes = [t for t in a.ids if t[:1] in "+-"]
        a.ids = [t for t in a.ids if t[:1] not in "+-"]
    if a.cmd in ("check", "build", "prcheck"):   # the inputs' fingerprint before they are read (runstate.py)
        from . import runstate
        a.fingerprint, a.context = runstate.fingerprint(), runstate.context()       # (context: sheets.py, STYLE 3)
    if a.cmd == "prcheck":               # the series read only if a step needs it
        sys.stdout.reconfigure(line_buffering=True)
        return cmd_prcheck(store.Series, a) or 0
    if a.cmd == "new-id" or a.cmd == "ledger" and a.what == "add":      # these ask only which ids are taken (ids.py)
        from . import ids
        series = ids.Ids()
    elif a.cmd == "tidy":                # each of its scripts reads the files itself
        return cmd_tidy(None, a)
    else:
        series = quietly(store.Series)
    fn = globals()["cmd_" + a.cmd.replace("-", "_")]
    return fn(series, a) or 0


if __name__ == "__main__":
    sys.exit(main())
