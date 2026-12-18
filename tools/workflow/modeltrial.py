"""STYLE: the model trials' runs (work/proposals/model-trials.md, sections 3 and 8, with the owner's ruling of Dec.
16, 2026: separate readers, with a cross-audit on one list): a git worktree for each reading and each audit, the
agents' prompts, and the work saved after each.

    python3 tools/workflow/modeltrial.py base [COMMIT]          record the commit every tree starts from (default HEAD)
    python3 tools/workflow/modeltrial.py plan                   every run, its model, its arm and its tree
    python3 tools/workflow/modeltrial.py setup R LIST [A]       a reader's tree, or (with A) an audit's
    python3 tools/workflow/modeltrial.py prompt R LIST [A]      the agent's whole prompt
    python3 tools/workflow/modeltrial.py report R LIST FILE     put the reader's report (its last message) in its tree
    python3 tools/workflow/modeltrial.py blind R LIST           lines of the reader's work that name a model
    python3 tools/workflow/modeltrial.py save R LIST [A]        copy the run's work into notes/model-trial/
    python3 tools/workflow/modeltrial.py drop R LIST [A]        remove the tree (after `save`)
    python3 tools/workflow/modeltrial.py status                 every run: tree, saved

1. The arms (READERS, keyed by arm, each with its reader's model): hs (Haiku reads, Sonnet audits), ho (Haiku,
   Opus), ss (Sonnet, Sonnet), so (Sonnet, Opus: the baseline), each with a reader of its own on every list
   (LISTS); so2, the baseline's repeat, on one list (REPEAT_LIST). Each reader's patch is audited by its arm's
   auditor (AUDIT_MODEL); on one list (CROSS_LIST) the baseline's reader patch, as it stood before its audit, is audited
   a second time, apart, by Sonnet (the cross-audit: the two auditors on the same patch).
2. No agent sees a model's name. A reader's tree, patch and prompt carry its arm's code (RCODES), a letter that
   says nothing of the models; an audit's tree adds the audit's code (ACODES). The table of codes is
   notes/model-trial/arms.tsv, outside every tree.
3. Every tree starts from the same commit (notes/model-trial/base.txt), with its own inbox/, ledger
   (inbox/new-entries.tsv), people register and book-checks, so no run sees another's work (`./bib dupes` and the
   ledger read only their own tree). An audit's tree is the base with the reader's saved work applied (its
   tree.diff), so both audits of the cross-audited patch start from the same files.
4. The prompt is the role brief, whole, from the base commit, and the assignment in the brief's own fixed form
   (S12). The auditor's assignment is the same for every audit but for the codes and the paths; it never names the
   reader's model.
5. The reader's report, its last message to the session, goes into its tree as notes/book-checks/report-<name>.md
   (`report`), before `save`; the auditor's assignment names it.
6. `save` copies the patch, the book-check file, the report, the witnesses (to witnesses/), the audit note (for an
   audit) and the tree's whole diff against the base (new files included) to notes/model-trial/<R>/<LIST>/reader/ or .../audit-<A>/.
   A run already saved is not overwritten. A reader is saved before any audit of it begins.
8. The self-marking readers (section 6 of the proposal; the owner's word of Dec. 17, 2026, "Please do."): three
   versions (MARKING), each crossed with Haiku and Sonnet, on the same three lists, no audit. Their arms are hm1,
   sm1 (doubts), hm2, sm2 (every passage passed over), hm3, sm3 (scores), with codes of their own. The brief and the
   assignment are those of every reader; the version's instruction follows the assignment under "## Trial
   instruction", the one thing that differs. A doubt is written as the house's "Check:" sentence in the entry's
   note, since the `to-check` op names a work to read, not a doubt.
9. The lean test (the owner's word of Dec. 18, 2026, "Yes, run the lean test. Immediate."): readers run as the
   `lean` agent type (.claude/agents/lean.md: the file and shell tools only), with the same brief and assignment as
   every reader and no audit: hl, Haiku on the three lists; sl, Sonnet on list 5 alone (REPEAT_LIST).
7. `blind` prints each line of the reader's patch, book-check, report and witnesses that names a model (Haiku,
   Sonnet, Opus), so the session can strike the word before the reader is saved; nothing else is changed.
"""
import csv
import glob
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

LISTS = ["2", "5", "8"]
REPEAT_LIST = "5"
CROSS_LIST = "5"
READERS = {"hs": "haiku", "ho": "haiku", "ss": "sonnet", "so": "sonnet", "so2": "sonnet",
           "hm1": "haiku", "sm1": "sonnet", "hm2": "haiku", "sm2": "sonnet", "hm3": "haiku", "sm3": "sonnet",
           "hl": "haiku", "sl": "sonnet"}
RCODES = {"hs": "k", "ho": "m", "ss": "r", "so": "v", "so2": "w",
          "hm1": "b", "sm1": "c", "hm2": "f", "sm2": "g", "hm3": "j", "sm3": "q", "hl": "d", "sl": "h"}
MARKING = {
    "1": "Mark every call you are not sure of. Where you doubt an entry you write (whether it is an act, its date, "
         "who acted, what was done, or whether it is the same act as another entry), end its note with a sentence "
         "\"Check: \" and the doubt in a few words, with the reason: not sure this is an act; not sure of the date; "
         "the page unreadable; the rule unclear; or another. Where you doubt whether a passage records an act at "
         "all, enter it with such a Check: sentence rather than leave it out.",
    "2": "In your book-check file, under \"## Passed over\", list every passage of every document you read that you "
         "chose not to enter, not only whole documents: one line each, the document's number, the passage's first "
         "few words, and why you did not enter it.",
    "3": "Score every entry you write, and every passage of every document you read that you chose not to enter, "
         "from 1 to 5 for how sure you are of the call (5: sure; 3: could go either way; 1: a guess). Put the "
         "scores in your book-check file under \"## Scores\": one line each, the entry's id, or the document's "
         "number and the passage's first few words, then the score and, below 4, the doubt in a few words.",
}
AUDIT_MODEL = {"hs": "sonnet", "ho": "opus", "ss": "sonnet", "so": "opus", "so2": "opus"}  # self-marking: none
ACODES = {"sonnet": "x", "opus": "y"}
MODEL_WORDS = re.compile(r"\b(haiku|sonnet|opus)\b", re.I)


def lists_of(r):
    return [REPEAT_LIST] if r in ("so2", "sl") else LISTS


def audits(r, lst):
    """The audit models of reader r's patch on list lst."""
    if r not in AUDIT_MODEL:
        return []
    out = [AUDIT_MODEL[r]]
    if r == "so" and str(lst) == CROSS_LIST:
        out.append("sonnet")
    return out


def check(r, lst, a=None):
    if r not in READERS:
        sys.exit("no such reader: %s (one of %s)" % (r, ", ".join(READERS)))
    if str(lst) not in lists_of(r):
        sys.exit("reader %s does not read list %s" % (r, lst))
    if a is not None and a not in audits(r, lst):
        sys.exit("reader %s's patch has no %s audit" % (r, a))


def name(r, lst):
    return "frus-1961-09-%s-%s" % (lst, RCODES[r])


def tree(r, lst, a=None):
    t = os.path.join(TRIALS, "%s-%s" % (RCODES[r], lst))
    return t + "-" + ACODES[a] if a else t


def saved(r, lst, a=None):
    return os.path.join(OUT, r, str(lst), "audit-" + a if a else "reader")


def patch_rel(r, lst):
    return "inbox/%s-%s.yaml" % (DATE, name(r, lst))


def bookcheck_rel(r, lst):
    return "notes/book-checks/%s.md" % name(r, lst)


def report_rel(r, lst):
    return "notes/book-checks/report-%s.md" % name(r, lst)


def audit_rel(r, lst):
    return "notes/book-checks/audit-%s.md" % name(r, lst)


def witnesses_rel(r, lst):
    return "inbox/witnesses/%s-%s.yaml" % (DATE, name(r, lst))


def listfile(lst):
    return os.path.join(ROOT, "notes", "frus-reading", "1961-09-%s.tsv" % lst)


def base():
    p = os.path.join(OUT, "base.txt")
    if not os.path.exists(p):
        sys.exit("no base: run `modeltrial.py base` first")
    with open(p) as f:
        return f.read().split()[0]


def git(*args, cwd=ROOT, inp=None):
    return subprocess.run(["git"] + list(args), cwd=cwd, check=True, capture_output=True, text=True,
                          input=inp).stdout


def runs():
    """Every run in order: (reader, list, audit model or None, model, tree)."""
    out = []
    for r in READERS:
        for lst in lists_of(r):
            out.append((r, lst, None, READERS[r], tree(r, lst)))
            for a in audits(r, lst):
                out.append((r, lst, a, a, tree(r, lst, a)))
    return out


def arm_of(r, a):
    return r if a == AUDIT_MODEL[r] else "%s-cross-%s" % (r, a)


def write_arms():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "arms.tsv"), "w") as f:
        f.write("run\tlist\tmodel\tarm\ttree\n")
        for r, lst, a, model, t in runs():
            f.write("%s\t%s\t%s\t%s\t%s\n" % (r + ("-audit-" + a if a else "-reader"), lst, model,
                                              arm_of(r, a) if a else "-", t))


def span(lst):
    with open(listfile(lst), newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    days = sorted({int(x["date"][8:10]) for x in rows})
    s = "Sept. %d" % days[0] if days[0] == days[-1] else "Sept. %d-%d" % (days[0], days[-1])
    return len(rows), s


def assignment(r, lst, a=None):
    n, days = span(lst)
    t = tree(r, lst, a)
    lrel = "notes/frus-reading/1961-09-%s.tsv" % lst
    src = ("- Sources: the FRUS documents listed in `%s` (%d documents, %s, 1961); the copy: "
           "`sources/frus-text/1961-09.json.xz`, each document whole with its source note and footnotes, cited by "
           "document number (no page offset)." % (lrel, n, days))
    where = "in the tree `%s` (run every `./bib` command there, and write every file there)" % t
    if a is None:
        return "\n".join([
            src,
            "- Patch: `%s`, %s; its `by:` line: \"Claude (reader, the FRUS documents of `%s`), %s\". Book-check "
            "file: `%s`." % (patch_rel(r, lst), where, lrel, DATE, bookcheck_rel(r, lst)),
            "- Others at work: none in this tree.",
        ])
    return "\n".join([
        "- Patch: `%s`, %s; the reader's book-check file, `%s`, and report, `%s`. Your audit note: `%s`." % (
            patch_rel(r, lst), where, bookcheck_rel(r, lst), report_rel(r, lst), audit_rel(r, lst)),
        src + " The documents the reader read: its book-check file says.",
        "- Others at work: none in this tree.",
    ])


def prompt(r, lst, a=None):
    check(r, lst, a)
    brief = git("show", "%s:rules/briefs/%s.md" % (base(), "auditor" if a else "reader"))
    head, sep, _ = brief.rpartition("## Assignment")
    if not sep:
        sys.exit("the brief has no Assignment section")
    form = brief[len(head):].split("\n", 1)[0]
    out = head + form + "\n\n" + assignment(r, lst, a) + "\n"
    if a is None and r in READERS and r[1:2] == "m" and r[2:] in MARKING:
        out += "\n## Trial instruction\n\n" + MARKING[r[2:]] + "\n"
    return out


def cmd_base(argv):
    c = git("rev-parse", argv[0] if argv else "HEAD").strip()
    p = os.path.join(OUT, "base.txt")
    if os.path.exists(p):
        sys.exit("base already set: %s" % open(p).read().strip())
    os.makedirs(OUT, exist_ok=True)
    with open(p, "w") as f:
        f.write(c + "\n")
    write_arms()
    print(c)


def cmd_setup(r, lst, a=None):
    check(r, lst, a)
    t = tree(r, lst, a)
    if os.path.exists(t):
        sys.exit("already there: %s" % t)
    if a and not os.path.exists(os.path.join(saved(r, lst), "tree.diff")):
        sys.exit("the reader is not saved: run `save %s %s` first" % (r, lst))
    os.makedirs(TRIALS, exist_ok=True)
    git("worktree", "add", "--detach", t, base())
    if a:
        with open(os.path.join(saved(r, lst), "tree.diff")) as f:
            d = f.read()
        if d.strip():
            git("apply", "--index", "--whitespace=nowarn", cwd=t, inp=d)
    dst = os.path.join(t, "notes", "frus-reading", os.path.basename(listfile(lst)))
    if not os.path.exists(dst):
        shutil.copy(listfile(lst), dst)
    print(t)


def witness_files(t, r, lst):
    """The run's witnesses files: the assigned name, and any new file in inbox/witnesses/ (readers vary the name)."""
    out = [witnesses_rel(r, lst)]
    new = git("status", "--porcelain", "--untracked-files=all", "--", "inbox/witnesses", cwd=t).splitlines()
    for line in new:
        rel = line[3:].strip()
        if line[:2] in ("??", "A ") and rel.endswith(".yaml") and rel not in out:
            out.append(rel)
    return out


def cmd_save(r, lst, a=None):
    check(r, lst, a)
    t, d = tree(r, lst, a), saved(r, lst, a)
    if os.path.exists(d):
        sys.exit("already saved: %s" % d)
    if not os.path.exists(os.path.join(t, patch_rel(r, lst))):
        sys.exit("no patch: %s" % os.path.join(t, patch_rel(r, lst)))
    os.makedirs(d)
    files = [patch_rel(r, lst), bookcheck_rel(r, lst), report_rel(r, lst)]
    if a:
        files.append(audit_rel(r, lst))
    for rel in files:
        s = os.path.join(t, rel)
        if os.path.exists(s):
            shutil.copy(s, os.path.join(d, os.path.basename(rel)))
    for rel in witness_files(t, r, lst):  # its own folder: a witnesses file may bear the patch's name
        s = os.path.join(t, rel)
        if os.path.exists(s):
            os.makedirs(os.path.join(d, "witnesses"), exist_ok=True)
            shutil.copy(s, os.path.join(d, "witnesses", os.path.basename(rel)))
    git("add", "-A", cwd=t)
    with open(os.path.join(d, "tree.diff"), "w") as f:
        f.write(git("diff", "--cached", "--binary", base(), cwd=t))
    print(d)


def cmd_blind(r, lst):
    check(r, lst)
    t, n = tree(r, lst), 0
    for rel in [patch_rel(r, lst), bookcheck_rel(r, lst), report_rel(r, lst)] + witness_files(t, r, lst):
        p = os.path.join(t, rel)
        if not os.path.exists(p):
            continue
        with open(p) as f:
            for i, line in enumerate(f, 1):
                if MODEL_WORDS.search(line):
                    n += 1
                    print("%s:%d: %s" % (rel, i, line.rstrip()[:200]))
    print("%d lines name a model" % n)


def cmd_drop(r, lst, a=None):
    check(r, lst, a)
    if not os.path.exists(saved(r, lst, a)):
        sys.exit("not saved: run `save` first")
    git("worktree", "remove", "--force", tree(r, lst, a))


def cmd_plan():
    for r, lst, a, model, t in runs():
        print("%s\tlist %s\t%s\t%s\tarm %s\t%s" % (r, lst, "audit" if a else "reader", model,
                                                  arm_of(r, a) if a else "-", t))


def cmd_status():
    for r, lst, a, model, t in runs():
        tr = os.path.exists(t)
        sv = os.path.exists(saved(r, lst, a))
        if tr or sv:
            print("%s\tlist %s\t%s\ttree %s\tsaved %s" % (r, lst, ("audit " + a) if a else "reader",
                                                         "yes" if tr else "no", "yes" if sv else "no"))


def main(argv):
    if not argv:
        sys.exit(__doc__)
    c, rest = argv[0], argv[1:]
    if c == "base":
        cmd_base(rest)
    elif c == "plan":
        cmd_plan()
    elif c == "setup":
        cmd_setup(*rest)
    elif c == "prompt":
        print(prompt(*rest), end="")
    elif c == "report":
        r, lst, src = rest
        check(r, lst)
        dst = os.path.join(tree(r, lst), report_rel(r, lst))
        shutil.copy(src, dst)
        print(dst)
    elif c == "blind":
        cmd_blind(*rest)
    elif c == "save":
        cmd_save(*rest)
    elif c == "drop":
        cmd_drop(*rest)
    elif c == "status":
        cmd_status()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
