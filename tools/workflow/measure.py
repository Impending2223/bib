"""STYLE: the figures behind work/proposals/workflow-efficiency.md, from the calendar as it stands. Reads only.

    python3 tools/workflow/measure.py            # all sections
    python3 tools/workflow/measure.py dupes      # one section: density, dupes, threads, press

- density: entries per day and per thread-day; how many same-day entries a new entry is compared with (C7).
- dupes: how many same-day entries share a thread, a name tag or a place with each entry (the size of a scripted
  short list), and, for each pair joined by `combine` whose two `add` ops are still in inbox/merged/, whether
  that short list (or similar words in `c`) would have found it.
- threads: entries per thread, per thread-quarter (the [thread-size] prompt of check.py), and what caps would catch.
- press: entries citing *Renmin ribao* or *Cankao xiaoxi*, by month.
Writes nothing. Run it before and after a trial to compare.
"""
import collections
import difflib
import glob
import os
import re
import statistics
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import store  # noqa: E402

ROOT = store.ROOT


def entries():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "lists/cal/1*.yaml"))):
        out += store.load_yaml(f).get("entries") or []
    return out


def stats(v):
    v = sorted(v)
    return "mean %.1f, median %d, 90th pct %d, max %d" % (statistics.mean(v), v[len(v) // 2], v[int(.9 * (len(v) - 1))], v[-1])


def keys(e):
    names = {t for t in (e.get("tags") or []) if str(t).startswith("name:")}
    return names, set(store.as_list(e.get("place"))), {e.get("thread")} | set(store.as_list(e.get("also")))


def density(es):
    day = collections.Counter(str(e["date"]) for e in es if len(str(e.get("date", ""))) == 10)
    td = collections.Counter((str(e["date"]), e.get("thread")) for e in es if len(str(e.get("date", ""))) == 10)
    dated = [e for e in es if len(str(e.get("date", ""))) == 10]
    print("entries", len(es), "day-dated", len(dated), "days", len(day))
    print("entries per day:", stats(day.values()))
    print("same-day entries a new entry is compared with (C7):", stats(day[str(e["date"])] for e in dated))
    print("entries per thread-day:", stats(td.values()))
    print("share of entries sharing day and thread with another (patch-check's flag): %.0f%%"
          % (100 * sum(1 for e in dated if td[(str(e["date"]), e.get("thread"))] > 1) / len(dated)))


def dupes(es):
    byday = collections.defaultdict(list)
    for e in es:
        if len(str(e.get("date", ""))) == 10:
            byday[str(e["date"])].append(keys(e))
    sizes = collections.defaultdict(list)
    for ks in byday.values():
        for i, (n, p, t) in enumerate(ks):
            c = collections.Counter()
            for j, (n2, p2, t2) in enumerate(ks):
                if i != j:
                    c["all"] += 1
                    c["thread"] += bool(t & t2)
                    c["thread, name or place"] += bool(t & t2 or n & n2 or p & p2)
            for k in ("all", "thread", "thread, name or place"):
                sizes[k].append(c[k])
    for k, v in sizes.items():
        print("same-day entries sharing %s: %s" % (k, stats(v)))
    adds = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "inbox/merged/*.yaml"))):
        try:
            d = store.load_yaml(f)
        except Exception:
            continue
        for op in (d.get("ops") or []) if isinstance(d, dict) else []:
            if isinstance(op, dict) and "add" in op:
                e = (op["add"] or {}).get("entry") or {}
                if e.get("id"):
                    adds.setdefault(e["id"], e)
    c = collections.Counter()
    for e in es:
        for a in e.get("aliases") or []:
            x, y = adds.get(e["id"]), adds.get(str(a))
            if not (x and y):
                c["pair not traceable"] += 1
                continue
            if str(x.get("date")) != str(y.get("date")):
                c["pair on different days"] += 1
                continue
            (n1, p1, t1), (n2, p2, t2) = keys(x), keys(y)
            words = difflib.SequenceMatcher(None, str(x.get("c", "")), str(y.get("c", ""))).ratio() > .4
            c["same-day pairs"] += 1
            c["  in different threads"] += not (t1 & t2)
            c["  found by thread, name, place or words"] += bool(t1 & t2 or n1 & n2 or p1 & p2 or words)
    for k, v in c.items():
        print("joined duplicates, %s: %d" % (k, v))


def threads(es):
    tot = collections.Counter(e.get("thread") for e in es)
    q = collections.Counter()
    for e in es:
        d = str(e.get("date", ""))
        if len(d) >= 7:
            q[(e.get("thread"), "%sQ%d" % (d[:4], (int(d[5:7]) - 1) // 3 + 1))] += 1
    print("threads used:", len(tot), "; entries per thread:", stats(tot.values()))
    over = [(k, v) for k, v in q.items() if v > 150]
    print("thread-quarters over 150 entries: %d, in %d threads, %d entries" % (len(over), len({k[0] for k, _ in over}), sum(v for _, v in over)))
    for cap in (500, 1000, 2000):
        big = [k for k, n in tot.items() if n > cap]
        print("threads over %d entries: %d, with %.0f%% of all entries" % (cap, len(big), 100 * sum(tot[k] for k in big) / len(es)))
    print("largest:", ", ".join("%s %d" % kv for kv in tot.most_common(10)))


def press(es):
    rx = re.compile(r"Renmin ribao|Cankao xiaoxi|人民日报|参考消息|cankaoxiaoxi|renmin-ribao")
    by = collections.Counter(str(e.get("date", ""))[:7] for e in es if rx.search(str(e.get("n", "")) + str(e.get("c", ""))))
    allm = collections.Counter(str(e.get("date", ""))[:7] for e in es)
    print("entries citing the two papers:", sum(by.values()))
    for m, n in sorted(by.items(), key=lambda kv: -kv[1])[:5]:
        print("  %s: %d of %d (%.0f%%)" % (m, n, allm[m], 100 * n / allm[m]))


if __name__ == "__main__":
    es = entries()
    want = sys.argv[1:] or ["density", "dupes", "threads", "press"]
    for name in want:
        print("==", name)
        globals()[name](es)
