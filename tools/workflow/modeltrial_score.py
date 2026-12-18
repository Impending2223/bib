"""STYLE: the model trials' scores (work/proposals/model-trials.md, sections 4, 6 and 7): every saved run measured
against the reference, side by side, with no threshold. Reads notes/model-trial/ref/ (groups, the judges' key and
items, the judges' answers in /home/user/trials/judge/, the owner's answers); writes notes/model-trial/ref/score.tsv
and prints the table.

    python3 tools/workflow/modeltrial_score.py            the table, and score.tsv
    python3 tools/workflow/modeltrial_score.py --sonnet   the same, on Sonnet's answers alone (a check on the rule below)

1. An answer stands as follows. The owner's answer, where the owner gave one, stands. Two judges who agree stand.
   Where they differ: on `facts`, the answer of the judge who said yes stands, as the owner's answers did on every
   such split of the first fifteen items (Dec. 17, 2026; and rules/owner-words, "answered against the source the
   reader had"); any other split is open. One judge alone stands. A `same` answer is Sonnet's where the judges differ
   (Sonnet answered every group; Opus only the groups of the first round).
2. A version (an entry as a run wrote it) is sound where act is yes, date is yes or report (C6), and facts is yes; at
   fault where any answer is no, partly or looser; open otherwise. A group settled without a judge (every run entered
   it alike) is sound.
3. An act is a part of a group's `same` answer (a group of one version is one act). It is real where any of its
   versions has act yes or partly, or open. A run finds an act where one of its versions is in it. Found is the share
   of the real acts of the run's lists that the run found; every run's denominator is the acts all runs found, plus
   the search's.
4. Missed by all: the acts on the documents the search read (notes/model-trial/ref/search/drawn.tsv, one in five)
   that only the search found, against all the real acts on those documents.
5. A version written by several runs (a reader's line its audit left alone) counts for each.
"""
import csv
import glob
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


def main(argv):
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
