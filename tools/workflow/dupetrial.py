"""STYLE: the candidate pairs of the duplicate trials, and sheets of them for the judges (notes/dupes-trial/README.md,
measures 1 and 3; the owner's order of Dec. 16, 2026). Reads only; writes only what it is told to.

    python3 tools/workflow/dupetrial.py pairs WORKTREE PATCH LABEL >> PAIRS.tsv
    python3 tools/workflow/dupetrial.py sheets PAIRS.tsv OUTDIR PARTS
    python3 tools/workflow/dupetrial.py judgesheets OUTDIR PARTS SAMPLE BATCH...
    python3 tools/workflow/dupetrial.py ownerpage notes/dupes-trial/owner/sample.html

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
6. judgelinks: `jpair links` for every pair of the judges' key, from links() (STYLE 7).
7. ownerpage OUT: the owner's sample of the two questions the judges split on (STYLE 8), as a page: OUT, and
   sample.tsv beside it.
5. judgesheets OUTDIR PARTS SAMPLE BATCH...: the judges' sheets (README, measure 1, as amended Dec. 16): every pair
   a screen sheet of BATCH (a name such as s1, read from notes/dupes-trial/screen/BATCH-*.tsv and key-BATCH.tsv) does not
   call `distinct`, and SAMPLE pairs (seed 1961) drawn from all the batches' `distinct` pairs together. A pair with no
   screen verdict is judged. Each entry is shown whole: its id (so a See in the other's note can be read; ids are
   handed out by each arm, so one id may name another entry on another pair), its thread, its `when`, its `part_of` and `follows`
   (added Dec. 16, after the first judging: those sheets lacked them, and 917 of the 3,600 pairs are joined by them;
   `links` gives each), its `c`, and its whole note, each cut into lines of at
   most WRAP characters (a reading tool cuts longer lines). Shuffled (seed 1961). OUTDIR/key.tsv: `jpair batch
   screen_pair verdict drawn` (drawn: "raised" or "sample"). The entries are found from the key's label: the worktree
   `.claude/worktrees/dup-<arm>` and the patch `notes/dupes-trial/patches/<label>.yaml`.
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
    worktree = os.path.abspath(worktree)   # glob then gives absolute paths, which are opened as they are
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


WRAP = 600
SCREEN = os.path.join("notes", "dupes-trial", "screen")


def verdicts(batch, root="."):
    """{screen pair: verdict} of the screen's output files of BATCH."""
    import glob
    out = {}
    for f in glob.glob(os.path.join(root, SCREEN, batch + "-*.tsv")):
        for r in csv.reader(open(f), delimiter="\t"):
            if len(r) >= 4 and r[0].isdigit():
                out[int(r[0])] = r[3].strip().lower()
    return out


WORDS = {"same", "part", "told", "unsure", "distinct"}


def checkscreen(batch, root="."):
    """STYLE 6: problems in BATCH's screen files against its key: pairs missing, repeated, with ids not the key's, or a verdict not one of WORDS."""
    import glob
    ids, rows = {}, {}
    for r in csv.DictReader(open(os.path.join(root, SCREEN, f"key-{batch}.tsv")), delimiter="\t"):
        ids.setdefault(int(r["pair"]), {r["a_id"], r["b_id"]})
    for f in sorted(glob.glob(os.path.join(root, SCREEN, batch + "-*.tsv"))):
        for r in csv.reader(open(f), delimiter="\t"):
            if len(r) >= 4 and r[0].isdigit():
                rows.setdefault(int(r[0]), []).append((os.path.basename(f), r))
    out = []
    for p in sorted(ids):
        got = rows.get(p, [])
        if not got:
            out.append(f"{p}\tmissing")
            continue
        if len(got) > 1:
            out.append(f"{p}\trepeated in " + ", ".join(f for f, _ in got))
        f, r = got[-1]
        if {r[1].strip(), r[2].strip()} != ids[p]:
            out.append(f"{p}\tids {r[1]} {r[2]} not the key's ({f})")
        if r[3].strip().lower() not in WORDS:
            out.append(f"{p}\tverdict {r[3]!r} ({f})")
    out += [f"{p}\tnot in the key" for p in sorted(set(rows) - set(ids))]
    return out


def choose(keyed, verdict, sample, seed=1961):
    """STYLE 5: [(batch, pair, verdict, drawn)]: every pair not called distinct, and SAMPLE of the distinct ones."""
    raised = [(b, p, verdict.get((b, p), ""), "raised") for b, p in keyed if verdict.get((b, p)) != "distinct"]
    plain = [(b, p, "distinct", "sample") for b, p in keyed if verdict.get((b, p)) == "distinct"]
    rng = random.Random(seed)
    return raised + rng.sample(plain, min(sample, len(plain)))


def linked(v):
    """The ids a `part_of` or `follows` value names: one id, a list of ids, or a list of {id: ...} mappings."""
    if isinstance(v, str):
        return {v}
    out = set()
    for x in v or []:
        out |= {x} if isinstance(x, str) else {y for y in (x or {}).values() if isinstance(y, str)} if isinstance(x, dict) else set()
    return out


def links(a, b, a_id, b_id):
    """STYLE 7: how A and B are joined by their fields: "A part_of", "B follows" and the like, or "siblings" (parts of one
    sitting); "" if not. The judges' first sheets did not show these fields; a pair they join is linked, as by a See."""
    out = [f"{t} {k}" for x, other, t in ((a, b_id, "A"), (b, a_id, "B")) for k in ("part_of", "follows") if other in linked(x.get(k))]
    if linked(a.get("part_of")) & linked(b.get("part_of")):
        out.append("siblings")
    return ";".join(out)


def block(tag, e):
    import textwrap
    one = lambda s: " ".join(str(s or "").split())
    also = "+".join(str(t) for t in (e.get("also") or []))
    out = [f"{tag} id: " + str(e.get("id") or ""), f"{tag} thread: " + str(e.get("thread") or "") + ("+" + also if also else ""), f"{tag} when: " + one(e.get("when"))]
    out += [f"{tag} {k}: " + ", ".join(sorted(linked(e.get(k)))) for k in ("part_of", "follows") if linked(e.get(k))]
    for name, text in (("line", e.get("c")), ("note", e.get("n"))):
        parts = textwrap.wrap(one(text), WRAP) or [""]
        out += [f"{tag} {name}: " + parts[0]] + [f"{tag} {name} (cont.): " + t for t in parts[1:]]
    return out


def judgesheets(outdir, parts, sample, batches, root="."):
    keyed, labels, verdict = [], {}, {}
    for b in batches:
        v = verdicts(b, root)
        for line in checkscreen(b, root):    # a row whose ids are not its pair's may be another pair's verdict: the judges read it
            if "\tids " in line:
                v.pop(int(line.split("\t")[0]), None)
        seen = set()
        for r in csv.DictReader(open(os.path.join(root, SCREEN, f"key-{b}.tsv")), delimiter="\t"):
            p = int(r["pair"])
            labels.setdefault((b, p), (r["label"], r["a_id"], r["b_id"]))
            if p not in seen:
                seen.add(p)
                keyed.append((b, p))
                if p in v:
                    verdict[(b, p)] = v[p]
    chosen = choose(keyed, verdict, sample)
    rng = random.Random(1961)
    rng.shuffle(chosen)
    _, _, store = load_bib(os.path.join(root, ".claude", "worktrees", "dup-A"))
    tree = tree_entries(store.Series())
    cache = {}
    os.makedirs(outdir, exist_ok=True)
    size = -(-len(chosen) // parts)
    with open(os.path.join(outdir, "key.tsv"), "w") as key:
        key.write("jpair\tbatch\tscreen_pair\tverdict\tdrawn\n")
        for k in range(parts):
            with open(os.path.join(outdir, f"part-{k + 1}.txt"), "w") as fh:
                for j, (b, p, v, drawn) in enumerate(chosen[k * size:(k + 1) * size], k * size + 1):
                    label, a_id, b_id = labels[(b, p)]
                    wt = os.path.join(root, ".claude", "worktrees", "dup-" + label.split("-")[0])
                    patch = os.path.abspath(os.path.join(root, "notes", "dupes-trial", "patches", label + ".yaml"))
                    if (wt, patch) not in cache:
                        cache[(wt, patch)] = patch_entries(wt, patch)
                    mine = cache[(wt, patch)]
                    a, bb = mine.get(a_id) or tree.get(a_id), mine.get(b_id) or tree.get(b_id)
                    fh.write(f"## PAIR {j}\n" + "\n".join(block("A", a or {}) + block("B", bb or {})) + "\n\n")
                    key.write(f"{j}\t{b}\t{p}\t{v}\t{drawn}\n")
    print(f"{len(chosen)} pairs to judge ({sum(1 for c in chosen if c[3] == 'raised')} raised, "
          f"{sum(1 for c in chosen if c[3] == 'sample')} drawn), {parts} sheets in {outdir}")


def judgeentries(root="."):
    """(jpair, a, b) for every pair of the judges' key (notes/dupes-trial/screen/key-judge.tsv): its two entries."""
    labels = {}
    for b in ("s1", "s2"):
        for r in csv.DictReader(open(os.path.join(root, SCREEN, f"key-{b}.tsv")), delimiter="\t"):
            labels.setdefault((b, int(r["pair"])), (r["label"], r["a_id"], r["b_id"]))
    _, _, store = load_bib(os.path.join(root, ".claude", "worktrees", "dup-A"))
    tree, cache = tree_entries(store.Series()), {}
    for r in csv.DictReader(open(os.path.join(root, SCREEN, "key-judge.tsv")), delimiter="\t"):
        label, a_id, b_id = labels[(r["batch"], int(r["screen_pair"]))]
        wt = os.path.join(root, ".claude", "worktrees", "dup-" + label.split("-")[0])
        patch = os.path.abspath(os.path.join(root, "notes", "dupes-trial", "patches", label + ".yaml"))
        if (wt, patch) not in cache:
            cache[(wt, patch)] = patch_entries(wt, patch)
        mine = cache[(wt, patch)]
        yield r["jpair"], mine.get(a_id) or tree.get(a_id) or {"id": a_id}, mine.get(b_id) or tree.get(b_id) or {"id": b_id}


def judgelinks(root="."):
    """Rows `jpair links` for the judges' key: links() of each pair's entries."""
    return [(j, links(a, b, a.get("id"), b.get("id"))) for j, a, b in judgeentries(root)]


# STYLE 8: the owner's own sample of the two open questions (owner, Dec. 16, 2026, night): pairs on which the judges
# split, none joined by part_of or follows, drawn (seed 1961) by the sorters' question.
OWNER = {"meeting": (("two-reported", 20), ("heard-or-part", 20)), "told": (("told-clause", 30),)}


def ownersample(root=".", seed=1961):
    """[(question, jpair, sort, why)]: OWNER's draw from notes/dupes-trial/judge/splits.tsv, leaving out the pairs
    links.tsv joins; within a question, shuffled."""
    judge = os.path.join(root, "notes", "dupes-trial", "judge")
    joined = {r["jpair"] for r in csv.DictReader(open(os.path.join(judge, "links.tsv")), delimiter="\t") if r["links"]}
    rows = [r for r in csv.DictReader(open(os.path.join(judge, "splits.tsv")), delimiter="\t") if r["jpair"] not in joined]
    rng, out = random.Random(seed), []
    for q, groups in OWNER.items():
        mine = []
        for sort, n in groups:
            pool = sorted((r for r in rows if r["question"] == sort), key=lambda r: int(r["jpair"]))
            mine += [(q, r["jpair"], sort, r["why"]) for r in rng.sample(pool, min(n, len(pool)))]
        rng.shuffle(mine)
        out += mine
    return out


def ownerpage(out, root="."):
    """The owner's sample as JSON for the page (tools/workflow/ownerpage.html): each pair's entries and the two
    judges' verdicts and quotes; OUT is written, and the key beside it as sample.tsv."""
    import json
    judge = os.path.join(root, "notes", "dupes-trial", "judge")
    chosen = ownersample(root)
    want = {j for _, j, _, _ in chosen}
    said = {}
    for who in ("sonnet", "opus"):
        for k in range(1, 31):
            for r in csv.DictReader(open(os.path.join(judge, f"{who}-{k}.tsv")), delimiter="\t"):
                if r["pair"] in want:
                    said[(who, r["pair"])] = (r["verdict"], r.get("quote") or "")
    ents = {j: (a, b) for j, a, b in judgeentries(root) if j in want}
    keep = ("id", "thread", "also", "when", "c", "n", "part_of", "follows")
    one = lambda e: {k: e[k] for k in keep if e.get(k)}
    data = [{"q": q, "jpair": j, "sort": s, "why": w, "a": one(ents[j][0]), "b": one(ents[j][1]),
             "sonnet": said.get(("sonnet", j), ("", "")), "opus": said.get(("opus", j), ("", ""))} for q, j, s, w in chosen]
    html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ownerpage.html")).read()
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w") as fh:
        fh.write(html.replace("/*DATA*/[]", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")))
    with open(os.path.join(os.path.dirname(os.path.abspath(out)), "sample.tsv"), "w") as fh:
        fh.write("n\tquestion\tjpair\tsort\n" + "".join(f"{i}\t{q}\t{j}\t{s}\n" for i, (q, j, s, _) in enumerate(chosen, 1)))
    return data


def main(argv):
    if argv[:1] == ["pairs"] and len(argv) == 4:
        w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
        w.writerows(pairs(*argv[1:]))
    elif argv[:1] == ["sheets"] and len(argv) == 4:
        sheets(argv[1], argv[2], int(argv[3]))
    elif argv[:1] == ["checkscreen"] and len(argv) == 2:
        bad = checkscreen(argv[1])
        print("\n".join(bad) or "0 problems")
    elif argv[:1] == ["judgelinks"] and len(argv) == 1:
        sys.stdout.write("jpair\tlinks\n" + "".join(f"{j}\t{k}\n" for j, k in judgelinks()))
    elif argv[:1] == ["ownerpage"] and len(argv) == 2:
        print(f"{len(ownerpage(argv[1]))} pairs in {argv[1]}")
    elif argv[:1] == ["judgesheets"] and len(argv) >= 5:
        judgesheets(argv[1], int(argv[2]), int(argv[3]), argv[4:])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
