"""STYLE: the runs of the reread trial (notes/reread-trial/README.md, the design): trees, prompts, copies of the
patches as they change, the merges' trees, and the work saved. It writes only under TRIAL and notes/reread-trial/.

    python3 tools/workflow/reread_trial.py watch                copy each patch when it changes (runs until killed)
    python3 tools/workflow/reread_trial.py save ARM LIST        patches, notes, reports and the merge's diff, to notes/
    python3 tools/workflow/reread_trial.py drop ARM LIST        remove the trees (after save)

The trial is over. What set up its trees and wrote its prompts went with the old forms of assignment, Dec. 30, 2026
(rules/running.md, S12); it is in the git history of this file.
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
DAY = "2026-12-22"
DIRS = {"a": os.path.join(TRIAL, "r1"), "b": os.path.join(TRIAL, "r2")}


def run(*a, cwd=ROOT):
    return subprocess.run(list(a), cwd=cwd, check=True, capture_output=True, text=True).stdout


def src(lst):
    return "frus-1963-05-%s" % lst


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
    globals()[{"watch": "watch", "save": "save", "drop": "drop"}[sys.argv[1]]](*sys.argv[2:])
