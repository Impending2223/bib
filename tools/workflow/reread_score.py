"""STYLE: the reread trial's scores (notes/reread-trial/README.md, "What is measured", "Chance").

    python3 tools/workflow/reread_score.py cost        every agent's dollars, minutes and killed commands: OUT/cost.tsv
    python3 tools/workflow/reread_score.py score       every measure, by list and arm: OUT/scores.json, printed as tables
    python3 tools/workflow/reread_score.py score opus  the same from the Opus judge's documents, beside Sonnet's on them

1. An entry is at fault on date or facts when the judge's date is "no" or its facts "no" or "partly"; sound when its act is "yes",
   its date not "no" and its facts "yes" or "other".
2. An act is found when an entry not at fault tells it ("yes"); told in part when an entry tells it in part, or wholly but
   with a fault.
3. A point counts when any line of the set carries it. Acts the judge strikes (real "no") are left out for both arms.
4. The difference is always arm a less arm b; the interval is Student's t on the six lists (5 df: 2.571).
"""
import collections
import glob
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reread_judge as rj  # noqa: E402
import reread_ref as ref  # noqa: E402
import reread_trial as rt  # noqa: E402
import usage  # noqa: E402

LOGS = os.path.expanduser("~/.claude/projects/-home-user-bib/d3f0afe7-efb9-51f6-9beb-973d8e998710/subagents")
OUT = os.path.join(rt.OUT, "scores")
T5 = 2.571


def role(d):
    """An agent's description -> (arm, list, role), or (None, None, 'judging' ...)."""
    m = re.match(r"Read FRUS list (\d) \((\w+) tree\)", d)
    if m:
        return {"first": "a", "second": "a", "third": "b"}[m.group(2)], m.group(1), "haiku" if m.group(2) == "second" else "sonnet"
    m = re.match(r"Merge list (\d) \((.*)\)", d)
    if m:
        return "b" if "third" in m.group(2) else "a", m.group(1), "merger"
    return "", "", d


def cost():
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for p in sorted(glob.glob(os.path.join(LOGS, "agent-*.meta.json"))):
        with open(p) as f:
            m = json.load(f)
        with open(p.replace(".meta.json", ".jsonl"), encoding="utf-8") as f:
            text = f.readlines()
        t = usage.usage(text, m.get("model"))
        ts = [json.loads(x).get("timestamp") for x in text]
        ts = [x for x in ts if x]
        mins = (_t(ts[-1]) - _t(ts[0])) / 60
        killed = leaks = 0
        for x in text:
            r = json.loads(x)
            leaks += "queued_command" in x and r.get("type") == "attachment"
            c = (r.get("message") or {}).get("content")
            if r.get("type") == "user" and isinstance(c, list):
                for b in c:
                    if isinstance(b, dict) and b.get("type") == "tool_result":
                        s = json.dumps(b.get("content"))
                        killed += bool(re.search(r"\bKilled\b|[Ee]xit code 137|exit 137|rc=137|\bexit(ed)? (with code )?137", s))
        rows.append(list(role(m["description"])) + [round(t["dollars"], 3), round(t["dollars"] - cold(text)[1], 3), cold(text)[0], round(mins, 1), t["calls"], killed, leaks, os.path.basename(p)[6:-10]])
    rows.sort(key=lambda r: (r[0] == "", r[1], r[0], r[2]))
    with open(os.path.join(OUT, "cost.tsv"), "w") as f:
        f.write("arm\tlist\trole\tdollars\tdollars had the cache held\ttimes it lapsed\tminutes\ttool calls\treplies showing a killed command\tqueued messages\tagent\n")
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")
            print(*r, sep="\t")
    tot = collections.Counter()
    for r in rows:
        tot[r[0] or "judging and reference"] += r[3]
        tot[(r[0] or "judging and reference") + ", had the cache held"] += r[4]
    print({k: round(v, 2) for k, v in tot.items()})


def cold(lines):
    """(times, dollars): what was paid to write again a prompt the cache had held, after a wait longer than it keeps
    (five minutes): the part of each prompt already sent that was not read back, at the write price less the read price."""
    seen, prev, n, d = set(), 0, 0, 0.0
    for x in lines:
        r = json.loads(x)
        if r.get("type") != "assistant" or r["message"]["id"] in seen:
            continue
        seen.add(r["message"]["id"])
        u, k = r["message"]["usage"], usage.model_key(r["message"].get("model"))
        if not k:
            continue
        read = u.get("cache_read_input_tokens", 0) or 0
        if prev - read > 5000:
            n += 1
            d += (prev - read) * (usage.PRICES[k]["write_5m"] - usage.PRICES[k]["cache_read"]) / 1e6
        prev = read + (u.get("cache_creation_input_tokens", 0) or 0) + (u.get("input_tokens", 0) or 0)
    return n, d


def _t(s):
    import datetime
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


def answers(kind):
    """(acts, entries, extras): acts {act id: [(real, {(arm or None, version, id): (status, points)})]}; by the key."""
    acts, ents, extras, i = {}, {}, [], 0
    n = 1
    while os.path.exists(rj.answers(kind, n)):
        rows = rj.rows_of(kind, n)
        by = {r["name"]: r for r in rows}
        arm_of = {r["name"]: r["arm"] for r in rows if r["kind"] == "set"}

        def who(name):
            r = by[name]
            return (r["arm"] or arm_of.get(re.match(r"\d+[PQ]", name).group(0)), r["state"] if kind == "second" else "merged", r["id"])
        with open(rj.answers(kind, n), encoding="utf-8") as f:
            for x in f:
                if not x.strip():
                    continue
                r = json.loads(x)
                if "extra" in r:
                    i += 1
                    d = (r.get("P") or r.get("Q"))[0]
                    extras.append(dict(id="extra%d" % i, list=by[d]["list"], doc=by[d]["doc"], real=r["real"] == "yes",
                                       day=r.get("day"), what=r.get("what"), by={who(e) for s in "PQ" for e in r.get(s) or []}))
                elif "entry" in r:
                    if by[r["entry"]]["kind"] == "entry":
                        ents[who(r["entry"])] = dict(r, list=by[r["entry"]]["list"])
                else:
                    acts[by[str(r["act"])]["id"]] = (r["real"] == "yes", {who(e): (v[0], set(v[1])) for s in "PQ" for e, v in r[s].items()})
        n += 1
    return acts, ents, extras


def fault(e):
    return e and (e["date"] == "no" or e["facts"] in ("no", "partly"))


def sound(e):
    return e["act"] == "yes" and e["date"] != "no" and e["facts"] in ("yes", "other")


def reference():
    out = {}
    day = {}
    for lst in ref.LISTS:
        with open(os.path.join(rt.ROOT, "notes", "frus-reading", "1963-05-%s.tsv" % lst)) as f:
            for x in f:
                p = x.split("\t")
                day[p[0]] = p[3] if len(p) > 3 else ""
    with open(os.path.join(ref.OUT, "acts.jsonl"), encoding="utf-8") as f:
        for x in f:
            r = json.loads(x)
            r["own"] = r["day"].replace("by ", "") == day.get(r["doc"])
            out[r["id"]] = r
    return out


def tally(refs, acts, ents, extras, lst, arm, member, grade, only=None):
    """One set's measures. member(key) -> does the set hold this judged line?  grade(key) -> its judged entry or None."""
    c = collections.Counter()
    for i, a in refs.items():
        if a["list"] != lst or i not in acts or only and i not in only:
            continue
        real, told = acts[i]
        if not real:
            c["struck"] += 1
            continue
        c["acts"] += 1
        c["own"] += a["own"]
        mine = {k: v for k, v in told.items() if k[0] == arm and member(k)}
        yes = [k for k, v in mine.items() if v[0] == "yes"]
        good = any(not fault(grade(k)) for k in yes)
        c["found"] += good
        c["found_own"] += good and a["own"]
        c["part"] += not good and any(v[0] in ("yes", "part") for v in mine.values())
        pts = set().union(*[v[1] for v in mine.values()]) if mine else set()
        pts = {p for p in pts if isinstance(p, int) and 1 <= p <= len(a["points"])}
        clean = set().union(*[v[1] for k, v in mine.items() if not fault(grade(k))]) if mine else set()
        c["points"] += len(a["points"])
        c["told"] += len(pts)
        c["told_clean"] += len(pts & clean)
        c["points3"] += min(3, len(a["points"]))
        c["told3"] += len([p for p in pts if p <= 3])
    for x in extras:
        if x["list"] == lst and x["real"]:
            c["extra"] += 1
            c["extra_found"] += any(k[0] == arm and member(k) and not fault(grade(k)) for k in x["by"])
    return c


def rates(c):
    r = {"found": c["found"] / c["acts"], "found+extra": (c["found"] + c["extra_found"]) / (c["acts"] + c["extra"]),
         "in part": c["part"] / c["acts"], "own day": c["found_own"] / max(1, c["own"]),
         "other days": (c["found"] - c["found_own"]) / max(1, c["acts"] - c["own"]),
         "substance": c["told"] / c["points"], "substance, sound lines": c["told_clean"] / c["points"], "first three points": c["told3"] / c["points3"]}
    if c["entries"]:
        r["sound"] = c["sound"] / c["entries"]
    return r


def interval(ds):
    m = sum(ds) / len(ds)
    s = math.sqrt(sum((d - m) ** 2 for d in ds) / (len(ds) - 1))
    h = T5 * s / math.sqrt(len(ds))
    return m, m - h, m + h


def table(name, by):
    """by: {(arm, list): Counter}; arms by their first letter in the order given."""
    arms = sorted({a for a, _ in by})
    ra = {k: rates(v) for k, v in by.items()}
    tot = {a: rates(sum((v for (x, _), v in by.items() if x == a), collections.Counter())) for a in arms}
    print("\n== %s: %s" % (name, " | ".join(arms)))
    out = {}
    for m in tot[arms[0]]:
        if m not in tot[arms[1]]:
            continue
        ds = [ra[arms[0], x][m] - ra[arms[1], x][m] for x in ref.LISTS if (arms[0], x) in ra]
        mean, lo, hi = interval(ds) if len(ds) > 1 else (ds[0], 0, 0)
        out[m] = {"pooled": [tot[a][m] for a in arms], "lists": [[ra[a, x][m] for a in arms] for x in ref.LISTS if (arms[0], x) in ra], "diff": [mean, lo, hi]}
        print("%-24s %5.1f %5.1f   diff %+5.1f (%+.1f to %+.1f)   by list %s" % (
            m, 100 * tot[arms[0]][m], 100 * tot[arms[1]][m], 100 * mean, 100 * lo, 100 * hi, " ".join("%+.1f" % (100 * d) for d in ds)))
    return out


def score(kind="sonnet"):
    os.makedirs(OUT, exist_ok=True)
    refs = reference()
    acts, ents, extras = answers(kind)
    only = None
    res = {}
    if kind == "opus":
        only = set(acts)
        sa = answers("sonnet")
        agree(acts, ents, sa[0], sa[1])
    for k2, (ac, en, ex) in ([("opus", (acts, ents, extras)), ("sonnet on the same", (sa[0], sa[1], []))] if only else [("sonnet", (acts, ents, extras))]):
        by = {}
        for arm in "ab":
            for lst in ref.LISTS:
                c = tally(refs, ac, en, ex, lst, arm, lambda k: True, lambda k: en.get(k), only)
                mine = [e for k, e in en.items() if k[0] == arm and e["list"] == lst and (not only or k in ents)]
                c["entries"], c["sound"] = len(mine), sum(map(sound, mine))
                by[arm, lst] = c
        res[k2] = table("finished calendar, %s judge" % k2, by)
        for arm in "ab":
            t = sum((v for (x, _), v in by.items() if x == arm), collections.Counter())
            print(arm, dict(t))
            res[k2]["counts " + arm] = dict(t)
        kinds = {a: collections.Counter(e.get("kind") for k, e in en.items() if k[0] == a and not sound(e)) for a in "ab"}
        print("faults by kind", {a: dict(v) for a, v in kinds.items()})
        res[k2]["kinds"] = {a: {str(x): y for x, y in v.items()} for a, v in kinds.items()}
    if not only and os.path.exists(rj.answers("second", 1)):
        res.update(second(refs, acts, ents, extras))
    with open(os.path.join(OUT, "scores-%s.json" % kind), "w") as f:
        json.dump(res, f, indent=1, sort_keys=True)


def second(refs, acts, ents, extras):
    """The Sonnet patches as handed in and before the reread, and what was added after each."""
    a2, e2, _ = answers("second")
    # the second round's early lines join the first round's answers, act by act
    shown = collections.defaultdict(set)      # document -> finished lines judged again there
    early = collections.defaultdict(set)      # (arm, version) -> ids whose line then differed from the finished one
    for n in range(1, 1000):
        if not os.path.exists(rj.answers("second", n)):
            break
        for r in rj.rows_of("second", n):
            if r["state"] == "merged":
                shown[r["doc"]].add((r["arm"], "merged", r["id"]))
            elif r["kind"] in ("entry", "context"):
                for v in r["state"].split("+"):
                    early[r["arm"], v].add(r["id"])
    both = {}
    for i, (real, told) in acts.items():
        t = dict(told)
        if i in a2:
            t = {k: v for k, v in t.items() if k not in shown[refs[i]["doc"]]}   # a line judged again takes the second answer
            t.update(a2[i][1])
        both[i] = (real, t)
    grades = dict(ents)
    grades.update(e2)
    out, tabs = {}, {}
    sets = {}
    for arm in "ab":
        for lst in ref.LISTS:
            for v, es in rj.versions(arm, lst).items():
                def member(k, v=v, es=es, arm=arm):
                    if k[1] == "merged":
                        return k[2] in es and k[2] not in early[arm, v] or k[2] in olds
                    return v in k[1].split("+") and k[2] in es
                with open(os.path.join(rj.OUT, "lines-%s-%s.json" % (arm, lst))) as f:
                    fin = json.load(f)
                olds = {k[2] for r, t in acts.values() for k in t if k[0] == arm and k[2] not in fin}   # older entries, shown to both
                c = tally(refs, both, grades, extras, lst, arm, member, lambda k: grades.get(k))
                mine = [e for k, e in grades.items() if k[0] == arm and e["list"] == lst and k[2] not in olds and member(k)]
                c["entries"], c["sound"] = len(mine), sum(map(sound, mine))
                sets[arm, v, lst] = c
            c = tally(refs, both, grades, extras, lst, arm, lambda k: k[1] == "merged", lambda k: grades.get(k))
            mine = [e for k, e in grades.items() if k[0] == arm and e["list"] == lst and k[1] == "merged"]
            c["entries"], c["sound"] = len(mine), sum(map(sound, mine))
            sets[arm, "merged", lst] = c
    out["handed in"] = table("the two Sonnet patches as handed in", {("%s" % a, x): sets[a, "handin", x] for a in "ab" for x in ref.LISTS})
    out["first"] = table("a's as handed in, b's before its reread", {(a, x): sets[a, v, x] for a, v in (("a", "handin"), ("b", "before")) for x in ref.LISTS})
    out["a gain"] = table("arm a: finished less Sonnet's as handed in", {(n, x): sets["a", v, x] for n, v in (("1 merged", "merged"), ("2 handin", "handin")) for x in ref.LISTS})
    out["b reread"] = table("arm b: as handed in less before the reread", {(n, x): sets["b", v, x] for n, v in (("1 handin", "handin"), ("2 before", "before")) for x in ref.LISTS})
    out["b gain"] = table("arm b: finished less before the reread", {(n, x): sets["b", v, x] for n, v in (("1 merged", "merged"), ("2 before", "before")) for x in ref.LISTS})
    for (a, v) in (("a", "handin"), ("a", "merged"), ("b", "before"), ("b", "handin"), ("b", "merged")):
        t = sum((sets[a, v, x] for x in ref.LISTS), collections.Counter())
        print(a, v, dict(t))
        out["counts %s %s" % (a, v)] = dict(t)
    # faults mended and made, line by line
    for a, v in (("a", "handin"), ("b", "before"), ("b", "handin")):
        m = collections.Counter()
        for (arm, vs, i), e in e2.items():
            if arm == a and v in vs.split("+"):
                f = e2.get((a, "merged", i))
                if not f:
                    m["line gone or combined"] += 1
                else:
                    m["lines changed"] += 1
                    m["mended: %s" % e.get("kind")] += not sound(e) and sound(f)
                    m["made: %s" % f.get("kind")] += sound(e) and not sound(f)
        print("from", a, v, "to the merged tree:", {k: n for k, n in m.items() if n})
        out["faults from %s %s" % (a, v)] = {k: n for k, n in m.items() if n}
    return out


def agree(oa, oe, sa, se):
    c = collections.Counter()
    for i, (real, told) in oa.items():
        if i not in sa:
            continue
        c["acts"] += 1
        c["same on real"] += real == sa[i][0]
        for arm in "ab":
            def st(t):
                vs = [v[0] for k, v in t.items() if k[0] == arm]
                return "yes" if "yes" in vs else "part" if "part" in vs else "no"
            c["told, answers"] += 1
            c["told, same"] += st(told) == st(sa[i][1])
    for k, e in oe.items():
        if k in se:
            c["entries"] += 1
            c["sound, same"] += sound(e) == sound(se[k])
            c["opus finds fault"] += not sound(e)
            c["sonnet finds fault"] += not sound(se[k])
            c["both find fault"] += not sound(e) and not sound(se[k])
    print("agreement", dict(c))


if __name__ == "__main__":
    globals()[{"cost": "cost", "score": "score"}[sys.argv[1]]](*sys.argv[2:])
