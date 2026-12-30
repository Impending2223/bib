"""The passes a script can make over the calendar, run after every merge, in one command (the owner's notes of Dec. 29,
2026, "the solutions to them that would be least costly in compute (i.e., mechanical or algorithmic solutions"; most of
the faults they name were faults a script already mended, last run before the entries came in).

    python3 -I tools/after_merge.py                 every pass, in order; what each changed
    python3 -I tools/after_merge.py --check         the same, and an exit code of 1 where any pass changed something
    python3 -I tools/after_merge.py --only NAME,…   some of them

STYLE
 1. A pass is a row of PASSES: its name, its command (which writes), and what it does. It must be safe to run at any time and
    change nothing on a second run; a pass whose output a reader must look over first is no row here.
 2. What a pass changed is counted by the calendar's files (their bytes before and after) and by lines, so that a pass
    need not say. A pass that fails is reported and the rest go on; the exit code is then 2.
 3. --check is for the end of a run of merges and for ./bib prcheck: a pass that still finds work was not run.
 4. The order: the text's form first (forms, dashes, titles), then what is read from the text (laws, names, places,
    threads).
"""
import glob
import hashlib
import os
import subprocess
import sys
import time

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PASSES = [
    ("forms", ["tools/calforms.py"], "citation forms (tools/bib/citeform.py)"),
    ("dashes", ["tools/works/endash.py"], "en dashes in ranges"),
    ("titles", ["tools/cites/title_case.py", "--write"], "titles in title case"),
    ("citeblocks", ["tools/citeblocks.py"], "\"as in\" cites, other lists' references, the Church reports by card"),
    ("told-apart", ["tools/told_apart.py", "--write"], "\"told apart\" and the like out of the lines"),
    ("laws", ["tools/statutes/cite_laws.py", "--write"], "public laws' pages in the Statutes"),
    ("offices", ["tools/names/offices.py", "--write"], "a person named by the office alone"),
    ("places", ["tools/places/about.py"], "the places a line names, implies or addresses"),
    ("threads", ["tools/threads/by_words.py"], "threads an entry's words call for"),
]


def state():
    out = {}
    for f in glob.glob(os.path.join(ROOT, "lists", "cal", "*.yaml")) + glob.glob(os.path.join(ROOT, "sources", "*.yaml")):
        with open(f, "rb") as h:
            b = h.read()
        out[f] = (hashlib.sha1(b).digest(), {hash(x) for x in b.split(b"\n")})
    return out


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else None
    bad, changed, was = [], [], state()
    for name, cmd, what in PASSES:
        if only and name not in only:
            continue
        t = time.time()
        r = subprocess.run([sys.executable, "-I", *cmd], cwd=ROOT, capture_output=True, text=True)
        now = state()
        files = [f for f in now if f not in was or now[f][0] != was[f][0]]
        lines = sum(len(now[f][1] - (was.get(f) or (0, set()))[1]) for f in files)
        was = now
        print(f"{name:11} {len(files):4} files {lines:6} lines  {time.time() - t:5.0f} s  {what}", flush=True)
        if r.returncode:
            bad.append(name)
            print("  FAILED: " + (r.stderr.strip().split("\n") or [""])[-1][:300])
        elif files:
            changed.append(name)
    if bad:
        return 2
    if changed and "--check" in a:
        print("not up to date: " + ", ".join(changed) + " (commit what they wrote)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
