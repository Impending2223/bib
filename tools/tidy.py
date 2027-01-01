"""Every permanent cleanup script, over the whole calendar, in one command: `./bib tidy`. Run before every pull request
that changes entries, or a register or table the scripts read; `./bib prcheck` runs it first, and fails where it still
found work (the owner, Dec. 29, 2026: "Yes to your script timing recommendation").

    ./bib tidy                 every pass, in order; what each changed
    ./bib tidy --check         the same, and an exit code of 1 where any pass changed something
    ./bib tidy --only NAME,…   some of them, one of APART among them

STYLE
 1. A pass is a row of PASSES: its name, its command (which writes), and what it does. It must be safe to run at any time and
    change nothing on a second run. A one-time repair is no row here (tools/told_apart.py: `./bib patch-check` refuses
    the words instead, patchcheck.py, STYLE 22).
 2. A new pass, or one whose rules have changed, goes in APART until a sample of what it changes has been read; then in
    PASSES, with the sample's error rate in notes/toolkit-2026-12-30.md. APART runs only by --only.
 3. What a pass changed is counted by the files of lists/, works/ and sources/ (their bytes before and after) and by lines, so that a pass
    need not say. A pass that fails is reported and the rest go on; the exit code is then 2.
 4. The order: the text's form first (forms, dashes, titles), then what is read from the text (laws, names, places). The
    first three are made as an entry is written, too (citeform.py, STYLE 2); here they reach the other lists, the cards,
    and entries no save has touched since a form was added.
 5. What a pass mends, `./bib check` does not warn of (proposal G, adopted by the owner on Dec. 31, 2026). On that day no
    pass found work, and check had 28,574 warnings: none of those is a pass's to mend.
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
    ("repeats", ["tools/docreads/doc_repeats.py", "--write"], "parentheses that repeat the document's citation"),
    ("laws", ["tools/statutes/cite_laws.py", "--write"], "public laws' pages in the Statutes"),
    ("offices", ["tools/names/offices.py", "--write"], "a person named by the office alone"),
    ("places", ["tools/places/about.py"], "the places a line names, implies or addresses"),
]
APART = [                                   # STYLE 2
    ("threads", ["tools/threads/by_words.py"], "threads an entry's words call for"),
]


WRITTEN = (("lists", "*"), ("works",), ("sources",))          # where the passes write (STYLE 3)


def state():
    out = {}
    for f in [f for at in WRITTEN for f in glob.glob(os.path.join(ROOT, *at, "*.yaml"))]:
        with open(f, "rb") as h:
            b = h.read()
        out[f] = (hashlib.sha1(b).digest(), {hash(x) for x in b.split(b"\n")})
    return out


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else None
    bad, changed, was = [], [], state()
    if only and only - {p[0] for p in PASSES + APART}:
        print("no such pass: " + ", ".join(sorted(only - {p[0] for p in PASSES + APART})))
        return 2
    for name, cmd, what in [p for p in PASSES + APART if p[0] in only] if only else PASSES:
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
