"""STYLE: a test of the matching pass, the job that reads the pairs the merge flags and says which are one act (the
owner, Dec. 16, 2026: "the revised question on the Haiku matching pass"; notes/workflow-trial.md). Reads only, but
for the sheets and the key it writes.

    python3 tools/workflow/matchtest.py sheets REV OUTDIR PARTS     the sheets and the key (OUTDIR/key.tsv)
    python3 tools/workflow/matchtest.py score KEY VERDICTS...       each answer against the key

1. The pairs, each with a label the job does not see:
   - `same`: the joined pairs of earlier runs whose two entries carry the same date, each entry as its patch first
     added it (inbox/merged/; workflow/dupes_test.py), and the trial's sure ones (TRIAL);
   - `part`, `told`, `distinct`, `unsure`: the trial's own (TRIAL), as they stood at REV;
   - `distinct`: every other pair the merge's old flag raised on trial A (notes/workflow-trial/haiku-*.tsv), which
     the full comparison by Opus passed over, as they stood at REV.
   A pair labelled in TRIAL keeps that label whatever else holds it.
2. The pairs are shuffled (a fixed seed) and numbered; a sheet holds a run of them: "## PAIR n", then line A and line
   B as tools/workflow/flagsheets.py writes them. Which entry is A is drawn too.
3. The key: OUTDIR/key.tsv, `pair a_id b_id label origin` (origin: joined, trial, flag).
4. `score` reads the jobs' outputs (`pair a_id b_id verdict quote`, one row a pair) and prints, for each label, how many
   pairs got each verdict; then every pair of label same, part or told that was answered `distinct`, and every pair
   with no answer. A pair is "raised" when its verdict is anything but `distinct`.
"""
import collections
import csv
import glob
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bib import dupes, store  # noqa: E402
import flagsheets  # noqa: E402

TRIAL = {
    ("cal.1960-10-27.italy-2", "cal.1960-10-27.italy"): "same",
    ("cal.1961-03.latin-america-3", "cal.1961-03.latin-america-2"): "same",
    ("cal.1961-02-08.congo-lumumba-2", "cal.1961-02-08.congo-lumumba"): "unsure",
    ("cal.1961-02-09.congo-lumumba-3", "cal.1961-02-09.congo-lumumba-2"): "unsure",
    ("cal.1961-02-09.congo-lumumba-4", "cal.1961-02-09.congo-lumumba-2"): "unsure",
    ("cal.1961-03-02.testing-2", "cal.1961-03-02.testing"): "told",
    ("cal.1961-02-07.foreign-aid", "cal.1961-02-07.foreign-aid-2"): "distinct",
    ("cal.1961-02-06.burma", "cal.1961-02-06.transition-and-staff-2"): "part",
    ("cal.1961-02-06.congo-15", "cal.1961-02-06.congo-7"): "part",
    ("cal.1961-02-06.congo-16", "cal.1961-02-06.congo-7"): "part",
    ("cal.1961-02-06.congo-lumumba-2", "cal.1961-02-06.congo-7"): "part",
    ("cal.1961-02-09.foreign-aid", "cal.1961-02-09.transition-and-staff-nsc"): "part",
    ("cal.1961-02-14.congo-9", "cal.1961-02-14.latin-america-dominican-republic"): "part",
}
RAISE = ("same", "part", "told")


def joined_same_day(series, adds):
    """[(kept, dropped)] as first added, for the joined pairs whose entries carry one date."""
    out = []
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for _, e in lst.entries():
            for a in store.as_list(e.get("aliases")):
                x, y = adds.get(e["id"]), adds.get(str(a))
                if x and y and str(x.get("date")) == str(y.get("date")):
                    out.append((x, y))
    return out


def flag_pairs():
    out = []
    for f in sorted(glob.glob(os.path.join(store.ROOT, "notes", "workflow-trial", "haiku-*.tsv"))):
        with open(f, encoding="utf-8") as fh:
            for r in csv.reader(fh, delimiter="\t"):
                if len(r) >= 3 and r[0].isdigit():
                    out.append((r[1], r[2]))
    return out


def build(trial_ents, joined, flagged, seed=1961):
    """STYLE 1, 2: [(a, b, label, origin)], shuffled, each pair once."""
    seen, out = set(), []

    def put(x, y, label, origin):
        k = frozenset((x["id"], y["id"]))
        if k not in seen:
            seen.add(k)
            out.append((x, y, label, origin))

    for (a, b), label in TRIAL.items():
        if a in trial_ents and b in trial_ents:
            put(trial_ents[a], trial_ents[b], label, "trial")
    for x, y in joined:
        put(x, y, "same", "joined")
    for a, b in flagged:
        if a in trial_ents and b in trial_ents:
            put(trial_ents[a], trial_ents[b], "distinct", "flag")
    rng = random.Random(seed)
    rng.shuffle(out)
    return [(y, x, label, origin) if rng.random() < 0.5 else (x, y, label, origin) for x, y, label, origin in out]


def sheets(pairs):
    return ["## PAIR %d\n%s\n%s" % (i, flagsheets.line("A", a), flagsheets.line("B", b))
            for i, (a, b, _, _) in enumerate(pairs, 1)]


def score(key, answers):
    """STYLE 4: ({label: Counter(verdict)}, [missed rows], [unanswered rows])."""
    table = collections.defaultdict(collections.Counter)
    missed, blank = [], []
    for n, row in key.items():
        v = answers.get(n)
        if v is None:
            blank.append(row)
            continue
        table[row["label"]][v] += 1
        if row["label"] in RAISE and v == "distinct":
            missed.append(row)
    return table, missed, blank


def main(argv):
    if len(argv) >= 4 and argv[0] == "sheets":
        rev, outdir, parts = argv[1], argv[2], int(argv[3])
        series = store.Series()
        adds = {}
        for f in sorted(glob.glob(os.path.join(store.ROOT, "inbox", "merged", "*.yaml"))):
            for e in dupes.patch_adds(f):
                adds.setdefault(e["id"], e)
        pairs = build(flagsheets.entries_at(rev), joined_same_day(series, adds), flag_pairs())
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, "key.tsv"), "w", encoding="utf-8") as fh:
            fh.write("pair\ta_id\tb_id\tlabel\torigin\n")
            for i, (a, b, label, origin) in enumerate(pairs, 1):
                fh.write(f"{i}\t{a['id']}\t{b['id']}\t{label}\t{origin}\n")
        texts = sheets(pairs)
        for k, part in enumerate(flagsheets.cut(texts, parts), 1):
            with open(os.path.join(outdir, f"part-{k}.txt"), "w", encoding="utf-8") as fh:
                fh.write("\n\n".join(part) + "\n")
            print(f"part-{k}: {len(part)} pairs ({part[0].split(chr(10))[0][3:]} to {part[-1].split(chr(10))[0][3:]})")
        print("labels:", dict(collections.Counter((p[2], p[3]) for p in pairs)))
        return 0
    if len(argv) >= 3 and argv[0] == "score":
        with open(argv[1], encoding="utf-8") as fh:
            key = {r["pair"]: r for r in csv.DictReader(fh, delimiter="\t")}
        answers = {}
        for f in argv[2:]:
            with open(f, encoding="utf-8") as fh:
                for r in csv.reader(fh, delimiter="\t"):
                    if len(r) >= 4 and r[0].isdigit():
                        answers[r[0]] = r[3].strip().lower()
        table, missed, blank = score(key, answers)
        verdicts = sorted({v for c in table.values() for v in c})
        print("label\tpairs\t" + "\t".join(verdicts) + "\traised")
        for label in sorted(table):
            c = table[label]
            print("%s\t%d\t%s\t%d" % (label, sum(c.values()), "\t".join(str(c[v]) for v in verdicts),
                                      sum(n for v, n in c.items() if v != "distinct")))
        for r in missed:
            print("MISSED\t%s\t%s\t%s\t%s\t%s" % (r["pair"], r["label"], r["origin"], r["a_id"], r["b_id"]))
        print("unanswered: %d" % len(blank))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
