"""STYLE: trial A's count of the duplicate flags a merge writes, and of those `./bib dupes` would have raised
(work/proposals/workflow-efficiency.md, section 4: "flags settled by hand at the merge"). Reads only.

    python3 tools/workflow/flags.py joined                 the scores of the joined pairs, and the HIGH level
    python3 tools/workflow/flags.py count FLAGFILE...      flags in each file, and how many score HIGH or over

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
    print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
