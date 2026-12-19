"""STYLE: the model trials' scores (work/proposals/model-trials.md, sections 4, 6 and 7): every saved run measured
against the reference, side by side, with no threshold. Reads notes/model-trial/ref/ (groups, the judges' key and
items, the judges' answers in /home/user/trials/judge/, the owner's answers); writes notes/model-trial/ref/score.tsv
and prints the table.

    python3 tools/workflow/modeltrial_score.py            the table, and score.tsv
    python3 tools/workflow/modeltrial_score.py --sonnet   the same, on Sonnet's answers alone (a check on the rule below)
    python3 tools/workflow/modeltrial_score.py marks      the self-marks against the verdicts: each run's entries with a
                                                          "Check" in their note and without, and the scoring versions'
                                                          entries by their score (1 = guess, 5 = sure)
    python3 tools/workflow/modeltrial_score.py coverage   what each run, each reader with its audit, and each set of
                                                          them gives together, against its cost: the cheapest way to
                                                          sound entries for a share of the real acts (point 8)
    python3 tools/workflow/modeltrial_score.py scripts    the six marking scripts (notes/model-trial/ref/marks.tsv)
                                                          against the acts each run missed, by document

1. An answer stands as follows. The owner's answer, where the owner gave one, stands. Two judges who agree stand.
   Where they differ: on `facts`, the answer of the judge who said yes stands, as the owner's answers did on every
   such split of the first fifteen items (Dec. 17, 2026; and rules/owner-words, "answered against the source the
   reader had"); any other split is open. One judge alone stands. A `same` answer is Sonnet's where the judges differ
   (Sonnet answered every group; Opus only the groups of the first round).
2. A version that cites no FRUS document (the judges had no passage) is open, whatever a judge answered.
   A version (an entry as a run wrote it) is sound where act is yes, date is yes or report (C6), and facts is yes; at
   fault where any answer is no, partly or looser; open otherwise. A group settled without a judge (every run entered
   it alike) is sound.
3. An act is a part of a group's `same` answer (a group of one version is one act). It is real where any of its
   versions has act yes or partly, or open. A run finds an act where one of its versions is in it. Found is the share
   of the real acts of the run's lists that the run found; every run's denominator is the acts all runs found, plus
   the search's.
4. Missed by all: the acts on the documents the search read (notes/model-trial/ref/search/drawn.tsv, one in five)
   that only the search found, against all the real acts on those documents.
5. A version written by several runs (a reader's line its audit left alone) counts for each.
7. scripts: for each run and script, the acts of the run's list it did not find (point 3) whose versions cite a
   document the script marked for that run, against the share of the list's documents it marked: a script that
   points at omissions catches a larger share of the missed acts than of the documents. Script 5 (cites) points at
   faults, not omissions: its line gives the run's faulty versions that cite a document it marked. By document,
   not by passage: a first measure.
6. marks: a run's entry is marked where its note holds "Check" (C6 and the trial's first self-marking version ask for
   one on every doubt); its score is the number its book-check gives it under "## Scores" ("- ID: N").
8. coverage (the owner's question of Dec. 18, 2026): a way of reading is a reader alone, or a reader and its audit
   (the audit's patch, which keeps the reader's lines it did not strike), priced at what its agents cost in
   notes/runs.tsv; a recipe is a set of ways of reading done apart on the same lists, at most one from each reader. A
   recipe gives an act soundly where any of its ways has a sound version in the act (point 2), so a recipe of more
   than one assumes a merger who keeps the sound version: an upper bound, and the merge is not priced. Shares are of
   the real acts of the lists (point 3), and, as a second count, of the real acts on the search's documents (point 4).
   Computed for the three lists (the ways read on all of them) and for list 5 alone (every way that read it).
"""
import csv
import itertools
import glob
import re
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modeltrial_judge as judge  # noqa: E402
import modeltrial_ref as ref  # noqa: E402

LEN = {"yes": 2, "partly": 1, "no": 0}
ARMS = ("ho", "hs", "so", "ss", "so2")


def owner():
    path = os.path.join(judge.JUDGE, "answers-owner.tsv")
    if not os.path.exists(path):
        return {}
    with open(path, newline="") as f:
        return {(r["item"], r["q"]): r["answer"] for r in csv.DictReader(f, delimiter="\t")}


def resolve(item, q, s, o, w, sonnet_only=False):
    """The answer that stands for (item, q), and how: owner, agree, rule, one, open."""
    if (item, q) in w and q != "same":
        return w[(item, q)], "owner"
    a = (s.get((item, q)) or ("", ""))[0]
    b = "" if sonnet_only else (o.get((item, q)) or ("", ""))[0]
    if q == "same":
        return (a or b), "one"
    if a and b:
        if a == b:
            return a, "agree"
        if q == "facts" and "yes" in (a, b):
            return "yes", "rule"
        return "", "open"
    return (a or b), ("one" if a or b else "open")


def verdict(ans):
    act, date, facts = ans.get("act", ""), ans.get("date", ""), ans.get("facts", "")
    if act in ("no", "partly") or date in ("no", "looser") or facts in ("no", "partly"):
        return "fault"
    if act == "yes" and date in ("yes", "report") and facts == "yes":
        return "sound"
    return "open"


def load(sonnet_only=False):
    with open(os.path.join(judge.JUDGE, "items.json")) as f:
        items = {it["item"]: it for it in json.load(f)}
    with open(os.path.join(judge.JUDGE, "key.tsv"), newline="") as f:
        key = list(csv.DictReader(f, delimiter="\t"))
    s, o, w = judge.answers("sonnet"), judge.answers("opus"), owner()
    how = defaultdict(int)
    versions = {}          # (group, letter) -> {runs, verdict, ans}
    same = {}              # group -> partition (lists of letters)
    for k in key:
        g = k["group"]
        runs = k["runs"].split()
        if k["kind"] == "settled":
            versions[(g, "A")] = {"runs": runs, "verdict": "sound", "ans": {"act": "yes"}, "settled": True}
        elif k["kind"] == "entry":
            ans = {}
            for q in judge.ANSWERS:
                a, h = resolve(k["item"], q, s, o, w, sonnet_only)
                ans[q] = a
                how[h] += 1
            if not (items.get(k["item"]) or {}).get("passage"):  # no FRUS passage: nothing to judge against
                ans = {q: "" for q in ans}
            versions[(g, k["letter"])] = {"runs": runs, "verdict": verdict(ans), "ans": ans, "item": k["item"]}
        elif k["kind"] == "same":
            a, _ = resolve(k["item"], "same", s, o, w, sonnet_only)
            if a:
                same[g] = judge.partition(a)
    docs = {}
    with open(os.path.join(ref.REF, "groups.tsv"), newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            docs[(r["reader"], r["stage"], r["id"], r["list"])] = r["docs"].split()
    return versions, same, docs, how, items


def acts(versions, same):
    """Group -> list of acts, each a list of letters."""
    by_group = defaultdict(list)
    for (g, letter) in versions:
        by_group[g].append(letter)
    out = {}
    for g, letters in by_group.items():
        part = same.get(g)
        if part and sorted(x for p in part for x in p) == sorted(letters):
            out[g] = part
        else:
            out[g] = [sorted(letters)] if len(letters) == 1 or g not in same else [[x] for x in sorted(letters)]
    return out


def run_dirs():
    for d in sorted(glob.glob(os.path.join(ref.OUT, "*", "[258]", "*"))):
        reader, lst, stage = d.split(os.sep)[-3:]
        if reader != "ref" and os.path.isdir(d):
            yield reader, lst, stage, d


def marks():
    versions, _, _, _, _ = load()
    verdict_of = {}
    for (g, _), v in versions.items():
        for r in v["runs"]:
            run, eid = r.split(":", 1)
            verdict_of[(run, g.split(".")[0], eid)] = v["verdict"]
    checked = defaultdict(lambda: defaultdict(int))
    scored = defaultdict(lambda: defaultdict(int))
    for reader, lst, stage, d in run_dirs():
        run = "%s/%s" % (reader, stage)
        for path in glob.glob(os.path.join(d, "*.yaml")):
            for k, o in ref.ops(path):
                e = o.get("entry") if k == "add" else None
                if not e or (run, lst, e.get("id")) not in verdict_of:
                    continue
                mark = "check" if re.search(r"\bCheck\b|\bTo check\b", str(e.get("n") or "")) else "none"
                checked[(run, mark)][verdict_of[(run, lst, e["id"])]] += 1
        for path in glob.glob(os.path.join(d, "frus-*.md")):
            with open(path) as f:
                text = f.read()
            m = re.search(r"^## Scores.*?(?=^## |\Z)", text, re.M | re.S)
            for eid, n in re.findall(r"^- (cal\.\S+?):\s*([1-5])\b", m.group(0) if m else "", re.M):
                v = verdict_of.get((run, lst, eid))
                if v:
                    scored[(reader, n)][v] += 1

    def line(label, c):
        dec = c["sound"] + c["fault"]
        return "%-26s %4d entries: sound %4d, fault %3d, open %4d; fault share of decided %s" % (
            label, sum(c.values()), c["sound"], c["fault"], c["open"], "%.0f%%" % (100.0 * c["fault"] / dec) if dec else "-")
    print("Entries with a Check in the note, and without:")
    for run in sorted({r for r, _ in checked}):
        for mark in ("check", "none"):
            print(line("%s %s" % (run, mark), checked[(run, mark)]))
    print("\nEntries by the run's own score:")
    for key in sorted(scored):
        print(line("%s score %s" % key, scored[key]))


def scripts():
    versions, same, docs, _, _ = load()
    marked = defaultdict(set)   # (run, list, script) -> docs
    with open(os.path.join(ref.REF, "marks.tsv"), newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            reader, lst, stage = r["run"].split("/")
            marked[("%s/%s" % (reader, stage), lst, r["script"])].add(r["doc"])
    act_docs, finders, real = {}, {}, defaultdict(set)
    for g, part in acts(versions, same).items():
        lst = g.split(".")[0]
        for n, letters in enumerate(part):
            vs = [versions[(g, x)] for x in letters]
            if not any(v["ans"].get("act") in ("yes", "partly", "") for v in vs):
                continue
            act = (g, n)
            real[lst].add(act)
            finders[act] = {r.split(":")[0] for v in vs for r in v["runs"]}
            act_docs[act] = {d for v in vs for r in v["runs"]
                             for d in docs.get((r.split(":")[0].split("/")[0], r.split(":")[0].split("/")[1],
                                                r.split(":", 1)[1], lst), [])}
    faulty = defaultdict(set)   # (run, list) -> docs of its faulty versions, counted per version below
    fault_docs = defaultdict(list)
    for (g, _), v in versions.items():
        if v["verdict"] != "fault":
            continue
        lst = g.split(".")[0]
        for r in v["runs"]:
            run, eid = r.split(":", 1)
            reader, stage = run.split("/")
            fault_docs[(run, lst)].append(set(docs.get((reader, stage, eid, lst), [])))
    runs = sorted({(run, lst) for (run, lst, _) in marked})
    tot = defaultdict(lambda: [0, 0, 0, 0])  # script -> missed in marked, missed, docs marked, docs
    ftot = [0, 0]
    for run, lst in runs:
        list_docs = set(ref.list_docs(lst))
        missed = [a for a in real[lst] if run not in finders[a]]
        for sc in "12346":
            m = marked.get((run, lst, sc), set())
            t = tot[sc]
            t[0] += sum(1 for a in missed if act_docs[a] & m)
            t[1] += len(missed)
            t[2] += len(m & list_docs)
            t[3] += len(list_docs)
        m5 = marked.get((run, lst, "5"), set())
        ftot[0] += sum(1 for ds in fault_docs[(run, lst)] if ds & m5)
        ftot[1] += len(fault_docs[(run, lst)])
    names = {"1": "uncited", "2": "thin", "3": "dates", "4": "names", "6": "tree"}
    print("All runs pooled (%d run-lists). Missed acts citing a marked document, against documents marked:" % len(runs))
    for sc in "12346":
        a, b, c, d = tot[sc]
        print("  %s %-8s missed acts %4d of %4d (%2.0f%%); documents marked %4d of %4d (%2.0f%%)"
              % (sc, names[sc], a, b, 100.0 * a / b if b else 0, c, d, 100.0 * c / d if d else 0))
    print("  5 cites    faulty versions citing a marked document: %d of %d" % tuple(ftot))


def costs():
    """(reader, list, stage) -> dollars, from notes/runs.tsv."""
    out = {}
    with open(os.path.join(ref.ROOT, "notes", "runs.tsv"), newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            m = re.match(r"modeltrial-(\w+)-([258])-(reader|audit-\w+|merge)$", r["run"])
            d = re.search(r"dollars ([0-9.]+)", r["note"] or "")
            if m and d:
                out[m.groups()] = out.get(m.groups(), 0) + float(d.group(1))
    return out


def coverage(asked=None):
    """asked: recipes to price on the three lists, each a list of ways (`coverage --recipe "sm1 hm1" ...`)."""
    versions, same, docs, _, _ = load()
    with open(os.path.join(ref.REF, "search", "drawn.tsv"), newline="") as f:
        drawn = {r["doc"] for r in csv.DictReader(f, delimiter="\t")}
    real = defaultdict(set)
    found = defaultdict(set)    # (run, list) -> acts
    sound = defaultdict(set)    # (run, list) -> acts with a sound version by the run
    on_drawn = set()
    for g, part in acts(versions, same).items():
        lst = g.split(".")[0]
        for n, letters in enumerate(part):
            vs = [versions[(g, x)] for x in letters]
            if not any(v["ans"].get("act") in ("yes", "partly", "") for v in vs):
                continue
            act = (g, n)
            real[lst].add(act)
            for v in vs:
                for r in v["runs"]:
                    run, eid = r.split(":", 1)
                    found[(run, lst)].add(act)
                    if v["verdict"] == "sound":
                        sound[(run, lst)].add(act)
                    reader, stage = run.split("/")
                    if drawn & set(docs.get((reader, stage, eid, lst), [])):
                        on_drawn.add(act)
    price = costs()
    ways = defaultdict(dict)    # list -> way name -> (reader, cost, found, sound)
    for (reader, lst, stage), c in price.items():
        if stage != "reader" or reader == "search":
            continue
        ways[lst][reader] = (reader, c, found[(reader + "/reader", lst)], sound[(reader + "/reader", lst)])
    for (reader, lst, stage), c in price.items():
        if stage.startswith("audit-") and (reader, lst, "reader") in price:
            ways[lst]["%s+%s" % (reader, stage[6:])] = (
                reader, price[(reader, lst, "reader")] + c, found[("%s/%s" % (reader, stage), lst)],
                sound[("%s/%s" % (reader, stage), lst)])

    def frontier(lists, label):
        names = sorted(set.intersection(*(set(ways[l]) for l in lists)))
        fam = defaultdict(list)
        for n in names:
            fam[ways[lists[0]][n][0]].append(n)
        total = sum(len(real[l]) for l in lists)
        dtotal = sum(1 for l in lists for a in real[l] if a in on_drawn)
        recs = []
        for choice in itertools.product(*[[None] + fam[k] for k in sorted(fam)]):
            pick = [c for c in choice if c]
            if not pick:
                continue
            cost = sum(ways[l][n][1] for l in lists for n in pick)
            f = sum(len(set().union(*[ways[l][n][2] for n in pick])) for l in lists)
            sset = [set().union(*[ways[l][n][3] for n in pick]) for l in lists]
            snd = sum(len(x) for x in sset)
            dsnd = sum(1 for x in sset for a in x if a in on_drawn)
            recs.append((cost, snd, f, dsnd, " + ".join(pick)))
        recs.sort()
        print("\n%s: %d real acts (%d on the search's documents); %d ways, %d recipes"
              % (label, total, dtotal, len(names), len(recs)))
        print("Each way alone:")
        for r in sorted((r for r in recs if " + " not in r[4]), key=lambda r: r[0]):
            print("  %-22s $%6.2f  sound %3.0f%%  found %3.0f%%  (search's documents: sound %3.0f%%)"
                  % (r[4], r[0], 100.0 * r[1] / total, 100.0 * r[2] / total, 100.0 * r[3] / dtotal))
        print("The cheapest recipe for each share of real acts with a sound entry:")
        for t in (40, 50, 60, 70, 80, 90):
            hit = [r for r in recs if 100.0 * r[1] / total >= t]
            if hit:
                r = min(hit)
                print("  %d%%: $%6.2f  sound %3.0f%%  found %3.0f%%  (search's documents %3.0f%%)  %s"
                      % (t, r[0], 100.0 * r[1] / total, 100.0 * r[2] / total, 100.0 * r[3] / dtotal, r[4]))
            else:
                print("  %d%%: no recipe" % t)
        print("The frontier (no cheaper recipe gives as much):")
        best = -1
        for r in recs:
            if r[1] > best:
                best = r[1]
                print("  $%6.2f  sound %3.0f%%  found %3.0f%%  (search's documents %3.0f%%)  %s"
                      % (r[0], 100.0 * r[1] / total, 100.0 * r[2] / total, 100.0 * r[3] / dtotal, r[4]))

    if asked:
        for pick in asked:
            total = sum(len(real[l]) for l in "258")
            if not all(n in ways[l] for l in "258" for n in pick):
                print("  %-28s not on all three lists" % " + ".join(pick))
                continue
            cost = sum(ways[l][n][1] for l in "258" for n in pick)
            snd = sum(len(set().union(*[ways[l][n][3] for n in pick])) for l in "258")
            f = sum(len(set().union(*[ways[l][n][2] for n in pick])) for l in "258")
            print("  %-28s $%6.2f  sound %3.0f%%  found %3.0f%%" % (" + ".join(pick), cost, 100.0 * snd / total,
                                                                    100.0 * f / total))
        return
    frontier(["2", "5", "8"], "The three lists")
    frontier(["5"], "List 5 alone")

    # The end-to-end test (point 11 of modeltrial.py): each arm to a merged calendar, priced whole. A merge's run is
    # saved as <merge>/<list>/reader; what it was given is the union of its sources, shown beside it.
    arms = [("ma", "one reader with an audit (so, Opus audit), merged under the new rules", [("so", "audit-opus")]),
            ("mg", "two readers, no audit (sm1, hm1), merged under the new rules", [("sm1", "reader"), ("hm1", "reader")]),
            ("mo", "two readers, no audit (sm1, hm1), merged under the old rules", [("sm1", "reader"), ("hm1", "reader")]),
            ("m3", "three readers, no audit (sm1, hm1, hl), merged under the new rules",
             [("sm1", "reader"), ("hm1", "reader"), ("hl", "reader")]),
            ("mw", "two readers, no audit (sm1, hm1), merged keeping the better-written line",
             [("sm1", "reader"), ("hm1", "reader")])]
    print("\nThe end-to-end test: the merged calendar against what the merger was given")
    for m, label, srcs in arms:
        lists = [l for l in "258" if (m, l, "merge") in price]
        if not lists:
            continue
        total = sum(len(real[l]) for l in lists)
        cost_in = sum(price.get((r, l, "reader"), 0) + (price.get((r, l, st), 0) if st != "reader" else 0)
                      for l in lists for r, st in srcs)
        cost_m = sum(price[(m, l, "merge")] for l in lists)
        f_in = sum(len(set().union(*[found[("%s/%s" % (r, st), l)] for r, st in srcs])) for l in lists)
        s_in = sum(len(set().union(*[sound[("%s/%s" % (r, st), l)] for r, st in srcs])) for l in lists)
        f_m = sum(len(found[(m + "/reader", l)]) for l in lists)
        s_m = sum(len(sound[(m + "/reader", l)]) for l in lists)
        print("  %s, lists %s (%d real acts)" % (label, ", ".join(lists), total))
        print("    given:  $%6.2f  sound %3.0f%%  found %3.0f%%" % (cost_in, 100.0 * s_in / total, 100.0 * f_in / total))
        print("    merged: $%6.2f  sound %3.0f%%  found %3.0f%%  (the merge $%.2f)"
              % (cost_in + cost_m, 100.0 * s_m / total, 100.0 * f_m / total, cost_m))
        for l in lists:
            t = len(real[l])
            print("      list %s: given sound %3.0f%%, merged sound %3.0f%%, of %d" % (
                l, 100.0 * len(set().union(*[sound[("%s/%s" % (r, st), l)] for r, st in srcs])) / t,
                100.0 * len(sound[(m + "/reader", l)]) / t, t))


def main(argv):
    if argv[:1] == ["coverage"] and "--recipe" in argv:
        return coverage([argv[i + 1].split() for i, a in enumerate(argv) if a == "--recipe"])
    if argv[:1] == ["coverage"]:
        return coverage()
    if argv[:1] == ["scripts"]:
        return scripts()
    if argv[:1] == ["marks"]:
        return marks()
    sonnet_only = "--sonnet" in argv
    versions, same, docs, how, items = load(sonnet_only)
    with open(os.path.join(ref.REF, "search", "drawn.tsv"), newline="") as f:
        drawn = {r["doc"] for r in csv.DictReader(f, delimiter="\t")}
    unjudged = sum(1 for v in versions.values() if not v.get("settled") and not any(v["ans"].values()))
    per = defaultdict(lambda: defaultdict(int))
    for (g, letter), v in versions.items():
        for run in v["runs"]:
            name = run.split(":")[0]
            per[name]["versions"] += 1
            per[name][v["verdict"]] += 1
            for q, a in v["ans"].items():
                if a:
                    per[name]["%s:%s" % (q, a)] += 1
    real = defaultdict(set)     # list -> real acts
    found = defaultdict(set)    # run -> acts
    finders = {}                # act -> runs
    on_drawn = set()
    for g, part in acts(versions, same).items():
        lst = g.split(".")[0]
        for n, letters in enumerate(part):
            act = (g, n)
            vs = [versions[(g, x)] for x in letters]
            if not any(v["ans"].get("act") in ("yes", "partly", "") for v in vs):
                continue
            real[lst].add(act)
            finders[act] = {r.split(":")[0] for v in vs for r in v["runs"]}
            for name in finders[act]:
                found[name].add(act)
            for v in vs:
                for r in v["runs"]:
                    reader, stage = r.split(":")[0].split("/")
                    if drawn & set(docs.get((reader, stage, r.split(":", 1)[1], lst), [])):
                        on_drawn.add(act)
    lists = defaultdict(set)
    for name in per:
        for act in found[name]:
            lists[name].add(act[0].split(".")[0])
    rows = []
    for name in sorted(per, key=lambda n: (n.split("/")[0] not in ARMS, n)):
        p = per[name]
        denom = sum(len(real[lst]) for lst in sorted(lists[name]))
        rows.append({"run": name, "lists": " ".join(sorted(lists[name])), "versions": p["versions"],
                     "sound": p["sound"], "fault": p["fault"], "open": p["open"],
                     "act_no": p["act:no"], "act_partly": p["act:partly"], "date_no": p["date:no"],
                     "date_looser": p["date:looser"], "facts_no": p["facts:no"], "facts_partly": p["facts:partly"],
                     "acts_found": len(found[name]), "acts_of_lists": denom,
                     "found_pct": "%.0f" % (100.0 * len(found[name]) / denom) if denom else "",
                     "sound_pct": "%.0f" % (100.0 * p["sound"] / p["versions"]) if p["versions"] else ""})
    only_search = {a for a in on_drawn if finders[a] == {"search/reader"}}
    no_arm = {a for a in on_drawn if not any(r.split("/")[0] in ARMS for r in finders[a])}
    out = os.path.join(ref.REF, "score-sonnet.tsv" if sonnet_only else "score.tsv")
    judge.write_tsv(out, rows, list(rows[0]))
    print("answers:", dict(how), "; versions not yet judged:", unjudged)
    print("%-18s %5s %4s %6s %5s %5s %6s %6s" % ("run", "lists", "vers", "sound%", "fault", "open", "found", "found%"))
    for r in rows:
        print("%-18s %5s %4d %6s %5d %5d %6d %6s" % (r["run"], r["lists"].replace(" ", ""), r["versions"],
                                                     r["sound_pct"], r["fault"], r["open"], r["acts_found"],
                                                     r["found_pct"]))
    print("real acts by list:", {k: len(v) for k, v in sorted(real.items())})
    print("on the search's documents: %d real acts; found by the search alone %d; by no arm (reader or audit) %d"
          % (len(on_drawn), len(only_search), len(no_arm)))
    print("written", out)


if __name__ == "__main__":
    main(sys.argv[1:])
