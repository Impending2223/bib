"""The owner's writing sample (work/proposals/model-trials-coverage.md, "The writing"; the owner, Dec. 18, 2026,
"Please do."): pairs of lines for one act, shown blind, for the owner to say which is better written.

    python3 tools/workflow/modeltrial_writing.py items    the items, in notes/model-trial/ref/writing/items.json,
                                                          and the key (which run wrote which letter) in key.tsv
    python3 tools/workflow/modeltrial_writing.py page DIR  the page (DIR/index.html) and its items (DIR/items.json)
    python3 tools/workflow/modeltrial_writing.py owner FILE  the owner's answers (the page's db rows, JSON lines),
                                                          unblinded, to answers-owner.tsv, with counts
    ... --mw    the second sample (the owner, Dec. 18, 2026, "Please do. Immediate."): in ref/writing-mw/, the
                lines of the merge told to keep the better-written line (mw, list 2) against the merge's (mg), for
                every act where the two differ, at most MW items

Three kinds of item, each an act the judges found real (C5: yes or partly), drawn at random (seed SEED):
1. audit: the Sonnet reader's line (arm so) and the same entry after the Opus audit, where the audit changed it
   (AUDIT items);
2. readers: the lines the separate Sonnet and Haiku readers (sm1, hm1) wrote for one act, where they differ
   (READERS items);
3. merge: the two readers' lines and the line the two-reader merge (mg) kept for the act (MERGE items).
Each item shows the FRUS passage the judges saw and the versions' facts (date, place, cites, line), the letters
shuffled. The owner picks the better-written version, or "the same", and may add a note.
"""
import csv
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modeltrial_judge as judge  # noqa: E402
import modeltrial_score as S  # noqa: E402

ROOT = S.ref.ROOT
OUT = os.path.join(ROOT, "notes", "model-trial", "ref", "writing")
PAGE = os.path.join(ROOT, "tools", "workflow", "modeltrial_writing.html")
SEED = 1961
AUDIT, READERS, MERGE = 20, 20, 10
MW = 20
if "--mw" in sys.argv:
    sys.argv.remove("--mw")
    OUT = os.path.join(ROOT, "notes", "model-trial", "ref", "writing-mw")


def runs_of(v):
    return {r.split(":", 1)[0]: r.split(":", 1)[1] for r in v["runs"]}


def items():
    versions, same, _, _, _ = S.load()
    entry = {it["item"]: it for it in judge.load_items() if it["kind"] == "entry"}
    pools = {"audit": [], "readers": [], "merge": [], "mw": []}
    for g, part in S.acts(versions, same).items():
        for letters in part:
            vs = [versions[(g, x)] for x in letters]
            if not any(v["ans"].get("act") in ("yes", "partly") for v in vs):
                continue
            by = {}
            for v in vs:
                for run in runs_of(v):
                    by.setdefault(run, v)
            # 1. the audit changed the Sonnet reader's line: two versions, one with so/reader, one with so/audit-opus
            r, a = by.get("so/reader"), by.get("so/audit-opus")
            if r and a and r is not a and runs_of(r)["so/reader"] == runs_of(a)["so/audit-opus"]:
                pools["audit"].append((g, [("Sonnet reader", r), ("after the Opus audit", a)]))
            w, m = by.get("mw/reader"), by.get("mg/reader")
            if w and m and w is not m:
                pools["mw"].append((g, [("the merge told to keep the better line", w), ("the merge", m)]))
            s, h = by.get("sm1/reader"), by.get("hm1/reader")
            if s and h and s is not h:
                pools["readers"].append((g, [("Sonnet reader", s), ("Haiku reader", h)]))
                m = by.get("mg/reader")
                if m:
                    pools["merge"].append((g, [("Sonnet reader", s), ("Haiku reader", h), ("the merge", m)]))
    rnd = random.Random(SEED)
    out, key = [], []
    taken = set()
    kinds = (("mw", MW),) if OUT.endswith("writing-mw") else (("audit", AUDIT), ("merge", MERGE), ("readers", READERS))
    for kind, n in kinds:
        pool = [p for p in pools[kind] if p[0] not in taken]
        pool.sort(key=lambda p: p[0])
        for g, sides in rnd.sample(pool, min(n, len(pool))):
            taken.add(g)
            if kind == "merge":
                # the merge kept one reader's line as it stood: show it once, and say so in the key
                seen = {}
                for who, v in sides:
                    seen.setdefault(v["item"], []).append(who)
                sides = [(" and ".join(seen[v["item"]]), v) for who, v in sides if seen[v["item"]][0] == who]
            rnd.shuffle(sides)
            its = [entry[v["item"]] for _, v in sides]
            item = judge.hid("W", kind, *[v["item"] for _, v in sides])
            out.append({"item": item, "kind": kind, "group": g, "passage": its[0]["passage"],
                        "versions": [dict(it["facts"], letter="ABC"[i]) for i, it in enumerate(its)]})
            for i, (who, v) in enumerate(sides):
                key.append({"item": item, "kind": kind, "group": g, "letter": "ABC"[i], "who": who,
                            "verdict": v["verdict"]})
    rnd.shuffle(out)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "items.json"), "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=0)
    judge.write_tsv(os.path.join(OUT, "key.tsv"), key, ["item", "kind", "group", "letter", "who", "verdict"])
    print("%d items: %s; pools %s" % (len(out), {k: sum(1 for o in out if o["kind"] == k) for k in pools},
                                     {k: len(v) for k, v in pools.items()}))


def page(out):
    """The page in OUT/index.html and its items in OUT/items.json (one record a line), to publish from files."""
    with open(os.path.join(OUT, "items.json")) as f:
        its = json.load(f)
    # each passage as the questionnaire page shows it: [title, path, the judges' paragraphs, the whole document]
    for it in its:
        it["passage"] = [[judge.cite(k), k.split(":", 1)[-1], paras, list(judge.marks.passages(k))]
                         for k, paras in it["passage"]]
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "items.json"), "w") as f:
        f.write("[\n" + ",\n".join(json.dumps(it, ensure_ascii=False) for it in its) + "\n]\n")
    with open(PAGE) as f:
        html = f.read().replace("{{N}}", str(len(its)))
    with open(os.path.join(out, "index.html"), "w") as f:
        f.write(html)
    print(out, len(html), os.path.getsize(os.path.join(out, "items.json")))


def owner(path):
    key = {(r["item"], r["letter"]): r for r in csv.DictReader(open(os.path.join(OUT, "key.tsv")), delimiter="\t")}
    rows, tally = [], {}
    for line in open(path):
        if not line.strip():
            continue
        d = json.loads(line)
        r = d.get("data", d)
        pick = r.get("better", "")
        who = "the same" if pick == "same" else key.get((r["item"], pick), {}).get("who", "")
        kind = r.get("kind", "")
        rows.append({"item": r["item"], "kind": kind, "better": pick, "who": who, "note": r.get("note", "")})
        if who:
            tally.setdefault(kind, {}).setdefault(who, 0)
            tally[kind][who] += 1
    judge.write_tsv(os.path.join(OUT, "answers-owner.tsv"), rows, ["item", "kind", "better", "who", "note"])
    for kind, t in sorted(tally.items()):
        print(kind, ", ".join("%s %d" % (w, n) for w, n in sorted(t.items(), key=lambda x: -x[1])))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "items":
        items()
    elif cmd == "page":
        page(sys.argv[2])
    elif cmd == "owner":
        owner(sys.argv[2])
