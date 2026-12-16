"""STYLE: the test of `./bib dupes` (tools/bib/dupes.py) on the pairs `combine` joined; the figures of
notes/dupes-test.md. Reads only.

    python3 tools/workflow/dupes_test.py            the figures at dupes.LEVEL and dupes.PRES_LEVEL
    python3 tools/workflow/dupes_test.py sweep      the figures at other levels too (on a sample of the lists)

1. The joined pairs: an entry of the tree with an alias, where the two `add` ops (the kept entry's and the alias's)
   are both in inbox/merged/ (the first op of an id there, as tools/workflow/measure.py reads them), and the
   alias's days meet the kept entry's (dupes STYLE 1).
2. A pair is found where `dupes` run on the alias's entry, as its patch added it, lists the kept entry, as its own
   patch added it, among the tree's other entries. The rank is the kept entry's place in that list (1 = first).
3. The length of the lists: `dupes` run on every dated entry of the tree against the rest; and on the aliases of
   the test.
"""
import glob
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import dupes, store  # noqa: E402


def pct(v, q):
    v = sorted(v)
    return v[int(q * (len(v) - 1))] if v else 0


def joined_pairs(series):
    adds = {}
    for f in sorted(glob.glob(os.path.join(store.ROOT, "inbox", "merged", "*.yaml"))):
        for e in dupes.patch_adds(f):
            adds.setdefault(e["id"], e)
    out, other = [], 0
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for _, e in lst.entries():
            for a in store.as_list(e.get("aliases")):
                x, y = adds.get(e["id"]), adds.get(str(a))
                if not (x and y):
                    continue
                ix, iy = dupes.item(x), dupes.item(y)
                if dupes.meets(iy, ix) and (iy["first"] or iy["month"]):
                    out.append((e["id"], ix, iy))
                else:
                    other += 1
    return out, other


def run(series, tree, pairs, level, pres_level, sample=None):
    dupes.LEVEL, dupes.PRES_LEVEL = level, pres_level
    pool = dupes.Pool(tree)
    found, ranks, plens = 0, [], []
    missed = []
    for kid, ix, iy in pairs:
        old = pool.remove(kid)
        pool.add(ix)
        got = [x["id"] for _, x, _ in dupes.rank(iy, pool)]
        pool.remove(ix["id"])
        if old:
            pool.add(old)
        plens.append(len(got))
        if kid in got:
            found += 1
            ranks.append(got.index(kid) + 1)
        else:
            missed.append((iy["id"], kid))
    who = tree if sample is None else random.Random(1).sample(tree, sample)
    lens = [len(dupes.rank(it, pool)) for it in who]
    return found, ranks, plens, lens, missed


def line(level, pres_level, pairs, r):
    found, ranks, plens, lens, _ = r
    return ("level %.2f, President %.2f: found %d of %d (%.1f%%); kept entry's rank: median %d, 90th pct %d; "
            "lists of the test: mean %.1f, 90th pct %d; lists of the tree (%d entries): mean %.1f, median %d, 90th pct %d, "
            "max %d" % (level, pres_level, found, len(pairs), 100 * found / len(pairs), pct(ranks, .5), pct(ranks, .9),
                        sum(plens) / len(plens), pct(plens, .9), len(lens), sum(lens) / len(lens), pct(lens, .5),
                        pct(lens, .9), max(lens)))


def main(argv):
    series = store.Series()
    tree = dupes.tree_items(series)
    pairs, other = joined_pairs(series)
    print("joined pairs traceable to two add ops: %d whose days meet, %d whose days do not (left out)"
          % (len(pairs), other))
    level, pres = dupes.LEVEL, dupes.PRES_LEVEL
    if argv[:1] == ["sweep"]:
        for lv in (0.25, 0.3, 0.35, 0.4, 0.5, 0.6, 1.01):
            print(line(lv, pres, pairs, run(series, tree, pairs, lv, pres, 5000)))
        for pl in (0.0, 0.05, 0.1, 0.15, 0.2, 1.01):
            print(line(level, pl, pairs, run(series, tree, pairs, level, pl, 5000)))
        return
    r = run(series, tree, pairs, level, pres)
    print(line(level, pres, pairs, r))
    for a, k in r[4]:
        print("  missed:", a, "->", k)


if __name__ == "__main__":
    main(sys.argv[1:])
