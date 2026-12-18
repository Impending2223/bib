"""The check of the merger's folds (the owner, Dec. 18, 2026, adopting work/proposals/queue-rules-2026-12-18.md, s. 5):
for each act a source reader had and the merge has not (as the pooled scoring sees it), does any entry of the
merged calendar that cites the same document, or holds the reader's id as its own or as an alias, tell the act by
C7's test (its actor, its substance and its day)? This covers folds by `./bib combine` and ids two readers shared.

    python3 tools/workflow/modeltrial_foldcheck.py items [MERGE]   write the items and the judge's prompt
    python3 tools/workflow/modeltrial_foldcheck.py check [MERGE]   check the judge's answers, and count them

The items go to notes/model-trial/ref/folds/items-MERGE-LIST.tsv; the prompts to /home/user/trials/judge/prompt-folds-MERGE-LIST.md;
the judges answer in /home/user/trials/judge/answers-folds-MERGE-LIST.tsv (item, told, note), copied into
notes/model-trial/ref/folds/ once checked.
"""
import glob
import os
import re
import shutil
import subprocess
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modeltrial_score as S  # noqa: E402
from modeltrial_folds import MERGES  # noqa: E402

ROOT = S.ref.ROOT
OUT = os.path.join(ROOT, "notes", "model-trial", "ref", "folds")
JUDGE = "/home/user/trials/judge"


def entries(path):
    with open(path) as f:
        d = yaml.safe_load(f)
    out = []
    for op in d.get("ops") or []:
        e = (op.get("add") or {}).get("entry")
        if e:
            out.append(e)
    return out


def patch(run, lst):
    arm, sub = run.split("/", 1)
    ps = glob.glob(os.path.join(ROOT, "notes", "model-trial", arm, lst, sub, "*-frus-1961-09-%s-*.yaml" % lst))
    return ps[0] if ps else None


def line(e):
    return "when: %s | date: %s | c: %s | n: %s" % (e.get("when", ""), e.get("date", ""), e.get("c", ""),
                                                   (e.get("n") or "").replace("\n", " "))


def items(m):
    versions, same, _, _, _ = S.load()
    srcs = dict(MERGES)[m]
    rows = []
    for g, part in S.acts(versions, same).items():
        for letters in part:
            vs = [versions[(g, x)] for x in letters]
            if not any(v["ans"].get("act") in ("yes", "partly", "") for v in vs):
                continue
            lst = g.split(".")[0]
            runs = [r.split(":", 1) for v in vs for r in v["runs"]]
            had = [(run, eid) for run, eid in runs if run in srcs]
            if not had or any(run == m + "/reader" for run, _ in runs):
                continue
            mp = patch(m + "/reader", lst)
            if not mp:
                continue
            run, eid = had[0]
            src = [e for e in entries(patch(run, lst)) if e["id"] == eid]
            if not src:
                continue
            docs = set(re.findall(r"historicaldocuments/([\w-]+/d\d+)", src[0].get("n") or ""))
            kept = []
            for e in entries(mp):
                text = yaml.safe_dump(e)
                if (e["id"] == eid or eid in (e.get("aliases") or [])
                        or docs & set(re.findall(r"historicaldocuments/([\w-]+/d\d+)", e.get("n") or ""))):
                    kept.append(e)
            if not kept:
                continue
            item = "F%s%s%02d" % (m, lst, len([r for r in rows if r[1] == lst]) + 1)
            rows.append((item, lst, run + ":" + eid, line(src[0]),
                         " || ".join("%s: %s" % (e["id"], line(e)) for e in kept)))
    os.makedirs(OUT, exist_ok=True)
    for lst in sorted({r[1] for r in rows}):
        write(m, lst, [r for r in rows if r[1] == lst])
    print("%d items" % len(rows))


def write(m, lst, rows):
    key = "%s-%s" % (m, lst)
    # C7 as in force: main's text (the rules in force are those on main), not this branch's copy
    main = subprocess.run(["git", "-C", ROOT, "show", "origin/main:rules/content.md"], capture_output=True, text=True,
                          check=True).stdout
    c7 = re.search(r"^\*\*C7 .*$", main, re.M).group(0)
    with open(os.path.join(OUT, "items-%s.tsv" % key), "w") as f:
        f.write("item\tlist\tsource\tfolded\tkept\n")
        for r in rows:
            f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    with open(os.path.join(JUDGE, "prompt-folds-%s.md" % key), "w") as f:
        f.write("""You are a judge for a test of the 1968 series' calendar. Read nothing but this file and the items file it names; write one file.

Two readers read the same documents and a merger joined their entries into one calendar, sometimes folding one entry into another with `./bib combine` (the dropped id kept only as an alias). For each item, one reader's entry seems to be missing from the merged calendar. The question is whether some entry of the merged calendar still tells that act, by the series' rule C7:

%s

For each item in %s (columns: item, list, source, folded, kept), "folded" is the reader's entry, and "kept" lists the merged calendar's entries that cite the same document or hold that id (separated by " || "). Answer whether any kept entry's line (`c`, with its `when` and date; the note `n` gives sources, not the telling) tells the folded entry's act: its actor, its substance and its day.

- yes: a kept line gives the folded act's actor, its substance and its day (its own day where that differs from the kept entry's).
- partly: a kept line gives the act but drops one of the three (say which).
- no: no kept line tells the act (they tell other acts, or only mention the matter).

Write %s/answers-folds-%s.tsv with a header line "item\\ttold\\tnote" and one line per item, in the items' order: the item, yes, partly or no, and a note of at most 25 words naming the kept entry that tells it, or saying what is missing. Answer every item. Then reply with one line: the counts of yes, partly and no.
""" % (c7, os.path.join(OUT, "items-%s.tsv" % key), JUDGE, key))
    print("%d items; prompt %s" % (len(rows), os.path.join(JUDGE, "prompt-folds-%s.md" % key)))


def check(m):
    got, bad = [], 0
    for lst in "258":
        key = "%s-%s" % (m, lst)
        items_f = os.path.join(OUT, "items-%s.tsv" % key)
        if not os.path.exists(items_f):
            continue
        src = os.path.join(JUDGE, "answers-folds-%s.tsv" % key)
        want = [l.split("\t")[0] for l in open(items_f).read().splitlines()[1:]]
        rows = [l.split("\t") for l in open(src).read().splitlines()[1:] if l.strip()]
        wrong = [r for r in rows if len(r) < 2 or r[1] not in ("yes", "partly", "no")]
        if wrong or [r[0] for r in rows] != want:
            print("%s: %d bad lines; missing %s; extra %s" % (key, len(wrong), sorted(set(want) - {r[0] for r in rows}),
                                                            sorted({r[0] for r in rows} - set(want))))
            bad += 1
            continue
        shutil.copy(src, os.path.join(OUT, "answers-%s.tsv" % key))
        n = [r[1] for r in rows]
        print("%s, list %s: %d acts: told %d, partly %d, not %d" % (m, lst, len(n), n.count("yes"), n.count("partly"),
                                                                  n.count("no")))
        got += n
    print("%s, all: %d acts: told %d, partly %d, not %d" % (m, len(got), got.count("yes"), got.count("partly"),
                                                          got.count("no")))
    return 1 if bad else 0


if __name__ == "__main__":
    cmd, m = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "mg")
    sys.exit(items(m) if cmd == "items" else check(m))
