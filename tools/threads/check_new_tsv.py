"""Check a threads-filing TSV (notes/threads/new/*.tsv, header `id primary also basis`) before its audit is written.
Reads only; changes nothing.

    python3 -I tools/threads/check_new_tsv.py notes/threads/new/f17-file-8.tsv [--slice LEFTOVERS FIRST LAST]

STYLE
 1. Every row has four columns; every id appears once.
 2. With --slice: the ids are exactly those of data rows FIRST..LAST (1-based, header not counted) of the leftovers TSV.
 3. Every primary and every `also:` slug (comma-separated) is a thread in lists/cal/th.yaml.
 4. No `also:` holds the row's primary, and no slug is given twice.
 5. No thread sits beside one of its own ancestors or descendants (primary and also taken together).
 6. Prints the faults, one a line, then the counts of rows whose basis begins "settled:" and "health:".
"""
import csv
import os
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))


def threads():
    data = yaml.safe_load(open(os.path.join(ROOT, "lists", "cal", "th.yaml"), encoding="utf-8"))
    out = {}
    for e in data["entries"]:
        out[e["id"][len("cal.thread."):]] = e.get("parent")
    return out


def ancestors(slug, tree):
    out, seen = [], {slug}
    p = tree.get(slug)
    while p and p not in seen:
        out.append(p)
        seen.add(p)
        p = tree.get(p)
    return out


def main(argv):
    path = argv[0]
    tree = threads()
    faults = []
    rows = list(csv.reader(open(path, encoding="utf-8"), delimiter="\t"))
    head, rows = rows[0], rows[1:]
    if head != ["id", "primary", "also", "basis"]:
        faults.append(f"header: {head}")
    ids = []
    for n, r in enumerate(rows, 2):
        if len(r) != 4:
            faults.append(f"line {n}: {len(r)} columns")
            continue
        i, prim, also, basis = r
        ids.append(i)
        al = [a.strip() for a in also.split(",") if a.strip()]
        for s in [prim] + al:
            if s not in tree:
                faults.append(f"{i}: slug not in th.yaml: {s}")
        if prim in al:
            faults.append(f"{i}: also holds the primary {prim}")
        if len(set(al)) != len(al):
            faults.append(f"{i}: a slug twice in also")
        allt = [prim] + al
        for s in allt:
            for a in ancestors(s, tree):
                if a in allt:
                    faults.append(f"{i}: {s} beside its ancestor {a}")
    dup = {i for i in ids if ids.count(i) > 1}
    for i in sorted(dup):
        faults.append(f"{i}: id twice")
    if "--slice" in argv:
        k = argv.index("--slice")
        lp, first, last = argv[k + 1], int(argv[k + 2]), int(argv[k + 3])
        src = list(csv.reader(open(lp, encoding="utf-8"), delimiter="\t"))[1:]
        want = [r[0] for r in src[first - 1:last]]
        for i in sorted(set(want) - set(ids)):
            faults.append(f"{i}: in the slice, no row")
        for i in sorted(set(ids) - set(want)):
            faults.append(f"{i}: a row, not in the slice")
        print(f"slice: {len(want)} ids; rows: {len(ids)}")
    for f in faults:
        print(f)
    print(f"faults: {len(faults)}")
    print(f"settled: {sum(1 for r in rows if len(r) == 4 and r[3].startswith('settled:'))}")
    print(f"health: {sum(1 for r in rows if len(r) == 4 and r[3].startswith('health:'))}")


if __name__ == "__main__":
    main(sys.argv[1:])
