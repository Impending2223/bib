"""STYLE: the model trials' runs (work/proposals/model-trials.md, sections 3 and 8): a git worktree for each arm
and list, the agents' prompts, and the patches saved before and after the audit.

    python3 tools/workflow/modeltrial.py base [COMMIT]        record the commit every tree starts from (default HEAD)
    python3 tools/workflow/modeltrial.py setup ARM LIST       make the tree /home/user/trials/<code>-<list>
    python3 tools/workflow/modeltrial.py prompt reader|auditor ARM LIST     print the agent's whole prompt
    python3 tools/workflow/modeltrial.py save reader|audited ARM LIST       copy the run's work into notes/model-trial/
    python3 tools/workflow/modeltrial.py report ARM LIST FILE  put the reader's report (its last message) in the tree
    python3 tools/workflow/modeltrial.py blind ARM LIST       list words that name a model in the reader's work
    python3 tools/workflow/modeltrial.py drop ARM LIST        remove the tree (after `save audited`)
    python3 tools/workflow/modeltrial.py status               every arm and list: tree, saved stages

1. The arms (ARMS): hs (Haiku reads, Sonnet audits), ho (Haiku, Opus), ss (Sonnet, Sonnet), so (Sonnet, Opus, the
   baseline), so2 (the baseline again, on one list). An agent never sees an arm's name: its tree, its patch and its
   prompt carry only the arm's code (CODES), a letter that says nothing of the models. The table of codes is
   notes/model-trial/arms.tsv, which is not in any tree (the trees start from the base commit, made before it).
2. The lists: notes/frus-reading/1961-09-<LIST>.tsv. Every tree starts from the same commit (notes/model-trial/
   base.txt), with its own inbox/, ledger (inbox/new-entries.tsv), people register and book-checks, so no arm sees
   another's work (`./bib dupes` and the ledger read only their own tree).
3. The prompt is the role brief, whole, from the base commit, and the assignment in the brief's own fixed form
   (S12): sources, the patch and its `by:` line, others at work. The auditor's assignment is the same in every arm
   but for the code and the paths; it never names the reader's model.
4. The reader's report, its last message to the session, goes into the tree as notes/book-checks/report-<name>.md
   (`report`), where the auditor's assignment names it, the same way in every arm.
5. `save reader` runs before the audit begins: it copies the patch, the book-check file, the witnesses, and the
   tree's whole diff against the base (`git diff`, new files included) to notes/model-trial/<arm>/<list>/reader/.
   `save audited` does the same after the audit, into .../audited/, with the audit note. A stage already saved is
   not overwritten.
6. `blind` prints each line of the reader's patch, book-check and report that names a model (Haiku, Sonnet, Opus),
   so the session can strike the word before the audit; nothing else is changed.
"""
import csv
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import store  # noqa: E402

ROOT = store.ROOT
TRIALS = os.environ.get("MODELTRIAL_TREES", "/home/user/trials")
OUT = os.path.join(ROOT, "notes", "model-trial")
DATE = "2026-12-16"  # the date in the patches' names: the night the trials run, Pacific time

ARMS = {"hs": ("haiku", "sonnet"), "ho": ("haiku", "opus"), "ss": ("sonnet", "sonnet"),
        "so": ("sonnet", "opus"), "so2": ("sonnet", "opus")}
CODES = {"hs": "k", "ho": "m", "ss": "r", "so": "v", "so2": "w"}
MODEL_WORDS = re.compile(r"\b(haiku|sonnet|opus)\b", re.I)


def code(arm):
    if arm not in ARMS:
        sys.exit("no such arm: %s (one of %s)" % (arm, ", ".join(ARMS)))
    return CODES[arm]


def name(arm, lst):
    return "frus-1961-09-%s-%s" % (lst, code(arm))


def tree(arm, lst):
    return os.path.join(TRIALS, "%s-%s" % (code(arm), lst))


def patch_rel(arm, lst):
    return "inbox/%s-%s.yaml" % (DATE, name(arm, lst))


def bookcheck_rel(arm, lst):
    return "notes/book-checks/%s.md" % name(arm, lst)


def report_rel(arm, lst):
    return "notes/book-checks/report-%s.md" % name(arm, lst)


def audit_rel(arm, lst):
    return "notes/book-checks/audit-%s.md" % name(arm, lst)


def listfile(lst):
    return os.path.join(ROOT, "notes", "frus-reading", "1961-09-%s.tsv" % lst)


def base():
    p = os.path.join(OUT, "base.txt")
    if not os.path.exists(p):
        sys.exit("no base: run `modeltrial.py base` first")
    with open(p) as f:
        return f.read().split()[0]


def git(*args, cwd=ROOT, check=True):
    return subprocess.run(["git"] + list(args), cwd=cwd, check=check, capture_output=True, text=True).stdout


def write_arms():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "arms.tsv"), "w") as f:
        f.write("arm\tcode\treader\tauditor\n")
        for a, (r, au) in ARMS.items():
            f.write("%s\t%s\t%s\t%s\n" % (a, CODES[a], r, au))


def list_days(lst):
    with open(listfile(lst), newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    days = sorted({r["date"][:10] for r in rows})
    return rows, days[0], days[-1]


def span(lst):
    _, a, b = list_days(lst)
    a, b = int(a[8:]), int(b[8:])
    return "Sept. %d" % a if a == b else "Sept. %d-%d" % (a, b)


def assignment(role, arm, lst):
    rows, _, _ = list_days(lst)
    t = tree(arm, lst)
    pr, bc = patch_rel(arm, lst), bookcheck_rel(arm, lst)
    lrel = "notes/frus-reading/1961-09-%s.tsv" % lst
    src = ("- Sources: the FRUS documents listed in `%s` (%d documents, %s, 1961); the copy: "
           "`sources/frus-text/1961-09.json.xz`, each document whole with its source note and footnotes, cited by "
           "document number (no page offset)." % (lrel, len(rows), span(lst)))
    if role == "reader":
        return "\n".join([
            src,
            "- Patch: `%s`, in the tree `%s` (run every `./bib` command there, and write every file there); its "
            "`by:` line: \"Claude (reader, the FRUS documents of `%s`), %s\". Book-check file: `%s`." % (
                pr, t, lrel, DATE, bc),
            "- Others at work: none in this tree.",
        ])
    if role == "auditor":
        return "\n".join([
            "- Patch: `%s`, in the tree `%s` (run every `./bib` command there, and write every file there), and the "
            "reader's book-check file, `%s`, and report, `%s`. Your audit note: `%s`." % (
                pr, t, bc, report_rel(arm, lst), audit_rel(arm, lst)),
            src + " The documents the reader read: its book-check file says.",
            "- Others at work: none in this tree.",
        ])
    sys.exit("role: reader or auditor")


def prompt(role, arm, lst):
    b = base()
    brief = git("show", "%s:rules/briefs/%s.md" % (b, role))
    head, sep, _ = brief.rpartition("## Assignment")
    if not sep:
        sys.exit("the brief has no Assignment section")
    form = brief[len(head):].split("\n", 1)[0]
    return head + form + "\n\n" + assignment(role, arm, lst) + "\n"


def cmd_base(argv):
    c = git("rev-parse", argv[0] if argv else "HEAD").strip()
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, "base.txt")
    if os.path.exists(p):
        sys.exit("base already set: %s" % open(p).read().strip())
    with open(p, "w") as f:
        f.write(c + "\n")
    write_arms()
    print(c)


def cmd_setup(arm, lst):
    t = tree(arm, lst)
    if os.path.exists(t):
        sys.exit("already there: %s" % t)
    os.makedirs(TRIALS, exist_ok=True)
    git("worktree", "add", "--detach", t, base())
    # the trial's own list, which the base commit may not hold
    dst = os.path.join(t, "notes", "frus-reading", os.path.basename(listfile(lst)))
    if not os.path.exists(dst):
        shutil.copy(listfile(lst), dst)
    print(t)


def snapshot(arm, lst, stage):
    t = tree(arm, lst)
    d = os.path.join(OUT, arm, str(lst), stage)
    if os.path.exists(d):
        sys.exit("already saved: %s" % d)
    if not os.path.exists(os.path.join(t, patch_rel(arm, lst))):
        sys.exit("no patch: %s" % os.path.join(t, patch_rel(arm, lst)))
    os.makedirs(d)
    files = [patch_rel(arm, lst), bookcheck_rel(arm, lst), report_rel(arm, lst), "inbox/witnesses/%s-%s.yaml" % (DATE, name(arm, lst))]
    if stage == "audited":
        files.append(audit_rel(arm, lst))
    for rel in files:
        s = os.path.join(t, rel)
        if os.path.exists(s):
            shutil.copy(s, os.path.join(d, os.path.basename(rel)))
    git("add", "-A", cwd=t)
    diff = git("diff", "--cached", base(), cwd=t)
    with open(os.path.join(d, "tree.diff"), "w") as f:
        f.write(diff)
    print(d)


def cmd_blind(arm, lst):
    t = tree(arm, lst)
    n = 0
    for rel in (patch_rel(arm, lst), bookcheck_rel(arm, lst), report_rel(arm, lst), "inbox/witnesses/%s-%s.yaml" % (DATE, name(arm, lst))):
        p = os.path.join(t, rel)
        if not os.path.exists(p):
            continue
        with open(p) as f:
            for i, line in enumerate(f, 1):
                if MODEL_WORDS.search(line):
                    n += 1
                    print("%s:%d: %s" % (rel, i, line.rstrip()[:200]))
    print("%d lines name a model" % n)


def cmd_drop(arm, lst):
    if not os.path.exists(os.path.join(OUT, arm, str(lst), "audited")):
        sys.exit("not saved after the audit: run `save audited` first")
    git("worktree", "remove", "--force", tree(arm, lst))


def cmd_status():
    for arm in ARMS:
        for lst in sorted({p.split("-")[-1][:-4] for p in os.listdir(os.path.join(ROOT, "notes", "frus-reading"))
                           if p.startswith("1961-09-")}, key=int):
            t = os.path.exists(tree(arm, lst))
            st = [s for s in ("reader", "audited") if os.path.exists(os.path.join(OUT, arm, lst, s))]
            if t or st:
                print("%s\t%s\ttree %s\tsaved %s" % (arm, lst, "yes" if t else "no", ",".join(st) or "-"))


def main(argv):
    if not argv:
        sys.exit(__doc__)
    c, rest = argv[0], argv[1:]
    if c == "base":
        cmd_base(rest)
    elif c == "setup":
        cmd_setup(*rest)
    elif c == "prompt":
        print(prompt(*rest), end="")
    elif c == "save":
        snapshot(rest[1], rest[2], rest[0])
    elif c == "report":
        arm, lst, src = rest
        dst = os.path.join(tree(arm, lst), report_rel(arm, lst))
        shutil.copy(src, dst)
        print(dst)
    elif c == "blind":
        cmd_blind(*rest)
    elif c == "drop":
        cmd_drop(*rest)
    elif c == "status":
        cmd_status()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
