"""STYLE: the reread trial's judging (notes/reread-trial/README.md, "The judging"). The judges' files stand under
JUDGE/judge/, outside the repository; the key (which arm is P) under notes/reread-trial/judge/.

    python3 tools/workflow/reread_judge.py lines              every arm's entries that the reading made or changed
    python3 tools/workflow/reread_judge.py batches            the batch files, the Opus judge's fifth, the prompts, the key
    python3 tools/workflow/reread_judge.py second             the second round: earlier versions of lines, with their finished ones
    python3 tools/workflow/reread_judge.py check MODEL NN     one judge's answers for a batch: complete and well formed
                                                              (MODEL sonnet, opus or second)

1. An arm's entries on a document: those of its merged tree (after the merge) that are new or changed against the
   starting commit and cite the document by its address. An older entry that either arm cites for the document is shown
   for both, each with that arm's line.
2. Shown of an entry: its day, place and line, links masked. Never its id, thread, tags or note.
3. An entry that cites several documents is graded once, at the first of them; at the others it is marked "context".
4. P and Q are drawn for each document (SEED). The Opus judge's documents are one in five, by hash.
"""
import collections
import csv
import hashlib
import json
import os
import random
import re
import subprocess
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reread_ref as ref  # noqa: E402
import reread_trial as rt  # noqa: E402

SEED = 1963
SIZE = 42000
DIR = os.path.join(ref.JUDGE, "judge")
OUT = os.path.join(rt.OUT, "judge")
DOC = re.compile(r"historicaldocuments/(frus[\w-]+/\w+)")
LOAD = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

PROMPT = """You check two sets of calendar lines, P and Q, against the documents they were written from. Work only with the two files named here; do not look in any repository, and do not guess who wrote what.

Read both whole:
1. {rules}: the rules for what a unit is (C5, C7, C8), how it is dated (C6) and what its line carries (C9).
2. {batch}: for each document its text, a numbered list of the acts it records with their points, and the two sets of entries (their day, place and line). The order of the sets says nothing: it was drawn by lot for each document.

Judge both sets by the same standard. Answer from the document's words, not from how a line is written.

For every act on the list, one line:
{{"act": "2.5", "real": "yes", "P": {{"2P3": ["yes", [1, 2]], "2P6": ["part", [3]]}}, "Q": {{}}}}
- real: "no" only if the document does not record it, or the rules make it no unit; else "yes".
- P, Q: every entry of the set that tells the act or carries any of its points, "[context]" entries too; {{}} where none does. For each such entry first how far its line by itself tells the act (C7: its actor, its substance and its day; the entry's own day, or a day in the line): "yes"; "part" (named, or its day, actor or substance missing); "no" (it only carries a point). Then the numbers of the act's points that stand in its line, in whatever words, with the same meaning. A point only hinted at does not count.
- The list was made by a reader and can err: where the source allows another day than the list's, an entry with that day still tells the act.

For every entry not marked "context", one line:
{{"entry": "2P3", "act": "yes", "date": "yes", "facts": "partly", "kind": "figure", "why": "says 50 where the text has 15"}}
- act: does the source record this act, event, condition, word or sign (yes, partly, no)?
- date: does the source give this day for it (yes; looser: the source dates it less closely; report: dated by the report, C6; no)?
- facts: do the source's words support who acted and everything the line says (yes, partly, no)? "other" only where a part of the line plainly rests on a source not in the file and the rest is supported.
  A wish, plan or condition told as a thing done, a wrong speaker or actor, and a dropped qualifier that changes the sense are faults: "partly", or "no" where the main thing said is wrong. Leaving something out is not a fault here.
- kind: only where an answer is not yes or report: "done" (a wish, plan or condition told as done), "actor" (a wrong speaker or actor), "qualifier" (dropped or changed), "figure", "date", "other".
- why: a few words, only where an answer is not yes or report.

For every act a set tells that the list lacks, one line, the act once even if both sets tell it:
{{"extra": "1", "day": "1963-05-02", "what": "Rusk to Nehru: ...", "real": "yes", "P": ["2P7"], "Q": []}}
Compare with the whole list first: an act that is a part of a listed one, or a listed one in other words, is not extra. Number the extras through the file.

Write the answers with the Write tool to {out}, one JSON object a line, document by document. Judge by reading: no script may choose an answer. Then answer in one line with the number of lines.
"""


def cal(tree, rel):
    p = os.path.join(tree, rel)
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as f:
        data = yaml.load(f, LOAD)
    out = {}

    def walk(x):
        if isinstance(x, dict):
            if str(x.get("id", "")).startswith("cal.") and "c" in x:
                out[x["id"]] = x
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(data)
    return out


def short(e):
    return {"when": str(e.get("when") or ""), "date": str(e.get("date") or ""), "place": e.get("place") or "",
            "c": e.get("c") or "", "docs": sorted(set(DOC.findall(yaml.safe_dump(e, allow_unicode=True, width=10 ** 9))))}


def lines():
    os.makedirs(OUT, exist_ok=True)
    base = os.path.join(rt.DIRS["b"], "blank")
    old = {}
    for arm in "ab":
        for lst in ref.LISTS:
            t, res = rt.mtree(arm, lst), {}
            for rel in rt.run("git", "diff", "--name-only", "HEAD", "--", "lists/cal", cwd=t).split():
                if rel.endswith("th.yaml"):
                    continue
                if rel not in old:
                    old[rel] = cal(base, rel)
                for i, e in cal(t, rel).items():
                    b = old[rel].get(i)
                    if e != b:
                        res[i] = dict(short(e), was=b and short(b)["c"], state="new" if b is None else
                                      "line" if b.get("c") != e.get("c") else "cited")
            with open(os.path.join(OUT, "lines-%s-%s.json" % (arm, lst)), "w") as f:
                json.dump(res, f, ensure_ascii=False, indent=0, sort_keys=True)
            print(arm, lst, dict(collections.Counter(r["state"] for r in res.values())),
                  "citing no document of the lists: %d" % sum(not r["docs"] for r in res.values()))


def mask(c):
    return re.sub(r"\[([^\]]+)\]\(http[^)]*\)", r"\1", re.sub(r"\[\[[^\]]+\]\]", "[another entry]", c))


def drawn(key):
    return int(hashlib.sha1(("%s %s" % (SEED, key)).encode()).hexdigest(), 16) % 5 == 0


def build():
    """[(document key, its block without number, key rows)] in the lists' order."""
    acts = collections.defaultdict(list)
    with open(os.path.join(ref.OUT, "acts.jsonl"), encoding="utf-8") as f:
        for x in f:
            r = json.loads(x)
            acts[r["doc"]].append(r)
    base, out, rnd = os.path.join(rt.DIRS["b"], "blank"), [], random.Random(SEED)
    for lst in ref.LISTS:
        arm = {}
        for a in "ab":
            with open(os.path.join(OUT, "lines-%s-%s.json" % (a, lst))) as f:
                arm[a] = json.load(f)
        graded = {"a": set(), "b": set()}
        for key, text in ref.docs(lst):
            k = key.split(":", 1)[1]
            on = {a: {i: e for i, e in arm[a].items() if k in e["docs"]} for a in "ab"}
            for a, z in ("ab", "ba"):
                for i, e in list(on[z].items()):
                    if i not in on[a] and e["was"] is not None:
                        on[a][i] = arm[a].get(i) or dict(e, c=e["was"], state="old")
            pq = ["a", "b"]
            rnd.shuffle(pq)
            out.append((lst, key, text, acts[key], [(s, a, sorted(on[a].items(), key=lambda x: (x[1]["date"], x[0]))) for s, a in zip("PQ", pq)], graded))
    return out


def block(n, item, rows, bno):
    lst, key, text, acts, sets, graded = item
    out = ["=" * 100, "DOCUMENT %d" % n, re.sub(r"\nentries of its days:.*", "", text), "", "-- ACTS of document %d" % n]
    for j, a in enumerate(acts, 1):
        out.append("%d.%d  %s | %s | %s" % (n, j, a["day"], a["who"], a["act"]))
        out += ["      point %d: %s" % (q, p) for q, p in enumerate(a["points"], 1)]
        rows.append([bno, "act", "%d.%d" % (n, j), a["id"], lst, key, "", ""])
    if not acts:
        out.append("(none)")
    for s, arm, es in sets:
        out += ["", "-- SET %s of document %d" % (s, n)]
        for j, (i, e) in enumerate(es, 1):
            ctx = i in graded[arm] or e["state"] in ("old", "cited")
            graded[arm].add(i)
            name = "%d%s%d" % (n, s, j)
            out.append("%s%s  %s (%s)%s: %s" % (name, " [context]" if ctx else "", e["when"], e["date"],
                                               " at " + str(e["place"]) if e["place"] else "", mask(e["c"])))
            rows.append([bno, "context" if ctx else "entry", name, i, lst, key, arm, e["state"]])
        if not es:
            out.append("(no entry)")
        rows.append([bno, "set", "%d%s" % (n, s), "", lst, key, arm, ""])
    return "\n".join(out)


def write(kind, items, size):
    rows, cur, bno, have = [], [], 1, 0

    def flush():
        with open(os.path.join(DIR, "%s-%02d.txt" % (kind, bno)), "w", encoding="utf-8") as f:
            f.write("\n\n".join(cur) + "\n")
        with open(os.path.join(DIR, "prompt-%s-%02d.md" % (kind, bno)), "w") as f:
            f.write(PROMPT.format(rules=os.path.join(ref.JUDGE, "rules.md"), batch=os.path.join(DIR, "%s-%02d.txt" % (kind, bno)),
                                  out=answers(kind, bno)))
    for it in items:
        ln = len(it[2]) + sum(len(e["c"]) + 80 for _, _, es in it[4] for _, e in es)
        if cur and have + ln / 2 > size:
            flush()
            cur, bno, have = [], bno + 1, 0
        cur.append(block(len(cur) + 1, it, rows, bno))
        have += ln
    flush()
    with open(os.path.join(OUT, "key-%s.tsv" % kind), "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["batch", "kind", "name", "id", "list", "doc", "arm", "state"])
        w.writerows(rows)
    print(kind, bno, "batches,", len(items), "documents")


def answers(kind, n):
    return os.path.join(DIR, "answers-%s-%02d.jsonl" % (kind, int(n)))


def batches():
    os.makedirs(DIR, exist_ok=True)
    write("sonnet", build(), SIZE)
    items = build()   # built again, so that what is graded where is worked out afresh
    write("opus", [i for i in items if drawn(i[1])], SIZE)


def versions(arm, lst):
    """{version: {id: entry}} of the Sonnet reader's patch: "handin", and for arm b "before" (the reread)."""
    s = rt.src(lst)
    paths = {"handin": os.path.join(rt.DIRS[arm], s + "-sonnet", "inbox", "%s-%s-sonnet.yaml" % (rt.DAY, s))}
    if arm == "b":
        paths["before"] = os.path.join(rt.OUT, "before", lst + ".yaml")
    out, base = {}, os.path.join(rt.DIRS["b"], "blank")
    for v, p in paths.items():
        with open(p, encoding="utf-8") as f:
            ops = yaml.load(f, LOAD)["ops"]
        res = {}
        for o in ops:
            (op, x), = o.items()
            if op == "add" and not x["entry"]["id"].startswith("cal.thread"):
                res[x["entry"]["id"]] = short(x["entry"])
            elif op == "add-words":
                e = res.get(x["id"])
                if not e:
                    rel = "lists/cal/%s.yaml" % x["id"][4:11].replace("-", "")
                    e = short(cal(base, rel)[x["id"]])
                c, at, w = e["c"], x.get("after") or "end", " ".join(str(x["words"]).split())
                k = c.index(at) + len(at) if at != "end" and at in c else len(c)
                text = str(x.get("text") or x.get("item") or "")
                res[x["id"]] = dict(e, c=(c[:k].rstrip() + " " + w + " " + c[k:].lstrip()).strip(),
                                    docs=sorted(set(e["docs"]) | set(DOC.findall(text))))
        out[v] = res
    return out


def same(a, b):
    return " ".join(mask(a).split()) == " ".join(mask(b).split())


def second():
    """Every earlier version of a line that differs from the merged tree's, with the merged line, document by document."""
    os.makedirs(DIR, exist_ok=True)
    acts = collections.defaultdict(list)
    with open(os.path.join(ref.OUT, "acts.jsonl"), encoding="utf-8") as f:
        for x in f:
            r = json.loads(x)
            acts[r["doc"]].append(r)
    items, rnd = [], random.Random(SEED + 1)
    for lst in ref.LISTS:
        early, late = [], []
        for arm in "ab":
            with open(os.path.join(OUT, "lines-%s-%s.json" % (arm, lst))) as f:
                fin = json.load(f)
            seen = {}
            for v, es in versions(arm, lst).items():
                for i, e in es.items():
                    if i in fin and same(fin[i]["c"], e["c"]):
                        continue
                    k = (i, " ".join(mask(e["c"]).split()))
                    if k in seen:
                        seen[k]["vs"].append(v)
                        continue
                    seen[k] = dict(e, id=i, vs=[v], arm=arm)
                    early.append(seen[k])
                    if i in fin and not any(x["id"] == i and x["arm"] == arm for x in late):
                        late.append(dict(fin[i], id=i, vs=["merged"], arm=arm))
        graded = set()
        for key, text in ref.docs(lst):
            k = key.split(":", 1)[1]
            sets = [("early", [e for e in early if k in e["docs"]]), ("late", [e for e in late if k in e["docs"]])]
            if not sets[0][1]:
                continue
            rnd.shuffle(sets)
            for _, es in sets:
                rnd.shuffle(es)
            items.append((lst, key, text, acts[key], sets, graded))
    rows, cur, bno, have = [], [], 1, 0
    prompt = PROMPT[:PROMPT.index("For every act a set tells that the list lacks")] + PROMPT[PROMPT.index("Write the answers with"):]

    def flush():
        with open(os.path.join(DIR, "second-%02d.txt" % bno), "w", encoding="utf-8") as f:
            f.write("\n\n".join(cur) + "\n")
        with open(os.path.join(DIR, "prompt-second-%02d.md" % bno), "w") as f:
            f.write(prompt.format(rules=os.path.join(ref.JUDGE, "rules.md"), batch=os.path.join(DIR, "second-%02d.txt" % bno),
                                  out=answers("second", bno)))
    for lst, key, text, al, sets, graded in items:
        ln = len(text) + sum(len(e["c"]) + 80 for _, es in sets for e in es)
        if cur and have + ln / 2 > SIZE:
            flush()
            cur, bno, have = [], bno + 1, 0
        n = len(cur) + 1
        out = ["=" * 100, "DOCUMENT %d" % n, re.sub(r"\nentries of its days:.*", "", text), "", "-- ACTS of document %d" % n]
        for j, a in enumerate(al, 1):
            out.append("%d.%d  %s | %s | %s" % (n, j, a["day"], a["who"], a["act"]))
            out += ["      point %d: %s" % (q, p) for q, p in enumerate(a["points"], 1)]
            rows.append([bno, "act", "%d.%d" % (n, j), a["id"], lst, key, "", ""])
        for s, (_, es) in zip("PQ", sets):
            out += ["", "-- SET %s of document %d" % (s, n)]
            for j, e in enumerate(es, 1):
                g = (e["arm"], e["id"], e["vs"][0])
                name, ctx = "%d%s%d" % (n, s, j), g in graded
                graded.add(g)
                out.append("%s%s  %s (%s)%s: %s" % (name, " [context]" if ctx else "", e["when"], e["date"],
                                                   " at " + str(e["place"]) if e["place"] else "", mask(e["c"])))
                rows.append([bno, "context" if ctx else "entry", name, e["id"], lst, key, e["arm"], "+".join(e["vs"])])
        cur.append("\n".join(out))
        have += ln
    flush()
    with open(os.path.join(OUT, "key-second.tsv"), "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["batch", "kind", "name", "id", "list", "doc", "arm", "state"])
        w.writerows(rows)
    print("second", bno, "batches,", len(items), "documents,", sum(r[1] == "entry" for r in rows), "lines")


def rows_of(kind, n):
    with open(os.path.join(OUT, "key-%s.tsv" % kind), newline="") as f:
        return [r for r in csv.DictReader(f, delimiter="\t") if int(r["batch"]) == int(n)]


def check(kind, n):
    want = rows_of(kind, n)
    acts, ents = {r["name"] for r in want if r["kind"] == "act"}, {r["name"] for r in want if r["kind"] == "entry"}
    known = ents | {r["name"] for r in want if r["kind"] == "context"}
    bad, got_a, got_e, extra = [], collections.Counter(), collections.Counter(), 0
    with open(answers(kind, n), encoding="utf-8") as f:
        for i, x in enumerate(f, 1):
            if not x.strip():
                continue
            r = json.loads(x)
            ok = True
            if "extra" in r:
                extra += 1
                ok = r.get("real") in ("yes", "no") and (r.get("P") or r.get("Q"))
            elif "entry" in r:
                got_e[r["entry"]] += 1
                ok = r["entry"] in known and r.get("act") in ("yes", "partly", "no") and r.get("date") in (
                    "yes", "looser", "report", "no") and r.get("facts") in ("yes", "partly", "no", "other")
            elif "act" in r:
                got_a[str(r["act"])] += 1
                ok = str(r["act"]) in acts and r.get("real") in ("yes", "no") and all(
                    isinstance(r.get(s), dict) and all(isinstance(v, list) and len(v) == 2 and v[0] in ("yes", "part", "no")
                                                       and isinstance(v[1], list) for v in r[s].values()) for s in "PQ")
            if not ok or "entry" not in r and any(e not in known for s in "PQ" for e in r.get(s) or []):
                bad.append("line %d: %s" % (i, x.strip()[:160]))
    bad += ["no answer: " + a for a in sorted(acts - set(got_a)) + sorted(ents - set(got_e))]
    bad += ["twice: " + a for c in (got_a, got_e) for a, k in c.items() if k > 1]
    print("%s %s: %d acts, %d entries, %d extras, %d faults" % (kind, n, len(got_a), len(got_e), extra, len(bad)))
    for b in bad:
        print("  " + b)


if __name__ == "__main__":
    globals()[{"lines": "lines", "batches": "batches", "second": "second", "check": "check"}[sys.argv[1]]](*sys.argv[2:])
