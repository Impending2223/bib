"""STYLE: trial A's count of the duplicate flags a merge writes, and of those `./bib dupes` would have raised
(work/proposals/workflow-efficiency.md, section 4: "flags settled by hand at the merge"). Reads only.

    python3 tools/workflow/flags.py joined                 the scores of the joined pairs, and the HIGH level
    python3 tools/workflow/flags.py count FLAGFILE...      flags in each file, and how many score HIGH or over
    python3 tools/workflow/flags.py oldflag                how many joined pairs the merge's own flag would catch
    python3 tools/workflow/flags.py asflag PATCH...        how many of the patches' entries dupes would flag, by level
    python3 tools/workflow/flags.py pairs TSV...           for each pair a comparison found: dupes' score, old and new flag

1. A flag file is the output of `./bib conflicts` taken right after a merge (notes/workflow-trial/merge-flags-*.txt):
   an entry's id at the head of a line, then "duplicate from PATCH: of ID, ID". One flagged entry is one flag: it is
   settled by hand once, however many entries it names.
2. A flagged pair is scored as `./bib dupes` scores it (dupes.shared, both ways, the higher). A pair dupes would not
   keep at all scores 0. A flag is HIGH where any of its pairs scores HIGH or over: those are the flags the merge
   would still raise if it took its duplicates from dupes and kept only the high ones.
3. HIGH is set from the joined pairs (tools/workflow/dupes_test.py, joined_pairs): the highest level at which the
   score of the kept entry, among those dupes finds, is at or over it for at least 95% of the pairs. `joined`
   prints the table it is chosen from.
4. Entries are read from the tree (lists/cal/*.yaml), so count a file after its patch is merged.
5. `oldflag`: the merge's flag (tools/bib/merge.py, find_duplicates): the same date, and the same primary thread or
   a text similarity over 0.6. Run on the joined pairs as each patch first added them. Dec. 16, 2026: 90 of 212.
6. `asflag`: each entry a merged patch added, ranked against the tree by dupes; counted where its best pair scores
   5, 6 or 8 or over: how many entries dupes would flag if the merge used it in place of its own flag.
7. `pairs`: the rows of the full comparison's files (notes/workflow-trial/comparison-*.tsv: day, new_id, list,
   other_id, other_list, verdict, why); for each, dupes' score (STYLE 2), whether the merge's old flag (STYLE 5) and
   its flag since Dec. 16 (`new_flag`: the same date and a similarity over 0.6) would raise it. Entries from the tree.
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import dupes, store  # noqa: E402

HIGH = 2.5  # from `joined`, Dec. 16, 2026 (207 joined pairs scored): STYLE 3


def parse(text):
    """{flagged id: [ids it may duplicate]} from `./bib conflicts` output (STYLE 1)."""
    out, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^(cal\.\S+)\s", line)
        if m:
            cur = m.group(1)
            continue
        m = re.search(r"duplicate from \S+: of (.*)$", line)
        if m and cur:
            out.setdefault(cur, []).extend(x.strip() for x in m.group(1).split(",") if x.strip())
    return out


def score(a, b):
    """STYLE 2: the higher of dupes' two scores for a pair of items, 0 where neither keeps the other."""
    s = [dupes.shared(a, b), dupes.shared(b, a)]
    return max([x[0] for x in s if x] or [0])


def tree_entries(ids):
    out = {}
    for f in glob.glob(os.path.join(store.ROOT, "lists", "cal", "*.yaml")):
        for e in store.load_yaml(f).get("entries") or []:
            if e.get("id") in ids:
                out[e["id"]] = e
    return out


def high_level(scores, share=0.95):
    """STYLE 3: the highest whole or half level that keeps at least `share` of the scores at or over it."""
    best = 0
    for t in [x / 2 for x in range(0, 41)]:
        if scores and sum(1 for s in scores if s >= t) >= share * len(scores):
            best = t
    return best


def count(flags, entries, high):
    n_high, missing = 0, 0
    for fid, others in flags.items():
        if fid not in entries:
            missing += 1
            continue
        a = dupes.item(entries[fid])
        best = max([score(a, dupes.item(entries[o])) for o in others if o in entries] or [0])
        n_high += best >= high
    return len(flags), n_high, missing


def main(argv):
    if argv[:1] == ["joined"]:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import dupes_test
        pairs = dupes_test.joined_pairs(store.Series())
        scores = [score(ix, iy) for _, ix, iy in pairs]
        found = [s for s in scores if s > 0]
        for t in range(0, 13):
            print("score %2d or over: %d of %d found pairs" % (t, sum(1 for s in found if s >= t), len(found)))
        print("HIGH = %.1f" % high_level(found))
        return
    if argv[:1] == ["count"]:
        high = float(os.environ.get("HIGH", HIGH or 0))
        for f in argv[1:]:
            flags = parse(open(f).read())
            ents = tree_entries(set(flags) | {o for v in flags.values() for o in v})
            n, h, miss = count(flags, ents, high)
            print("%s\t%d flags\t%d at HIGH %.1f or over\t%d not in the tree" % (os.path.basename(f), n, h, high, miss))
        return
    if argv[:1] == ["oldflag"]:
        from bib import merge
        adds = {}
        for f in sorted(glob.glob(os.path.join(store.ROOT, "inbox", "merged", "*.yaml"))):
            for e in dupes.patch_adds(f):
                adds.setdefault(e["id"], e)
        n = hit = 0
        for lst in store.Series().lists.values():
            if lst.kind != "calendar":
                continue
            for _, e in lst.entries():
                for a in store.as_list(e.get("aliases")):
                    x, y = adds.get(e["id"]), adds.get(str(a))
                    if not (x and y):
                        continue
                    n += 1
                    hit += old_flag(x, y, merge)
        print("the merge's own flag catches %d of %d joined pairs (%.1f%%)" % (hit, n, 100 * hit / max(n, 1)))
        return
    if argv[:1] == ["asflag"]:
        series = store.Series()
        tree = dupes.tree_items(series)
        pool = dupes.Pool(tree)
        ids = {e["id"] for p in argv[1:] for e in dupes.patch_adds(p)}
        items = [x for x in tree if x["id"] in ids]
        for t in (5, 6, 8):
            n = sum(1 for it in items if (lambda r: r and r[0][0] >= t)(dupes.rank(it, pool)))
            print("%d entries of the patches in the tree; dupes would flag %d at %d or over" % (len(items), n, t))
        return
    if argv[:1] == ["pairs"]:
        from bib import merge
        rows = [ln.rstrip("\n").split("\t") for f in argv[1:] for ln in open(f, encoding="utf-8")
                if ln.strip() and not ln.startswith(("#", "day\t"))]
        ents = tree_entries({r[1] for r in rows} | {r[3] for r in rows})
        print("verdict\tnew_id\tlist\tother_id\tother_list\tdupes\told_flag\tnew_flag")
        for r in rows:
            x, y = ents.get(r[1]), ents.get(r[3])
            if not (x and y):
                print("%s\t%s\t%s\t%s\t%s\tnot in the tree" % (r[5], r[1], r[2], r[3], r[4]))
                continue
            sc = score(dupes.item(x), dupes.item(y))
            print("%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s" % (r[5], r[1], r[2], r[3], r[4], sc,
                                                   "yes" if old_flag(x, y, merge) else "no",
                                                   "yes" if new_flag(x, y, merge) else "no"))
        return
    print(__doc__)


def new_flag(x, y, merge):
    """STYLE 7: merge.find_duplicates's test for two calendar entries since Dec. 16, 2026."""
    return x.get("date") == y.get("date") and \
        merge.similar(merge.plain(x.get("c", "")), merge.plain(y.get("c", ""))) > 0.6


def old_flag(x, y, merge):
    """STYLE 5: merge.find_duplicates's test for two calendar entries."""
    return x.get("date") == y.get("date") and (
        x.get("thread") == y.get("thread")
        or merge.similar(merge.plain(x.get("c", "")), merge.plain(y.get("c", ""))) > 0.6)


if __name__ == "__main__":
    main(sys.argv[1:])
