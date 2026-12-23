"""STYLE: the runs of the reread trial (notes/reread-trial/README.md, the design): trees, prompts, copies of the
patches as they change, the merges' trees, and the work saved. It writes only under TRIAL and notes/reread-trial/.

    python3 tools/workflow/reread_trial.py setup LIST COMMIT    both arms' trees and the three prompts of a list
    python3 tools/workflow/reread_trial.py watch                copy each patch when it changes (runs until killed)
    python3 tools/workflow/reread_trial.py msetup ARM LIST      ARM a or b: the merge's tree, the readers' work in it
    python3 tools/workflow/reread_trial.py save ARM LIST        patches, notes, reports and the merge's diff, to notes/
    python3 tools/workflow/reread_trial.py drop ARM LIST        remove the trees (after save)

1. Arm a is set up by tools/daybook/frus_start.py as the house's runs are (TRIAL/r1). Arm b (TRIAL/r2) has one tree,
   the same names and the same assignment less the words on another reader, and the brief of commit BRIEF_B in place
   of the tree's own. A blank tree stands for the reader arm b lacks, so `./bib readers merge` serves both arms.
2. A prompt is the role brief, without its empty assignment form, then the assignment (S12), in TRIAL/prompts/.
"""
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
TRIAL = os.environ.get("REREAD_TRIAL", "/home/user/readings")
OUT = os.path.join(ROOT, "notes", "reread-trial")
BRIEF_B = "50514ae0"
DAY = "2026-12-22"
DIRS = {"a": os.path.join(TRIAL, "r1"), "b": os.path.join(TRIAL, "r2")}
PROMPTS = os.path.join(TRIAL, "prompts")


def run(*a, cwd=ROOT):
    return subprocess.run(list(a), cwd=cwd, check=True, capture_output=True, text=True).stdout


def src(lst):
    return "frus-1963-05-%s" % lst


def swap(text, old, new):
    """Replace old, which must stand exactly once."""
    if text.count(old) != 1:
        sys.exit("found %d times, not once: %s" % (text.count(old), old))
    return text.replace(old, new)


def prompt(name, brief, assignment):
    head = brief.split("\n## Assignment (filled in by the session")[0]
    os.makedirs(PROMPTS, exist_ok=True)
    p = os.path.join(PROMPTS, name + ".md")
    with open(p, "w") as f:
        f.write(head.rstrip() + "\n\n" + assignment)
    print(p)


def tree(path, commit):
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        run("git", "worktree", "add", "--detach", path, commit)


def setup(lst, commit):
    s, sha = src(lst), run("git", "rev-parse", commit).strip()
    run(sys.executable, "tools/daybook/frus_start.py", "1963-05-" + lst, "--dir", DIRS["a"], "--day", DAY, "--commit", sha)
    brief_a = run("git", "show", sha + ":rules/briefs/reader.md")
    brief_b = run("git", "show", BRIEF_B + ":rules/briefs/reader.md")
    texts = {}
    for who in ("sonnet", "haiku"):
        with open(os.path.join(DIRS["a"], "assign", "%s-%s.md" % (s, who))) as f:
            texts[who] = f.read()
        prompt("%s-a-%s" % (lst, who), brief_a, texts[who])
    t = os.path.join(DIRS["b"], s + "-sonnet")
    tree(t, sha)
    blank = os.path.join(DIRS["b"], "blank")
    tree(blank, sha)
    with open(os.path.join(DIRS["b"], s + ".json"), "w") as f:
        json.dump({"source": s, "commit": sha, "trees": {"sonnet": t, "haiku": blank}, "merged": False}, f)
    with open(os.path.join(t, "rules/briefs/reader.md"), "w") as f:
        f.write(brief_b)
    run("git", "update-index", "--skip-worktree", "rules/briefs/reader.md", cwd=t)
    with open(os.path.join(t, "inbox/.require-dupes"), "a") as f:
        f.write("%s-%s-sonnet.yaml\n" % (DAY, s))
    for d in ("texts", "scratch/%s-sonnet" % s):
        os.makedirs(os.path.join(DIRS["b"], d), exist_ok=True)
    shutil.copy(os.path.join(DIRS["a"], "texts", "1963-05-%s.txt" % lst), os.path.join(DIRS["b"], "texts"))
    b = texts["sonnet"].replace(DIRS["a"], DIRS["b"])
    b = swap(b, "The other reader uses the same file, so do not delete or change it. ", "Do not delete or change it. ")
    b = swap(b, "another reader on this same list, whose work you do not see. Other sessions", "other sessions")
    prompt("%s-b-sonnet" % lst, brief_b, b)


def watch():
    seen = {}
    while True:
        for arm, d in DIRS.items():
            for p in glob.glob(os.path.join(d, "frus-*", "inbox", DAY + "-frus-*.yaml")):
                who = os.path.basename(p)[len(DAY) + 1:-5]
                with open(p, "rb") as f:
                    data = f.read()
                h = hashlib.sha1(data).hexdigest()
                if data and seen.get((arm, who)) != h:
                    seen[(arm, who)] = h
                    to = os.path.join(TRIAL, "snapshots", arm, who)
                    os.makedirs(to, exist_ok=True)
                    with open(os.path.join(to, time.strftime("%Y%m%dT%H%M%SZ.yaml", time.gmtime())), "wb") as f:
                        f.write(data)
        time.sleep(10)


def mtree(arm, lst):
    return os.path.join(TRIAL, {"a": "m1", "b": "m2"}[arm], src(lst))


def msetup(arm, lst):
    s = src(lst)
    with open(os.path.join(DIRS[arm], s + ".json")) as f:
        sha = json.load(f)["commit"]
    t = mtree(arm, lst)
    tree(t, sha)
    shutil.copy(os.path.join(TRIAL, "bib.new"), os.path.join(t, "bib"))  # five commands at once (README, "Changes", 7)
    run("git", "update-index", "--skip-worktree", "bib", cwd=t)
    print(run("./bib", "readers", "merge", s, "--dir", DIRS[arm], cwd=t))
    pats = ["`inbox/%s-%s-%s.yaml`" % (DAY, s, w) for w in (("sonnet", "haiku") if arm == "a" else ("sonnet",))]
    readers = "the first is the Sonnet reader's, the second the Haiku reader's." if arm == "a" else "the Sonnet reader's, the source's only reader."
    text = ("## Assignment: %s, merger\n\nYour tree: `%s`. Do all your work there (`cd` there first; `./bib` there). "
            "Wherever a brief, rule or guide says `/home/user/bib`, read your tree.\n\n- Patches: %s, in this order.\n"
            "- Readers: %s\n- Others at work: none in this tree. `./bib readers merge` has already brought the "
            "reading's files, ledger rows and people rows in.\n" % (s, t, ", then ".join(pats), readers))
    prompt("%s-%s-merge" % (lst, arm), run("git", "show", sha + ":rules/briefs/merger.md"), text)


def save(arm, lst):
    s, t = src(lst), mtree(arm, lst)
    to = os.path.join(OUT, "runs", arm, lst)
    os.makedirs(to, exist_ok=True)
    for tr in glob.glob(os.path.join(DIRS[arm], s + "-*")):
        for p in run("git", "ls-files", "--others", "--exclude-standard", cwd=tr).split("\n"):
            if p and re.match(r"(inbox|notes)/", p) and s in p:
                shutil.copy(os.path.join(tr, p), os.path.join(to, p.replace("/", "__")))
    run("git", "add", "-A", "-N", ".", cwd=t)
    with open(os.path.join(to, "merge.diff"), "w") as f:
        f.write(run("git", "diff", cwd=t))
    print(to)


def drop(arm, lst):
    if not os.path.exists(os.path.join(OUT, "runs", arm, lst, "merge.diff")):
        sys.exit("not saved yet")
    for t in glob.glob(os.path.join(DIRS[arm], src(lst) + "-*")) + [mtree(arm, lst)]:
        run("git", "worktree", "remove", "--force", t)


if __name__ == "__main__":
    globals()[{"setup": "setup", "watch": "watch", "msetup": "msetup", "save": "save", "drop": "drop"}[sys.argv[1]]](*sys.argv[2:])
