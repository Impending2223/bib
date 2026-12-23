"""Make the ids of the new entries distinct across the issues of CQ that wait in the inbox.

    python3 tools/survey/cq_ids.py [--dry]

`./bib readers merge` makes the two readers of one issue distinct, and renames only the Haiku reader's ids; readers
of several issues, at work at once from one commit, may still give one id to two entries. Here the earlier issue keeps
the id, and in every file of the later issue (its patches, its readers' book-check files; then the ledger) the id
takes the next number free in the calendar, the ledger and the inbox. Run it after `readers merge` and before a merger
starts on the later issue.

What it does that `readers merge` does not: it compares every waiting issue with every other, renames in the Sonnet
reader's patch too, and writes again the ledger's claims (inbox/new-entries.tsv, one row an id) of the waiting CQ
patches, which a rename leaves under the wrong patch. The two could be joined.
"""
import collections
import glob
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEDGER = os.path.join(ROOT, "inbox", "new-entries.tsv")
ISSUE = re.compile(r"-cq-(19\d\d-\d\d-\d\d(?:-2|-supplement)?)-(?:[a-z]-)?(?:sonnet|haiku)\.yaml$")


def adds(path):
    for o in yaml.safe_load(open(path, encoding="utf-8")).get("ops") or []:
        if "add" in o:
            yield (o["add"].get("entry") or o["add"])["id"]



def main():
    issues = collections.defaultdict(list)
    for p in glob.glob(os.path.join(ROOT, "inbox", "*.yaml")):
        m = ISSUE.search(p)
        if m:
            issues[m[1]].append(p)
    taken = set()
    for p in glob.glob(os.path.join(ROOT, "lists", "cal", "*.yaml")):
        taken |= set(re.findall(r"^  - id: (\S+)$", open(p, encoding="utf-8").read(), re.M))
        taken |= set(re.findall(r"^ +- (cal\.\S+)$", open(p, encoding="utf-8").read(), re.M))
    tree = set(taken)
    rows = open(LEDGER, encoding="utf-8").read().split("\n")
    taken |= {r.split("\t")[2] for r in rows if r.count("\t") >= 4}
    mine = {d: {i for p in ps for i in adds(p)} for d, ps in issues.items()}
    for ids in mine.values():
        taken |= ids
    seen = set(tree)
    for d in sorted(issues):
        ren = {}
        for i in sorted(mine[d] & seen):
            stem = re.sub(r"-\d{1,3}$", "", i)
            n = 2
            while f"{stem}-{n}" in taken:
                n += 1
            ren[i] = f"{stem}-{n}"
            taken.add(ren[i])
        seen |= {ren.get(i, i) for i in mine[d]}
        for a, b in ren.items():
            print(f"{d}: {a} -> {b}")
        if not ren or "--dry" in sys.argv:
            continue
        # one pass over each file, all names at once, so that no new name is renamed again
        pat = re.compile("(" + "|".join(re.escape(i) for i in sorted(ren, key=len, reverse=True)) + r")(?![\w-]|\.\w)")
        for p in issues[d] + glob.glob(os.path.join(ROOT, "notes", "book-checks", f"cq-weekly-report-cq-{d}-*.md")):
            t = open(p, encoding="utf-8").read()
            open(p, "w", encoding="utf-8").write(pat.sub(lambda m: ren[m[1]], t))
    if "--dry" not in sys.argv:
        claims(issues, rows)


def claims(issues, rows):
    """The ledger holds one row an id, and `readers merge` lets the later claim of an id write over the earlier: each
    entry a waiting patch adds is claimed here by that patch, and the rows of these patches for ids they do not add go."""
    held, own = {}, {}
    for p in (p for ps in issues.values() for p in ps):
        d = yaml.safe_load(open(p, encoding="utf-8"))
        for o in d.get("ops") or []:
            if "add" in o:
                e = o["add"].get("entry") or o["add"]
                own[e["id"]] = [str(e["date"]), e["thread"], e["id"], re.sub(r"\s+", " ", e["c"])[:80], d["patch"]]
        held[d["patch"]] = 1
    out, done = [], set()
    for r in rows:
        f = r.split("\t")
        if len(f) >= 5 and f[4] in held:
            if f[2] in own and f[4] == own[f[2]][4]:
                done.add(f[2])
            else:
                continue
        elif len(f) >= 5 and f[2] in own:
            continue
        out.append(r)
    while out and not out[-1]:
        out.pop()
    new = [i for i in own if i not in done]
    out += ["\t".join(own[i]) for i in new] + [""]
    open(LEDGER, "w", encoding="utf-8").write("\n".join(out))
    print(f"ledger: {len(own)} entries wait, {len(new)} claims written")


if __name__ == "__main__":
    main()
