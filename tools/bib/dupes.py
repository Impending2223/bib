"""The likely duplicates of a calendar entry, or of each entry a patch adds: the entries of its days, from the tree, the
ledger and the inbox, that share something with it. A short list for a reader to look through before adding; it
changes nothing.

    ./bib dupes ID [ID...]          an entry of the tree, claimed in the ledger, or added by a patch in the inbox
    ./bib dupes PATCH [PATCH...]    each calendar entry the patch adds (an `add` op)

STYLE
 1. The days: the entry's date, the day before and the day after; an entry over a span ("Apr. 15–19"; its last day
    by daybook.end_of), its span and a day either side. Another entry falls on them where its own span meets them.
    A month-dated entry ('1961-04') is compared with the month-dated entries of its month only; a year-dated one
    with none.
 2. The pool: the calendar's dated entries in the tree; the entries the patches waiting in inbox/*.yaml add (not
    inbox/merged/, held/ or superseded/); and the ledger's claims (inbox/new-entries.tsv), which give a date, a
    thread and a few words only, leaving out a claim its words mark "(not used". An id is taken once: from the
    tree first, then the inbox, then the ledger. The entry itself, and its aliases, are left out.
 3. Kept: an entry of those days that shares with it a thread (its `thread` or an `also`), a `name:` tag, or a
    place (`place`), or whose `c` is similar: the ratio (STYLE 4) at LEVEL or over. Two keys do not count alone,
    being on too many entries: a common place (COMMON: Washington and Peking, a sixth of all entries between them);
    and the sitting President's name tag, which he has on all his own acts (as in tools/daybook/frus_survey.py,
    STYLE 5). His tag counts alone only on the same first day with a ratio of PRES_LEVEL or over: a news
    conference cut into one entry a subject, then joined, shares little more than his name and a few words.
 4. The ratio: the share of the shorter text's words that the other text holds. A text's words: its `c` (a ledger
    claim's words), plain (markup off) and folded (store.fold), the words of four letters or more, less STOP; a text
    of fewer than MIN_WORDS such words has a ratio of 0. The share of the shorter text serves a ledger claim of a
    few words as well as an entry. (Tried first, Dec. 16, 2026: difflib's ratio of the two texts; on the test it
    told the joined pairs from the rest no better, and took a millisecond a pair.)
 5. The rank: a shared thread 3, a shared name 2 each (the President 1), a shared place 1 (a common one 0.5), the
    ratio times 4, and 1 more for the same first day. Highest first; ties by date and id.
 6. Printed: the entry's id, day, thread, the length of its list and its `c`; then a line a kept entry: score, id,
    day, thread, the shared keys (thread:, name:, place:, words:RATIO where the ratio is at LEVEL or over), and
    where it waits when not in the tree; under it the first 90 characters of its `c`, plain (a claim's words).
 7. LEVEL and PRES_LEVEL were set from the pairs that `combine` joined (tools/workflow/dupes_test.py; the figures
    in notes/dupes-test.md): the lowest levels that find every pair of the test the higher would, the lists'
    length counted.
Not wired into patch-check or the merge (the assignment of Dec. 16, 2026).
"""
import datetime
import glob
import os
import re

from . import daybook, ledger, store
from .markup import plain

LEVEL = 0.3
PRES_LEVEL = 0.1
MIN_WORDS = 3
STOP = set("""about after also been being from have into more most only other over said says some such than that their
them then there these they this those under upon were what when where which while will with would""".split())
COMMON = {"washington", "peking"}
NOT_USED = re.compile(r"\(not used\b")
PRESIDENTS = [("1953-01-20", "eisenhower-dwight-d"), ("1961-01-20", "kennedy-john-f"),
              ("1963-11-22", "johnson-lyndon-b"), ("1969-01-20", "nixon-richard-m"), ("1974-08-09", "ford-gerald-r")]


def president_on(day):
    """The name tag's key of the sitting President on an ISO day."""
    cur = PRESIDENTS[0][1]
    for d, k in PRESIDENTS:
        if str(day) >= d:
            cur = k
    return "name:" + cur


# ---------------------------------------------------------------- an entry's keys

def item(e, where="tree"):
    """An entry (or a ledger row) as what is compared: its days, threads, names, places and text."""
    d = str(e.get("date") or "")
    first = last = None
    if len(d) == 10:
        try:
            first = datetime.date.fromisoformat(d)
            last = daybook.end_of(e) or first
        except ValueError:
            first = last = None
    threads = {t for t in [e.get("thread")] + store.as_list(e.get("also")) if t}
    text = store.fold(plain(str(e.get("c") or e.get("words") or "")))
    return {"id": str(e.get("id")), "date": d, "first": first, "last": last, "month": d if len(d) == 7 else None,
            "thread": e.get("thread"), "threads": threads,
            "names": {str(t) for t in (e.get("tags") or []) if str(t).startswith("name:")},
            "places": set(store.as_list(e.get("place"))),
            "words": {w for w in text.split() if len(w) > 3 and w not in STOP},
            "aliases": {str(a) for a in store.as_list(e.get("aliases"))},
            "show": plain(str(e.get("c") or e.get("words") or "")).replace("\n", " ")[:90], "where": where}


def window(it):
    """STYLE 1: (first, last) day of the entry's span and a day either side, or None."""
    if not it["first"]:
        return None
    one = datetime.timedelta(days=1)
    return it["first"] - one, it["last"] + one


def meets(it, x):
    """STYLE 1: x falls on it's days."""
    if it["month"]:
        return x["month"] == it["month"]
    w = window(it)
    return bool(w and x["first"] and x["first"] <= w[1] and w[0] <= x["last"])


def ratio(a, b):
    """STYLE 4: the share of the shorter text's words that the other holds, 0 to 1."""
    wa, wb = a["words"], b["words"]
    if len(wa) < MIN_WORDS or len(wb) < MIN_WORDS:
        return 0.0
    return len(wa & wb) / min(len(wa), len(wb))


def shared(it, x, level=None):
    """STYLE 3, 5: (score, [shared keys]) or None where x is not kept."""
    level = LEVEL if level is None else level
    pres = president_on(it["date"] or x["date"])
    th = sorted(it["threads"] & x["threads"])
    nm = sorted(it["names"] & x["names"])
    pl = sorted(it["places"] & x["places"])
    r = ratio(it, x)
    strong = th or [n for n in nm if n != pres] or [p for p in pl if p not in COMMON] or r >= level \
        or (pres in nm and it["first"] and x["first"] == it["first"] and r >= PRES_LEVEL)
    if not strong:
        return None
    score = 3 * bool(th) + sum(1 if n == pres else 2 for n in nm) + sum(0.5 if p in COMMON else 1 for p in pl)
    score += 4 * r + (1 if x["first"] and x["first"] == it["first"] else 0)
    keys = ["thread:" + t for t in th] + nm + ["place:" + p for p in pl]
    if r >= level:
        keys.append("words:%.2f" % r)
    return round(score, 2), keys


def rank(it, pool, level=None):
    """STYLE 3, 5: [(score, item, keys)] of the pool's entries kept for it, highest first."""
    out = []
    skip = {it["id"]} | it["aliases"]
    for x in pool.near(it):
        if x["id"] in skip or it["id"] in x["aliases"]:
            continue
        s = shared(it, x, level)
        if s:
            out.append((s[0], x, s[1]))
    out.sort(key=lambda t: (-t[0], t[1]["date"], t[1]["id"]))
    return out


class Pool:
    """Items indexed by the days they fall on (each day of a span) and by month (month-dated items)."""

    def __init__(self, items=()):
        self.by_id, self.by_day, self.by_month = {}, {}, {}
        for x in items:
            self.add(x)

    def add(self, x):
        """An id once: the first given is kept (STYLE 2)."""
        if x["id"] in self.by_id:
            return False
        self.by_id[x["id"]] = x
        if x["first"]:
            d = x["first"]
            while d <= x["last"]:
                self.by_day.setdefault(d, []).append(x)
                d += datetime.timedelta(days=1)
        elif x["month"]:
            self.by_month.setdefault(x["month"], []).append(x)
        return True

    def remove(self, eid):
        x = self.by_id.pop(eid, None)
        if x and x["first"]:
            d = x["first"]
            while d <= x["last"]:
                self.by_day[d].remove(x)
                d += datetime.timedelta(days=1)
        elif x and x["month"]:
            self.by_month[x["month"]].remove(x)
        return x

    def near(self, it):
        """STYLE 1: the items that fall on it's days, each once."""
        if it["month"]:
            return list(self.by_month.get(it["month"], []))
        w = window(it)
        if not w:
            return []
        out, seen, d = [], set(), w[0]
        while d <= w[1]:
            for x in self.by_day.get(d, []):
                if x["id"] not in seen:
                    seen.add(x["id"])
                    out.append(x)
            d += datetime.timedelta(days=1)
        return out


# ---------------------------------------------------------------- the pool

def inbox_patches():
    return sorted(glob.glob(os.path.join(store.ROOT, "inbox", "*.yaml")))


def patch_adds(path):
    """The calendar entries a patch adds."""
    try:
        d = store.load_yaml(path)
    except Exception:
        return []
    out = []
    for op in (d.get("ops") or []) if isinstance(d, dict) else []:
        if isinstance(op, dict) and "add" in op:
            e = (op["add"] or {}).get("entry") or {}
            if str(e.get("id", "")).startswith("cal.") and e.get("date"):
                out.append(e)
    return out


def tree_items(series):
    """The calendar's dated entries in the tree, as items."""
    return [item(e) for lst in series.lists.values() if lst.kind == "calendar"
            for _, e in lst.entries() if e.get("date")]


def pool(series):
    """STYLE 2: every calendar entry of the tree, the inbox and the ledger, an id once."""
    out = Pool(tree_items(series))
    for p in inbox_patches():
        for e in patch_adds(p):
            out.add(item(e, "inbox " + os.path.basename(p)))
    for r in ledger.rows():
        if not NOT_USED.search(r["words"]):
            out.add(item(r, "ledger " + r["patch"]))
    return out


# ---------------------------------------------------------------- the command

def report(series, args, level=None):
    """The lists for each ID or PATCH, as text, and whether any argument was not found."""
    everyone = pool(series)
    by_id = everyone.by_id
    lines, bad = [], False
    for a in args:
        if a.endswith(".yaml") or os.path.exists(a):
            ents = [item(e, "patch") for e in patch_adds(a)]
            if not ents:
                lines.append(f"{a}: no calendar entry added")
                bad = bad or not os.path.exists(a)
                continue
        elif a in by_id:
            ents = [by_id[a]]
        else:
            lines.append(f"{a}: no such entry in the tree, the inbox or the ledger")
            bad = True
            continue
        for it in ents:
            got = rank(it, everyone, level)
            lines.append(f"{it['id']}  {it['date']}  {it['thread'] or '-'}  ({len(got)})  {it['show']}")
            for score, x, keys in got:
                where = "" if x["where"] == "tree" else f"  [{x['where']}]"
                lines.append(f"  {score:5.2f}  {x['id']}  {x['date']}  {x['thread'] or '-'}  {' '.join(keys)}{where}")
                lines.append(f"         {x['show']}")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n", bad
