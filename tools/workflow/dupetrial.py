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
8. routes: `route jpair` for every pair STYLE 9 sends to the FRUS lookup, the owner's questionnaire or the new judging.
11. tally: the count of duplicates per patch (STYLE 10), with the entries each patch wrote, and the sample's line.
10. questpage OUT: the owner's questionnaire (STYLE 9) as a page, and quest.tsv beside it.
9. prep OUTDIR: the sheets for STYLE 9's lookup, the calibration and the new judging (see prep()).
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


SAMPLE_PAGE = {
    "key": "dupes-owner-sample-v1", "title": "Duplicates sample: the two open questions",
    "intro": ["The judges split on these pairs, and the split turns on a question the rules don't settle. Mark each pair the way you'd rule. Then, if you like, open \"What the judges said\". The order within each question is random, so the first twenty of either section are as fair a sample as all of them.",
              "Your marks stay in this browser and nowhere else. When you're done, or want to stop, use \"Copy my answers\" at the foot and paste the text to me."],
    "sections": [
        {"key": "meeting", "tag": "M", "title": "The meeting question",
         "intro": ["An act done elsewhere is reported at a meeting, and the reader entered it on its own, beside the meeting or beside another item of it. Is it an item of the meeting, and so an overlap (C7 asks one entry for a sitting, with parts only where it runs long), or an act of its own, and so no duplicate?",
                   "Half of these are two reported acts told at one meeting, each entered on its own. The other half are the meeting's item and the reported act. Neither entry names the other as its part."],
         "choices": [["item", "Item of the meeting: an overlap"], ["own", "An act of its own: no duplicate"], ["cant", "Can't tell"]]},
        {"key": "told", "tag": "T", "title": "The passing-mention question",
         "intro": ["One entry's line names the other entry's act in a clause, for instance as planned, as the subject of a comment, or as \"the diversion\", without giving its substance. Does that clause tell the act, and so overlap the other entry, or does it only name it, and so leave no duplicate?"],
         "choices": [["tells", "It tells the act: an overlap"], ["names", "It only names it: no duplicate"], ["cant", "Can't tell"]]}]}

DUP = [["dup", "A duplicate or an overlap"], ["not", "Not a duplicate"], ["cant", "Can't tell"]]
QUEST_PAGE = {
    "key": "dupes-owner-quest-v1", "title": "Duplicates questionnaire",
    "intro": ["The last pairs of the duplicate trial that need your eye. Your rules of Dec. 17 on the reported act and the passing mention hold here too: a judge is applying them to about 700 other pairs now. Mark each pair, add a note if you like, and only then open \"What the judges said\". In the trial, \"told\" meant one line carries the substance of the other's act; \"part\", two items of one sitting entered apart; \"heard\", an act told at a meeting and entered beside it.",
              "Your marks stay in this browser and nowhere else. When you're done, or want to stop, use \"Copy my answers\" at the foot and paste the text to me."],
    "sections": [
        {"key": "other", "tag": "Q", "title": "Splits on other grounds",
         "intro": ["The judges split on these, and not over the reported act or the passing mention: a report made afterwards and the act it reports, a visit and a talk during it, one paper entered in pieces, and a few others. The line in italics is the sorter's note on what the split turns on."],
         "choices": DUP},
        {"key": "joined", "tag": "J", "title": "Joined by a field, but called the same",
         "intro": ["These pairs are joined by a part_of or follows field, which the judges' sheets did not show. Both judges still found that the two entries record the same act, or that one tells the other's. Is the link right, or is the pair a duplicate all the same?"],
         "choices": [["dup", "A duplicate despite the link"], ["not", "The link is right: not a duplicate"], ["cant", "Can't tell"]]},
        {"key": "agreed", "tag": "A", "title": "Agreed pairs, as a check",
         "intro": ["Twenty pairs drawn at random from those on which both judges agreed, duplicate or not, without \"heard\" or \"told\". They check the judges' agreement against your own reading."],
         "choices": DUP}]}


def page(out, spec, rows, root=".", key_name="sample.tsv"):
    """A reading page (tools/workflow/ownerpage.html) of the judges' pairs: SPEC gives its title, intro and sections;
    ROWS are (section, jpair, why) in the page's order. Each pair's entries and both judges' verdicts and quotes go in.
    OUT is written, and beside it KEY_NAME: `n section jpair`."""
    import json
    want = {j for _, j, _ in rows}
    v = verdicts_all(root)
    ents = {j: (a, b) for j, a, b in judgeentries(root) if j in want}
    keep = ("id", "thread", "also", "when", "c", "n", "part_of", "follows")
    one = lambda e: {k: e[k] for k in keep if e.get(k)}
    pairs = [{"q": q, "jpair": j, "why": w, "a": one(ents[j][0]), "b": one(ents[j][1]),
              "sonnet": v.get(j, {}).get("sonnet", ("", "")), "opus": v.get(j, {}).get("opus", ("", ""))} for q, j, w in rows]
    html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ownerpage.html")).read()
    data = json.dumps(dict(spec, pairs=pairs), ensure_ascii=False).replace("</", "<\\/")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w") as fh:
        fh.write(html.replace("/*DATA*/{}", data).replace("/*TITLE*/", spec["title"]))
    with open(os.path.join(os.path.dirname(os.path.abspath(out)), key_name), "w") as fh:
        fh.write("n\tsection\tjpair\n" + "".join(f"{i}\t{q}\t{j}\n" for i, (q, j, _) in enumerate(rows, 1)))
    return pairs


def ownerpage(out, root="."):
    """The owner's sample (STYLE 8) as a page."""
    return page(out, SAMPLE_PAGE, [(q, j, w) for q, j, _, w in ownersample(root)], root)


def questpage(out, root=".", seed=1961):
    """The owner's questionnaire (STYLE 9's QUEST) as a page, each section shuffled (seed 1961); quest.tsv beside it."""
    judge = os.path.join(root, "notes", "dupes-trial", "judge")
    why = {r["jpair"]: r["why"] for r in csv.DictReader(open(os.path.join(judge, "splits.tsv")), delimiter="\t")}
    joined = {r["jpair"]: r["links"] for r in csv.DictReader(open(os.path.join(judge, "links.tsv")), delimiter="\t") if r["links"]}
    r, rng, rows = routes(root, seed), random.Random(seed), []
    for sec, pick in (("other", lambda j: j in why and j not in joined), ("joined", lambda j: j in joined),
                      ("agreed", lambda j: j not in why and j not in joined)):
        mine = [(sec, j, why.get(j) or ("joined: " + joined[j] if j in joined else "")) for j in r["quest"] if pick(j)]
        rng.shuffle(mine)
        rows += mine
    return page(out, QUEST_PAGE, rows, root, "quest.tsv")


# STYLE 9: after the owner's 70 answers (Dec. 17, 2026): which pairs go where. LOOKUP: the splits that turn on a fact in
# FRUS. QUEST: the owner's questionnaire: the splits that fit neither question, the pairs joined by a field on which both
# judges still found the same act or one telling the other, and AGREED pairs both judges settled without `heard` or
# `told`. REJUDGE: every other pair, not joined by a field, that a judge called `heard` or `told`, or that the judges split
# on over the reported act or the passing mention: a judge applies the owner's rules to them.
LOOKUP = ("fact", "memo-sitting")
QUEST = ("report", "other", "visit", "paper-pieces", "link")
AGREED = 20


def verdicts_all(root="."):
    judge, out = os.path.join(root, "notes", "dupes-trial", "judge"), {}
    for who in ("sonnet", "opus"):
        for k in range(1, 31):
            for r in csv.DictReader(open(os.path.join(judge, f"{who}-{k}.tsv")), delimiter="\t"):
                if (r["pair"] or "").isdigit():      # a judge's stray progress line ("# done PAIR 20") is not a verdict
                    out.setdefault(r["pair"], {})[who] = (r["verdict"], r.get("quote") or "")
    return out


def routes(root=".", seed=1961):
    """{"lookup": [...], "quest": [...], "rejudge": [...]}: jpairs, in jpair order (STYLE 9)."""
    judge = os.path.join(root, "notes", "dupes-trial", "judge")
    joined = {r["jpair"] for r in csv.DictReader(open(os.path.join(judge, "links.tsv")), delimiter="\t") if r["links"]}
    sort = {r["jpair"]: r["question"] for r in csv.DictReader(open(os.path.join(judge, "splits.tsv")), delimiter="\t")}
    v = verdicts_all(root)
    dup = lambda x: x in ("same", "part", "told")
    say = lambda j: (v[j].get("sonnet", ("",))[0], v[j].get("opus", ("",))[0])
    num = lambda xs: sorted(xs, key=int)
    lookup = num(j for j, q in sort.items() if q in LOOKUP and j not in joined)
    quest = num(j for j, q in sort.items() if q in QUEST and j not in joined)
    quest += num(j for j in v if j in joined and all(x in ("same", "told") for x in say(j)))
    rejudge = num(j for j in v if j not in joined and j not in lookup and j not in quest and
                  ({"heard", "told"} & set(say(j)) or sort.get(j) in ("two-reported", "heard-or-part", "told-clause", "heard-unrelated")))
    pool = num(j for j in v if j not in joined and j not in sort and j not in rejudge and dup(say(j)[0]) == dup(say(j)[1]))
    quest += num(random.Random(seed).sample(pool, AGREED))
    return {"lookup": lookup, "quest": quest, "rejudge": rejudge}


def subsheets(outdir, jpairs, parts, root=".", stem="part"):
    """Sheets of the given judges' pairs, by their own jpair numbers, as judgesheets lays them out."""
    want, ents = set(jpairs), {}
    for j, a, b in judgeentries(root):
        if j in want:
            ents[j] = (a, b)
    os.makedirs(outdir, exist_ok=True)
    size = -(-len(jpairs) // parts)
    for k in range(parts):
        with open(os.path.join(outdir, f"{stem}-{k + 1}.txt"), "w") as fh:
            for j in jpairs[k * size:(k + 1) * size]:
                a, b = ents[j]
                fh.write(f"## PAIR {j}\n" + "\n".join(block("A", a) + block("B", b)) + "\n\n")
    return ents


def prep(outdir, root=".", main_parts=6):
    """STYLE 9's sheets: OUTDIR/main-<k>.txt (REJUDGE), lookup.txt (LOOKUP, with each judge's verdict and the sorter's
    question), examples-all.txt (the owner's 70 answers under their pairs) and, for the calibration, the owner's pairs
    in two halves (odd and even n within each question): examples-<h>.txt with the answers, test-<h>.txt without,
    judged against the other half's examples. The questionnaire's pairs are listed in quest.txt."""
    r = routes(root)
    subsheets(outdir, r["rejudge"], main_parts, root, "main")
    v = verdicts_all(root)
    why = {x["jpair"]: x["why"] for x in csv.DictReader(open(os.path.join(root, "notes", "dupes-trial", "judge", "splits.tsv")), delimiter="\t")}
    ents = subsheets(outdir, r["lookup"], 1, root, "lookup")
    with open(os.path.join(outdir, "lookup-1.txt"), "a") as fh:
        fh.write("## THE JUDGES\n" + "".join(f"PAIR {j}: Sonnet {v[j]['sonnet'][0]} ({v[j]['sonnet'][1]}); Opus {v[j]['opus'][0]} "
                                            f"({v[j]['opus'][1]}); the question: {why.get(j, '')}\n" for j in r["lookup"]))
    own = list(csv.DictReader(open(os.path.join(root, "notes", "dupes-trial", "owner", "answers.tsv")), delimiter="\t"))
    for x in own:                       # M18: the owner gave M11's answer (Dec. 17)
        if x["n"] == "M18" and not x["ruling"]:
            x["ruling"] = "item"
    ents = {j: (a, b) for j, a, b in judgeentries(root) if j in {x["jpair"] for x in own}}
    def write(name, rows, answers):
        with open(os.path.join(outdir, name), "w") as fh:
            for x in rows:
                a, b = ents[x["jpair"]]
                fh.write(f"## PAIR {x['jpair']}\n" + "\n".join(block("A", a) + block("B", b)) + "\n")
                if answers:
                    fh.write(f"OWNER ({'the reported act' if x['question'] == 'meeting' else 'the passing mention'}): "
                             f"{x['ruling']}" + (f" -- {x['note'].strip()}" if x["note"].strip() else "") + "\n")
                fh.write("\n")
    half = {1: [x for x in own if int(x["n"][1:]) % 2], 2: [x for x in own if not int(x["n"][1:]) % 2]}
    write("examples-all.txt", own, True)
    for h in (1, 2):
        write(f"examples-{h}.txt", half[h], True)
        write(f"test-{h}.txt", half[3 - h], False)
    with open(os.path.join(outdir, "quest.txt"), "w") as fh:
        fh.write("\n".join(r["quest"]) + "\n")
    return r


# STYLE 10: the trial's count of duplicates (README, measure 1), from every verdict in hand: the owner's own answers
# first; a pair joined by part_of or follows is no duplicate (the owner, Dec. 16), save the 11 sent to the owner; the FRUS
# lookup; the new judging under the owner's rules (STYLE 9); else the two first judges where they agree. A pair still
# with the owner, or ruled `unsure`, is "open". Duplicates: `same`, `part`, `told`, `item`, `tells` (and the owner's
# "item", "tells", "dup").
DUPS = ("same", "part", "told", "item", "tells", "dup")


def final(root="."):
    """{jpair: (status, source)}: status "dup", "no" or "open"; source the verdict it rests on."""
    tdir = os.path.join(root, "notes", "dupes-trial")
    rows = lambda f: [r for r in csv.DictReader(open(f), delimiter="\t") if (r.get("pair") or r.get("jpair") or "").isdigit()] if os.path.exists(f) else []
    owner = {}
    for name in ("answers.tsv", "quest-answers.tsv"):
        for r in rows(os.path.join(tdir, "owner", name)):
            owner[r["jpair"]] = r["ruling"] or ("item" if r["n"] == "M18" else "")   # M18: M11's answer (owner, Dec. 17)
    new = {r["pair"]: r["verdict"] for k in range(1, 7) for r in rows(os.path.join(tdir, "rejudge", f"main-{k}", "verdicts.tsv"))}
    look = {r["pair"]: r["verdict"] for r in rows(os.path.join(tdir, "lookup", "verdicts.tsv"))}
    joined = {r["jpair"] for r in csv.DictReader(open(os.path.join(tdir, "judge", "links.tsv")), delimiter="\t") if r["links"]}
    r, v, out = routes(root), verdicts_all(root), {}
    quest = set(r["quest"]) - set(r["quest"][-AGREED:])        # the agreed pairs are a check, settled by the judges
    st = lambda x: "dup" if x in DUPS else "open" if x in ("unsure", "cant", "") else "no"
    for j in v:
        if j in owner and owner[j]:
            out[j] = (st(owner[j]), "owner")
        elif j in quest:
            out[j] = ("open", "owner, waiting")
        elif j in joined:
            out[j] = ("no", "joined by a field")
        elif j in r["lookup"]:
            out[j] = (st(look.get(j, "")), "FRUS lookup")
        elif j in r["rejudge"]:
            out[j] = (st(new.get(j, "")), "new judging")
        else:
            s, o = (v[j].get(w, ("",))[0] for w in ("sonnet", "opus"))
            out[j] = (st(s), "first judges") if (s in DUPS) == (o in DUPS) else ("open", "first judges split")
    return out


def entries_written(root="."):
    """{label: number of calendar entries the patch adds}."""
    import yaml
    pdir, out = os.path.join(root, "notes", "dupes-trial", "patches"), {}
    for f in sorted(os.listdir(pdir)):
        if f.endswith(".yaml"):
            ops = (yaml.safe_load(open(os.path.join(pdir, f))) or {}).get("ops") or []
            out[f[:-5]] = sum(1 for op in ops if isinstance(op, dict) and "add" in op and
                              str(((op["add"] or {}).get("entry") or {}).get("id", "")).startswith("cal."))
    return out


def fold(pairs):
    """Entries to fold or trim: a small set of entries that touches every duplicate pair, chosen greedily (the entry in
    most pairs first). One entry split out of a sitting overlaps each item of it, so pairs overcount the work."""
    pairs, k = {frozenset(x) for x in pairs}, 0
    while pairs:
        top = max(sorted({i for x in pairs for i in x}), key=lambda i: sum(i in x for x in pairs))
        pairs, k = {x for x in pairs if top not in x}, k + 1
    return k


def tally(root="."):
    """Rows (label, entries, dup, open, per 100 entries, entries to fold, per 100) for each patch, from the raised
    pairs, and the sample's line."""
    fin, labels = final(root), {}
    for b in ("s1", "s2"):
        for r in csv.DictReader(open(os.path.join(root, SCREEN, f"key-{b}.tsv")), delimiter="\t"):
            labels.setdefault((b, r["pair"]), set()).add((r["label"], r["a_id"], r["b_id"]))
    count, sample, edges = {}, {"dup": 0, "no": 0, "open": 0}, {}
    for r in csv.DictReader(open(os.path.join(root, SCREEN, "key-judge.tsv")), delimiter="\t"):
        status = fin[r["jpair"]][0]
        if r["drawn"] == "sample":
            sample[status] += 1
            continue
        for lab in {x[0] for x in labels[(r["batch"], r["screen_pair"])]}:
            c = count.setdefault(lab, {"dup": 0, "no": 0, "open": 0})
            c[status] += 1
        if status == "dup":
            for lab, a, b in labels[(r["batch"], r["screen_pair"])]:
                edges.setdefault(lab, set()).add((a, b))
    n, per = entries_written(root), lambda x, lab: round(100 * x / n[lab], 1) if n.get(lab) else 0
    out = [(lab, n.get(lab, 0), c["dup"], c["open"], per(c["dup"], lab), fold(edges.get(lab, ())), per(fold(edges.get(lab, ())), lab))
           for lab, c in sorted(count.items())]
    return out, sample


def armpairs(prefix, root="."):
    """[(label, a_id, b_id, status, source, jpair)] for the patches whose label starts with prefix ("A-" and "-audit"
    in it: arm A's audited patches), the pairs judged duplicate or left open, for the merger of that arm."""
    fin, out = final(root), set()
    labels = {}
    for b in ("s1", "s2"):
        for r in csv.DictReader(open(os.path.join(root, SCREEN, f"key-{b}.tsv")), delimiter="\t"):
            labels.setdefault((b, r["pair"]), set()).add((r["label"], r["a_id"], r["b_id"]))
    for r in csv.DictReader(open(os.path.join(root, SCREEN, "key-judge.tsv")), delimiter="\t"):
        status, source = fin[r["jpair"]]
        if r["drawn"] == "sample" or status == "no":
            continue
        for lab, a, b in labels[(r["batch"], r["screen_pair"])]:
            if lab.startswith(prefix) and lab.endswith("-audit"):
                out.add((lab, a, b, status, source, r["jpair"]))
    return sorted(out)


def main(argv):
    if argv[:1] == ["armpairs"] and len(argv) == 2:
        sys.stdout.write("label\ta_id\tb_id\tstatus\tsource\tjpair\n" + "".join("\t".join(r) + "\n" for r in armpairs(argv[1])))
        return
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
    elif argv[:1] == ["tally"] and len(argv) == 1:
        rows, sample = tally()
        print("label\tentries\tdup\topen\tper100\tfold\tfold_per100\n" + "".join("\t".join(map(str, r)) + "\n" for r in rows) + f"sample of the screen's distinct pairs: {sample}")
    elif argv[:1] == ["questpage"] and len(argv) == 2:
        print(f"{len(questpage(argv[1]))} pairs in {argv[1]}")
    elif argv[:1] == ["prep"] and len(argv) == 2:
        print({k: len(x) for k, x in prep(argv[1]).items()})
    elif argv[:1] == ["routes"] and len(argv) == 1:
        sys.stdout.write("route\tjpair\n" + "".join(f"{k}\t{j}\n" for k, js in routes().items() for j in js))
    elif argv[:1] == ["judgesheets"] and len(argv) >= 5:
        judgesheets(argv[1], int(argv[2]), int(argv[3]), argv[4:])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
