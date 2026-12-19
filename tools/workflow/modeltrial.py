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
    python3 tools/workflow/modeltrial.py msetup | mprompt | msave [M LIST]   a merge (points 10, 11; default mg 5)
    python3 tools/workflow/modeltrial.py psetup LIST | pprompt LIST K | psave LIST K REPORT   Haiku in pieces (11)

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
10. The tests of Dec. 18, 2026 (work/proposals/model-trials-coverage.md; the owner's word, "Both. Immediate."):
   - sn and sc, lean Sonnet readers sent back after the Sonnet reader sm1 (AFTER): the tree is the base with sm1's
     saved work applied, and the reader reads part of the list (SUBSET, written into the tree as
     notes/frus-reading/1961-09-<LIST>-<code>.tsv), entering only what sm1's patch lacks. sn reads the documents the
     names script (script 4, notes/model-trial/ref/marks.tsv) marked for sm1; sc, the control, as many unmarked
     documents of the same list, each the nearest in length to one marked document.
   - The merge test (`msetup`, `mprompt`, `msave`): a lean Sonnet merger merges sm1's and hm1's unaudited patches of
     list 5 (MERGE) in a tree of its own, the base with both readers' work applied. The two readers each claimed
     their ids in a ledger of their own, so 100 of the second's ids are the first's; readers at work together claim
     them in one ledger (notes/guide/changing.md), so `msetup` gives each of the second's taken ids the next free
     suffix (-2, -3 ...) in its patch, witnesses, notes and ledger rows, as the shared ledger would have. `msave` writes the calendar's
     new entries after the merge as a run of its own, mg (code e), an `add` for each, so the judges and the score
     read the merged calendar as they read a patch.
11. The end-to-end test (the owner's word of Dec. 18, 2026, "it's immediate": a full A/B test, end to end, the merge
    included). Each arm's work on lists 2, 5 and 8 is merged into the calendar by a lean Sonnet merger, under the
    merger workflow and the rules on joining and splitting as the owner revised them after the workflow trials
    (Dec. 17, 2026: the merge's tree is main at notes/model-trial/merge-base.txt, its brief, rules and tools; the
    readers' work is as it was read, under the trial's base rules), and the
    merged calendar is what is judged and priced (MERGES): ma, the house's way, arm so's reader patch after its Opus
    audit; mg, two separate readers unaudited, sm1 and hm1 (the merge test of point 10, begun under the old rules,
    is kept apart as mo); mc, lean
    Haiku readers in pieces of at most PIECE_DOCS documents and PIECE_CHARS characters, each in a tree of its own
    (`psetup`, `pprompt`, `psave`), so that each stays under the 100,000-token price step. The pieces' patches,
    their ids made distinct, are joined as one run, hc (code i), the reading before its merge. The pieces did not
    stay under the step (a piece's context fills with the rules it reads and the output of `./bib`, not with its
    documents): three finished, at $0.51 to $0.90 a piece, and the owner scrapped the arm (Dec. 18, about 12:15 p.m.,
    "Alright, scrap the 100K test."); the rest were stopped unfinished. The three are kept in hc/<LIST>/pieces/.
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

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import store  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = store.ROOT
TRIALS = os.environ.get("MODELTRIAL_TREES", "/home/user/trials")
OUT = os.path.join(ROOT, "notes", "model-trial")
DATE = "2026-12-16"  # the date in the patches' names: the night the trials run, Pacific time

LISTS = ["2", "5", "8"]
REPEAT_LIST = "5"
CROSS_LIST = "5"
READERS = {"hs": "haiku", "ho": "haiku", "ss": "sonnet", "so": "sonnet", "so2": "sonnet",
           "hm1": "haiku", "sm1": "sonnet", "hm2": "haiku", "sm2": "sonnet", "hm3": "haiku", "sm3": "sonnet",
           "hl": "haiku", "sl": "sonnet", "sn": "sonnet", "sc": "sonnet", "hc": "haiku"}
RCODES = {"hs": "k", "ho": "m", "ss": "r", "so": "v", "so2": "w",
          "hm1": "b", "sm1": "c", "hm2": "f", "sm2": "g", "hm3": "j", "sm3": "q", "hl": "d", "sl": "h", "sn": "n", "sc": "p", "hc": "i"}
AFTER = {"sn": "sm1", "sc": "sm1"}
MERGE = {"list": "5", "patches": ["sm1", "hm1"], "code": "e", "run": "mg"}
# the end-to-end test (point 11): each arm's work merged into the calendar by a lean Sonnet merger
MERGES = {"mo": {"code": "e", "list": "5", "from": [("sm1", None), ("hm1", None)], "old": True},
          "mg": {"code": "z", "list": "5", "from": [("sm1", None), ("hm1", None)]},
          "ma": {"code": "t", "list": "5", "from": [("so", "opus")]},
          "m3": {"code": "u", "list": "5", "from": [("sm1", None), ("hm1", None), ("hl", None)]},  # Dec. 18: three readers
          # Dec. 18, the owner: "Please do. Immediate." mg's merge again, on list 2, the merger told to keep the
          # better-written line where two readers enter the same act, not the earlier patch's
          "mw": {"code": "a", "list": "2", "from": [("sm1", None), ("hm1", None)], "better": True},
          }  # mc, the pieces' merge (code l), dropped with the pieces: the owner, Dec. 18, "scrap the 100K test"
PIECE_DOCS, PIECE_CHARS = 4, 25000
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


def subset_rel(r, lst):
    return "notes/frus-reading/1961-09-%s-%s.tsv" % (lst, RCODES[r])


def subset(r, lst):
    """The documents a test reader (AFTER) reads: those the names script marked for the reader it follows (sn), or
    as many unmarked ones, each the nearest in length to a marked one (sc)."""
    import modeltrial_ref as ref
    with open(os.path.join(OUT, "ref", "marks.tsv"), newline="") as f:
        marked = sorted({x["doc"] for x in csv.DictReader(f, delimiter="\t")
                         if x["run"] == "%s/%s/reader" % (AFTER[r], lst) and x["script"] == "4"})
    if r == "sn":
        return marked
    size = {k: len(ref.doc_text(k) or "") for k in ref.list_docs(lst)}
    free = sorted(k for k in size if k not in marked)
    out = []
    for m in sorted(marked, key=lambda k: -size[k]):
        k = min(free, key=lambda k: (abs(size[k] - size[m]), k))
        free.remove(k)
        out.append(k)
    return sorted(out)


def span(lst, path=None):
    with open(path or listfile(lst), newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    days = sorted({int(x["date"][8:10]) for x in rows})
    s = "Sept. %d" % days[0] if days[0] == days[-1] else "Sept. %d-%d" % (days[0], days[-1])
    return len(rows), s


def assignment(r, lst, a=None):
    t = tree(r, lst, a)
    lrel = subset_rel(r, lst) if r in AFTER and a is None else "notes/frus-reading/1961-09-%s.tsv" % lst
    n, days = span(lst, os.path.join(t, lrel) if r in AFTER and a is None else None)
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
    if a is None and r in AFTER:
        out += ("\n## Trial instruction\n\nThe patch `%s` in this tree holds an earlier reader's entries from all the "
                "documents of `notes/frus-reading/1961-09-%s.tsv`, yours among them; it is not merged, so `./bib find` "
                "does not show them. Read each of your documents whole and enter every act it records that the earlier "
                "patch does not have. Do not repeat, change or touch the earlier patch's entries.\n"
                % (patch_rel(AFTER[r], lst), lst))
    return out


def mbase(m):
    """The commit a merge's tree starts from: the trial's base for the merge begun under the old rules (mo), else
    the commit of main in notes/model-trial/merge-base.txt, with the owner's merger workflow and rules of Dec. 17."""
    if MERGES[m].get("old"):
        return base()
    with open(os.path.join(OUT, "merge-base.txt")) as f:
        return f.read().split()[0]


def mtree(m=None, lst=None):
    m, lst = m or "mo", lst or MERGE["list"]
    return os.path.join(TRIALS, "%s-%s" % (MERGES[m]["code"], lst))


def pieces(lst):
    """The documents of a list in its order, cut into pieces of at most PIECE_DOCS documents and PIECE_CHARS
    characters (a longer document is a piece alone)."""
    import modeltrial_ref as ref
    with open(listfile(lst), newline="") as f:
        keys = [r["key"] for r in csv.DictReader(f, delimiter="\t")]
    out, cur, size = [], [], 0
    for k in keys:
        n = len(ref.doc_text(k) or "")
        if cur and (len(cur) >= PIECE_DOCS or size + n > PIECE_CHARS):
            out.append(cur)
            cur, size = [], 0
        cur.append(k)
        size += n
    if cur:
        out.append(cur)
    return out


def ptree(lst, k):
    return os.path.join(TRIALS, "%s-%s-%d" % (RCODES["hc"], lst, k))


def pname(lst, k):
    return "frus-1961-09-%s-%s%d" % (lst, RCODES["hc"], k)


def psrc(lst, k):
    """The piece's work, as `save` keeps a run's: its patch, book-check, report and tree diff."""
    return os.path.join(OUT, "hc", str(lst), "pieces", str(k))


def cmd_psetup(lst):
    for k, docs in enumerate(pieces(lst), 1):
        t = ptree(lst, k)
        if os.path.exists(t):
            print("already there: %s" % t)
            continue
        git("worktree", "add", "--detach", t, base())
        shutil.copy(listfile(lst), os.path.join(t, "notes", "frus-reading", os.path.basename(listfile(lst))))
        with open(listfile(lst), newline="") as f:
            rows = list(csv.reader(f, delimiter="\t"))
        with open(os.path.join(t, "notes", "frus-reading", "1961-09-%s-%s%d.tsv" % (lst, RCODES["hc"], k)), "w",
                  newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(rows[0])
            w.writerows(x for x in rows[1:] if x[0] in set(docs))
        print(t, len(docs))


def pprompt(lst, k):
    brief = git("show", "%s:rules/briefs/reader.md" % base())
    head, sep, _ = brief.rpartition("## Assignment")
    form = brief[len(head):].split("\n", 1)[0]
    t, n = ptree(lst, k), pname(lst, k)
    lrel = "notes/frus-reading/1961-09-%s-%s%d.tsv" % (lst, RCODES["hc"], k)
    cnt, days = span(lst, os.path.join(t, lrel))
    return head + form + "\n\n" + "\n".join([
        "- Sources: the FRUS documents listed in `%s` (%d documents, %s, 1961); the copy: "
        "`sources/frus-text/1961-09.json.xz`, each document whole with its source note and footnotes, cited by "
        "document number (no page offset)." % (lrel, cnt, days),
        "- Patch: `inbox/%s-%s.yaml`, in the tree `%s` (run every `./bib` command there, and write every file there); "
        "its `by:` line: \"Claude (reader, the FRUS documents of `%s`), %s\". Book-check file: "
        "`notes/book-checks/%s.md`." % (DATE, n, t, lrel, DATE, n),
        "- Others at work: none in this tree.",
    ]) + "\n"


def cmd_psave(lst, k, report):
    t, n, d = ptree(lst, int(k)), pname(lst, int(k)), psrc(lst, k)
    if os.path.exists(d):
        sys.exit("already saved: %s" % d)
    os.makedirs(d)
    shutil.copy(report, os.path.join(t, "notes", "book-checks", "report-%s.md" % n))
    for rel in ["inbox/%s-%s.yaml" % (DATE, n), "notes/book-checks/%s.md" % n, "notes/book-checks/report-%s.md" % n]:
        if os.path.exists(os.path.join(t, rel)):
            shutil.copy(os.path.join(t, rel), d)
    git("add", "-A", cwd=t)
    with open(os.path.join(d, "tree.diff"), "w") as f:
        f.write(git("diff", "--cached", "--binary", base(), cwd=t))
    git("worktree", "remove", "--force", t)
    print(d)


def sources_of(m, lst):
    """A merge's sources in merge order: (tree diff, patch path in the tree, book-check path, label)."""
    out = []
    for r, a in MERGES[m]["from"]:
        if r == "hc":
            for k in range(1, len(pieces(lst)) + 1):
                n = pname(lst, k)
                out.append((os.path.join(psrc(lst, k), "tree.diff"), "inbox/%s-%s.yaml" % (DATE, n),
                            "notes/book-checks/%s.md" % n, "hc%d" % k))
        else:
            out.append((os.path.join(saved(r, lst, a), "tree.diff"), patch_rel(r, lst), bookcheck_rel(r, lst), r))
    return out


def cmd_msetup(m="mg", lst=None):
    lst = lst or MERGES[m]["list"]
    t = mtree(m, lst)
    if os.path.exists(t):
        sys.exit("already there: %s" % t)
    git("worktree", "add", "--detach", t, mbase(m))
    for n, (diff, _, _, _) in enumerate(sources_of(m, lst)):
        with open(diff) as f:
            d = f.read()
        try:
            git("apply", "--index", "--whitespace=nowarn", *([] if n == 0 and MERGES[m].get("old") else ["--3way"]),
                cwd=t, inp=d)
        except subprocess.CalledProcessError:
            pass
        for line in git("diff", "--name-only", "--diff-filter=U", cwd=t).split():  # append-only files: keep both
            p = os.path.join(t, line)
            with open(p) as f:
                text = f.read()
            text = re.sub(r"^(<<<<<<<|=======|>>>>>>>).*\n", "", text, flags=re.M)
            with open(p, "w") as f:
                f.write(text)
            git("add", line, cwd=t)
    dst = os.path.join(t, "notes", "frus-reading", os.path.basename(listfile(lst)))
    if not os.path.exists(dst):
        shutil.copy(listfile(lst), dst)
    reid(t, lst, sources_of(m, lst))
    if MERGES[m]["from"][0][0] == "hc":
        joined(t, lst, sources_of(m, lst))
    print(t)


def patch_ids(path):
    with open(path) as f:
        return [o["add"]["entry"]["id"] for o in (yaml.safe_load(f).get("ops") or []) if "add" in o]


def reid(t, lst, srcs=None):
    """Give each later patch's ids that the base or an earlier patch already holds the next free suffix, in its
    patch, witnesses, notes and ledger rows, as one shared ledger would have."""
    if srcs is None:
        srcs = [(None, patch_rel(r, lst), bookcheck_rel(r, lst), r) for r in MERGE["patches"]]
    taken = set()
    for p in glob.glob(os.path.join(t, "lists", "cal", "*.yaml")):
        with open(p) as f:
            taken |= set(cal_entries(f.read()))
    for _, prel, _, _ in srcs:
        taken |= set(patch_ids(os.path.join(t, prel)))
    held, total = set(), 0
    for _, prel, brel, _ in srcs:
        mine, new = patch_ids(os.path.join(t, prel)), {}
        for eid in mine:
            if eid in held:
                stem, k = re.sub(r"-\d+$", "", eid), 2
                while "%s-%d" % (stem, k) in taken:
                    k += 1
                new[eid] = "%s-%d" % (stem, k)
                taken.add(new[eid])
        held |= {new.get(e, e) for e in mine}
        if not new:
            continue
        total += len(new)
        pat = re.compile(r"(?<![\w.-])(%s)(?![\w-])" % "|".join(re.escape(k) for k in sorted(new, key=len, reverse=True)))
        stem = os.path.basename(prel)[:-5]
        for rel in [prel, brel, "notes/book-checks/report-%s.md" % stem[11:], "inbox/witnesses/%s.yaml" % stem]:
            p = os.path.join(t, rel)
            if os.path.exists(p):
                with open(p) as f:
                    text = f.read()
                with open(p, "w") as f:
                    f.write(pat.sub(lambda m: new[m.group(1)], text))
        p = os.path.join(t, "inbox", "new-entries.tsv")
        with open(p) as f:
            lines = f.readlines()
        with open(p, "w") as f:
            # A reader's ledger rows name its patch without the date (frus-1961-09-2-b): until Dec. 18 this matched
            # the dated stem and renamed none, and the mergers on the end-to-end test had to put the claims right.
            f.writelines(pat.sub(lambda m: new[m.group(1)], x) if x.rstrip("\n").endswith(stem[11:]) else x for x in lines)
    git("add", "-A", cwd=t)
    print("%d ids given a free suffix" % total)


def joined(t, lst, srcs):
    """The pieces' patches, their ids made distinct, as one patch: the run hc, the reading before its merge."""
    d = saved("hc", lst)
    if os.path.exists(os.path.join(d, os.path.basename(patch_rel("hc", lst)))):
        return
    ops = []
    for _, prel, _, _ in srcs:
        with open(os.path.join(t, prel)) as f:
            ops += yaml.safe_load(f).get("ops") or []
    os.makedirs(d, exist_ok=True)
    name = os.path.basename(patch_rel("hc", lst))[:-5]
    with open(os.path.join(d, name + ".yaml"), "w") as f:
        yaml.safe_dump({"patch": name, "by": "the pieces' patches joined (modeltrial.py, point 11)", "ops": ops}, f,
                       allow_unicode=True, sort_keys=False, width=10000)


def merge_note(m="mo", lst=None):
    return "notes/book-checks/merge-frus-1961-09-%s-%s.md" % (lst or MERGES[m]["list"], MERGES[m]["code"])


def mprompt(m="mg", lst=None):
    lst = lst or MERGES[m]["list"]
    t = mtree(m, lst)
    brief = git("show", "%s:rules/briefs/merger.md" % mbase(m))
    head, sep, _ = brief.rpartition("## Assignment")
    form = brief[len(head):].split("\n", 1)[0]
    srcs = sources_of(m, lst)
    ps = ", then ".join("`%s`" % p for _, p, _, _ in srcs)
    notes = ", ".join("`%s`" % b for _, _, b, _ in srcs)
    out = head + form + "\n\n" + "\n".join([
        "- Patches: %s, in the tree `%s` (run every `./bib` command there, and write every file there, not in "
        "`/home/user/bib`); the runs' notes: %s." % (ps, t, notes),
        "- Others at work: none in this tree.",
    ]) + "\n"
    if m == "ma":
        out += ("\n## Trial instruction\n\nPut your report also in `%s`.\n" % merge_note(m, lst))
    elif m == "mc":
        out += ("\n## Trial instruction\n\nThe patches were not audited: merge them as they stand, step 1's first "
                "sentence notwithstanding. Each is one reader's reading of a few of the list's documents, read apart "
                "from the others, so an act told in two documents may be entered in two patches. Settle each duplicate "
                "the merge flags, and any other you see, by the rules, keeping what each reading has that the other "
                "lacks. Put your report also in `%s`.\n" % merge_note(m, lst))
    else:
        n = len(srcs)
        out += ("\n## Trial instruction\n\n%s audited: merge them as they stand, step 1's first sentence "
                "notwithstanding. They are %s separate readings of the same documents, so many entries of a later patch "
                "are the same acts as entries of an earlier one. Settle each duplicate the merge flags, and any other "
                "you see, by the rules, keeping what each reading has that the others lack." % (
                    "Neither patch was" if n == 2 else "No patch was", "two" if n == 2 else "%d" % n) + " Put your report also in `%s`.\n"
                % merge_note(m, lst))
        if MERGES[m].get("better"):
            out += ("\nWhere two patches enter the same act, the entry `combine` keeps is the earlier patch's, with its "
                    "line; do not let that order choose the line. Read both lines and keep the better-written, by "
                    "`rules/content.md`: the one that tells the act most clearly, exactly and compactly, with the most "
                    "telling choice of detail. Then work into it what the other line tells that it lacks, where by the "
                    "rules that belongs in the line; what belongs in the note goes in the note. Where the two lines "
                    "disagree on a fact, settle it as the rules say.\n")
    return out


def cal_entries(text):
    d = yaml.safe_load(text) or {}
    return {e["id"]: e for e in d.get("entries") or [] if isinstance(e, dict) and str(e.get("id", "")).startswith("cal.")}


def cmd_msave(m="mo", lst=None):
    lst = lst or MERGES[m]["list"]
    t = mtree(m, lst)
    d = os.path.join(OUT, m, lst, "reader")
    if os.path.exists(d):
        sys.exit("already saved: %s" % d)
    old, new = {}, {}
    for p in sorted(glob.glob(os.path.join(t, "lists", "cal", "19*.yaml"))):
        rel = os.path.relpath(p, t)
        with open(p) as f:
            new.update(cal_entries(f.read()))
        try:
            old.update(cal_entries(git("show", "%s:%s" % (mbase(m), rel))))
        except subprocess.CalledProcessError:
            pass
    added = [e for k, e in new.items() if k not in old]
    changed = [k for k, e in new.items() if k in old and e != old[k]]
    name = "%s-frus-1961-09-%s-%s" % (DATE, lst, MERGES[m]["code"])
    os.makedirs(d)
    with open(os.path.join(d, name + ".yaml"), "w") as f:
        yaml.safe_dump({"patch": name, "by": "the merge (%s): the calendar's new entries after it" % m,
                        "ops": [{"add": {"entry": e}} for e in added]}, f, allow_unicode=True, sort_keys=False,
                       width=10000)
    if os.path.exists(os.path.join(t, merge_note(m, lst))):
        shutil.copy(os.path.join(t, merge_note(m, lst)), d)
    git("add", "-A", cwd=t)
    with open(os.path.join(d, "tree.diff"), "w") as f:
        f.write(git("diff", "--cached", "--binary", mbase(m), cwd=t))
    print("%s: %d entries added, %d entries of the base changed" % (d, len(added), len(changed)))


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
    if a or r in AFTER:
        with open(os.path.join(saved(r, lst) if a else saved(AFTER[r], lst), "tree.diff")) as f:
            d = f.read()
        if d.strip():
            git("apply", "--index", "--whitespace=nowarn", cwd=t, inp=d)
    dst = os.path.join(t, "notes", "frus-reading", os.path.basename(listfile(lst)))
    if not os.path.exists(dst):
        shutil.copy(listfile(lst), dst)
    if r in AFTER:
        keys = set(subset(r, lst))
        with open(listfile(lst), newline="") as f:
            rows = list(csv.reader(f, delimiter="\t"))
        with open(os.path.join(t, subset_rel(r, lst)), "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(rows[0])
            w.writerows(x for x in rows[1:] if x[0] in keys)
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
    elif c == "msetup":
        cmd_msetup(*rest)
    elif c == "mprompt":
        print(mprompt(*rest), end="")
    elif c == "msave":
        cmd_msave(*rest)
    elif c == "psetup":
        cmd_psetup(*rest)
    elif c == "pprompt":
        print(pprompt(rest[0], int(rest[1])), end="")
    elif c == "psave":
        cmd_psave(*rest)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
