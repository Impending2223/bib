"""STYLE: the candidate pairs of the duplicate trials, and sheets of them for the judges (notes/dupes-trial/README.md,
measures 1 and 3; the owner's order of Dec. 16, 2026). Reads only; writes only what it is told to.

    python3 tools/workflow/dupetrial.py pairs WORKTREE PATCH LABEL >> PAIRS.tsv
    python3 tools/workflow/dupetrial.py sheets PAIRS.tsv OUTDIR PARTS

1. pairs: in WORKTREE (its tree, inbox and ledger, as the arm saw them; the bib package is loaded from the
   worktree, with BIB_ROOT set to it), for each calendar entry PATCH adds: every entry `./bib dupes` keeps for it at
   a score of LOW or over, and every entry it falls near that the merge flag (tools/bib/nouns.py same_matter) raises.
   A pair once; two new entries of the patch once, not twice. Printed, tab-separated, no header: LABEL, WORKTREE,
   PATCH, the new entry's id, the other's id, where the other stands (tree, the patch, or another inbox patch or a
   ledger claim), the dupes score (0 where dupes does not keep it), and "flag" where the merge flag raises it.
   LABEL names the arm, the list and the stage ("A-1-reader"); it never reaches a sheet.
   The pool: the worktree's inbox and ledger hold the trial's patches as they stand now (audited) and their claims. Left in,
   the audited copy of an entry the audit re-dated or added would pair with the reader's copy of it. So every entry
   and claim of a patch whose name holds TRIAL is taken out of the pool, and PATCH's own adds put back: a patch is
   measured against the tree, the other waiting patches, and itself. Pairs across two lists of one arm are not
   counted; the lists' spans do not meet.
2. Measure 3 is read from the pairs of a reader's patch: those with a score of 4 or over.
3. sheets: every pair once by its two texts (a pair the audit left as the reader wrote it is judged once, for both
   stages), shuffled (seed 1961), cut into PARTS sheets of near-equal length, OUTDIR/part-<k>.txt; a pair a line
   "## PAIR n", then lines A and B: the id, the thread (`also:` threads after "+"), the `when`, the whole `c`, and
   after "source:" the first 300 characters of the note. Which of the two is A is drawn by lot. OUTDIR/key.tsv:
   `pair label a_id b_id score flag`, a row for each pair row the sheet's pair stands for. The entries are read from
   each row's worktree and patch when the sheets are made.
"""
import csv
import hashlib
import os
import random
import sys

LOW = 3.0
TRIAL = "frus-1961-03-"      # the trial's patches and their ledger claims (STYLE 1)


def load_bib(worktree):
    os.environ["BIB_ROOT"] = os.path.abspath(worktree)
    sys.path.insert(0, os.path.join(os.path.abspath(worktree), "tools"))
    from bib import dupes, nouns, store
    return dupes, nouns, store


def patch_entries(worktree, patch):
    """{id: entry} of the calendar adds of every patch in WORKTREE's inbox, and of PATCH (last, so it wins)."""
    import glob
    import yaml
    out = {}
    for p in sorted(glob.glob(os.path.join(worktree, "inbox", "*.yaml"))) + [patch]:
        try:
            d = yaml.safe_load(open(p if os.path.isabs(p) else os.path.join(worktree, p))) or {}
        except (OSError, yaml.YAMLError):
            continue
        for op in d.get("ops") or [] if isinstance(d, dict) else []:
            e = ((op or {}).get("add") or {}).get("entry") if isinstance(op, dict) else None
            if e and str(e.get("id", "")).startswith("cal."):
                out[str(e["id"])] = e
    return out


def tree_entries(series):
    return {str(e.get("id")): e for lst in series.lists.values() if lst.kind == "calendar"
            for _, e in lst.entries()}


def raw_entries(worktree, patch):
    """The series, and {id: entry} of its tree and of WORKTREE's inbox and PATCH."""
    _, _, store = load_bib(worktree)
    series = store.Series()
    out = tree_entries(series)
    out.update(patch_entries(worktree, patch))
    return series, out


def group(rows, lookup):
    """STYLE 3: [(a, b, [rows])], each pair once by its two texts, in first-seen order. lookup(row) -> (a, b) or None."""
    groups, order = {}, []
    for r in rows:
        got = lookup(r)
        if not got:
            continue
        a, b = got
        k = hashlib.sha1(("\x00".join(sorted([line("", a), line("", b)]))).encode()).hexdigest()
        if k not in groups:
            groups[k] = (a, b, [])
            order.append(k)
        groups[k][2].append(r)
    return [groups[k] for k in order]


def pairs(worktree, patch, label):
    dupes, nouns, store = load_bib(worktree)
    series, raw = raw_entries(worktree, patch)
    everyone = dupes.pool(series)
    for x in list(everyone.by_id.values()):   # STYLE 1: the trial's own patches and claims, at whatever stage, out
        if TRIAL in x["where"]:
            everyone.remove(x["id"])
    new = [dupes.item(e, "patch") for e in dupes.patch_adds(patch)]
    new_ids = {it["id"] for it in new}
    for it in new:                       # the patch's own adds stand in the pool as the patch has them
        everyone.remove(it["id"])
        everyone.add(it)
    seen, rows = set(), []
    for it in new:
        kept = {x["id"]: s for s, x, _ in dupes.rank(it, everyone)}
        for x in everyone.near(it):
            oid = x["id"]
            if oid == it["id"] or oid in it["aliases"]:
                continue
            key = tuple(sorted((it["id"], oid)))
            if key in seen:
                continue
            score = kept.get(oid, 0.0)
            a, b = raw.get(it["id"]), raw.get(oid)
            flag = bool(a and b and str(a.get("date")) == str(b.get("date")) and nouns.same_matter(a, b))
            if score < LOW and not flag:
                continue
            seen.add(key)
            where = "patch" if oid in new_ids else x["where"]
            rows.append([label, os.path.abspath(worktree), patch, it["id"], oid, where, "%.2f" % score,
                         "flag" if flag else ""])
    return rows


def line(tag, e):
    also = "+".join(str(t) for t in (e.get("also") or []))
    thread = str(e.get("thread") or "") + ("+" + also if also else "")
    one = lambda s: " ".join(str(s or "").split())
    return "\t".join([tag, str(e.get("id")), thread, one(e.get("when")), one(e.get("c")),
                      "source: " + one(e.get("n"))[:300]])


def sheets(pairs_path, outdir, parts):
    rows = list(csv.reader(open(pairs_path), delimiter="\t"))
    if not rows:
        sys.exit("no pairs")
    _, _, store = load_bib(rows[0][1])       # the tree is the same in every worktree; the inboxes differ
    tree = tree_entries(store.Series())
    inboxes = {}

    def lookup(r):
        wt, patch, a_id, b_id = r[1], r[2], r[3], r[4]
        if (wt, patch) not in inboxes:
            inboxes[(wt, patch)] = patch_entries(wt, patch)
        mine = inboxes[(wt, patch)]
        a, b = mine.get(a_id) or tree.get(a_id), mine.get(b_id) or tree.get(b_id)
        return (a, b) if a is not None and b is not None else None

    groups = group(rows, lookup)
    rng = random.Random(1961)
    rng.shuffle(groups)
    os.makedirs(outdir, exist_ok=True)
    size = -(-len(groups) // parts)
    with open(os.path.join(outdir, "key.tsv"), "w") as key:
        key.write("pair\tlabel\ta_id\tb_id\tscore\tflag\n")
        for p in range(parts):
            with open(os.path.join(outdir, f"part-{p + 1}.txt"), "w") as fh:
                for i, (a, b, rs) in enumerate(groups[p * size:(p + 1) * size], p * size + 1):
                    if rng.random() < 0.5:
                        a, b = b, a
                    fh.write(f"## PAIR {i}\n{line('A', a)}\n{line('B', b)}\n\n")
                    for r in rs:
                        key.write(f"{i}\t{r[0]}\t{a.get('id')}\t{b.get('id')}\t{r[6]}\t{r[7]}\n")
    print(f"{len(rows)} pair rows, {len(groups)} pairs to judge, {parts} sheets in {outdir}")


def main(argv):
    if argv[:1] == ["pairs"] and len(argv) == 4:
        w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
        w.writerows(pairs(*argv[1:]))
    elif argv[:1] == ["sheets"] and len(argv) == 4:
        sheets(argv[1], argv[2], int(argv[3]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
