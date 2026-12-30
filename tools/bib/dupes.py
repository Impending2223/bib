"""The likely duplicates of a calendar entry, or of each entry a patch adds: the entries of its days, from the tree, the
ledger and the inbox, that share something with it. A short list for a reader to look through before adding; it
changes nothing.

    ./bib dupes ID [ID...]          an entry of the tree, claimed in the ledger, or added by a patch in the inbox
    ./bib dupes PATCH [PATCH...]    each calendar entry the patch adds (an `add` op)

STYLE
 1. The days: the entry's date and WIDTH (2) days either side; an entry over a span ("Apr. 15–19"; its last day by
    daybook.end_of), its span and two days either side. Another day-dated entry falls on them where its own span
    meets them. A day-dated entry is also compared with the month-dated entries of each month its span touches and
    the year-dated entries of those years; a month-dated entry with the month-dated of its month, the year-dated of
    its year and the day-dated whose span touches its month; a year-dated entry with the year- and month-dated of its
    year, not its days (tried, Dec. 16, 2026: no pair of the test more, and lists of up to 1,255 entries). (LOOSE;
    with LOOSE off, and WIDTH 1, only day with day and like with like: the first trial.)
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
    An entry dated to another precision (a day against a month or a year, a month against a year) is kept only where
    it shares CROSS (2) of the four kinds of key: a thread, a name other than the President's, a place other than a
    common one, a ratio at LEVEL. With one kind, the lists of the whole tree were twice as long, for one pair more.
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
    length counted. WIDTH, LOOSE and CROSS too: the owner's test, 95% of the joined pairs, is out of reach of any
    window of two days and of the loose dates (195 of the 212 pairs at most); the setting kept finds 192.
Not wired into patch-check or the merge (the assignment of Dec. 16, 2026).
 8. The run log (the duplicate trials, Dec. 16, 2026: the owner's "dupes-forced agents"): each ID asked for alone
    (not a PATCH, which lists every entry at once) is written to RUNLOG, `.cache/dupes-runs.tsv` (time, id, date,
    the length of its list), which git ignores. patch-check reads it only where the worktree holds FORCE_MARK,
    `inbox/.require-dupes`, and only for the patches it names, or every patch where it names none (patchcheck
    STYLE 17); elsewhere the log is kept and read by nobody.
"""
import datetime
import glob
import os
import re

from . import daybook, ledger, store
from .markup import plain

LEVEL = 0.3
WIDTH = 2
LOOSE = True
CROSS = 2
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

class Item(dict):
    """What is compared of an entry. Its words and the text shown are worked out when first asked for: of the whole
    calendar only the entries of a few days are ever compared, and folding every line was most of the command's time."""

    def __missing__(self, k):
        if k == "words":
            self[k] = {w for w in store.fold(plain(self["text"])).split() if len(w) > 3 and w not in STOP}
        elif k == "show":
            self[k] = plain(self["text"]).replace("\n", " ")[:90]
        else:
            raise KeyError(k)
        return self[k]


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
    return Item({"id": str(e.get("id")), "date": d, "first": first, "last": last, "month": d if len(d) == 7 else None,
            "year": d if len(d) == 4 else None,
            "thread": e.get("thread"), "threads": threads,
            "names": {str(t) for t in (e.get("tags") or []) if str(t).startswith("name:")},
            "places": set(store.as_list(e.get("place"))),
            "text": str(e.get("c") or e.get("words") or ""),
            "aliases": {str(a) for a in store.as_list(e.get("aliases"))},
            "perhaps": {str(a) for a in store.as_list(e.get("perhaps"))},
            "where": where})


def window(it):
    """STYLE 1: (first, last) day of a day-dated entry's span and WIDTH days either side, or None."""
    if not it["first"]:
        return None
    w = datetime.timedelta(days=WIDTH)
    return it["first"] - w, it["last"] + w


def months_of(it):
    """The months ('1961-04') a day-dated entry's span touches."""
    out, d = set(), it["first"]
    while d and d <= it["last"]:
        out.add(d.isoformat()[:7])
        d = (d.replace(day=1) + datetime.timedelta(days=32)).replace(day=1)
    return out


def meets(it, x):
    """STYLE 1: x falls on it's days."""
    if it["first"]:
        if x["first"]:
            w = window(it)
            return x["first"] <= w[1] and w[0] <= x["last"]
        if not LOOSE:
            return False
        if x["month"]:
            return x["month"] in months_of(it)
        return bool(x["year"]) and x["year"] in {m[:4] for m in months_of(it)}
    if it["month"]:
        if x["month"]:
            return x["month"] == it["month"]
        if not LOOSE:
            return False
        if x["year"]:
            return x["year"] == it["month"][:4]
        return bool(x["first"]) and it["month"] in months_of(x)
    if it["year"]:
        if x["year"]:
            return x["year"] == it["year"]
        return LOOSE and bool(x["month"]) and x["month"][:4] == it["year"]
    return False


def precision(it):
    """'day', 'month' or 'year'."""
    return "day" if it["first"] else "month" if it["month"] else "year"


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
    kinds = bool(th) + bool([n for n in nm if n != pres]) + bool([p for p in pl if p not in COMMON]) + (r >= level)
    if precision(it) != precision(x):
        if kinds < CROSS:
            return None
    elif not (kinds or (pres in nm and it["first"] and x["first"] == it["first"] and r >= PRES_LEVEL)):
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
        if x["id"] in skip or it["id"] in x["aliases"] or x["id"] in it.get("perhaps", ()) \
                or it["id"] in x.get("perhaps", ()):      # a pair marked perhaps one unit is known (perhaps.py, STYLE 4)
            continue
        s = shared(it, x, level)
        if s:
            out.append((s[0], x, s[1]))
    out.sort(key=lambda t: (-t[0], t[1]["date"], t[1]["id"]))
    return out


class Pool:
    """Items indexed by the days they fall on (each day of a span), and the month- and year-dated by their month or
    year."""

    def __init__(self, items=()):
        self.by_id, self.by_day, self.by_loose = {}, {}, {}
        for x in items:
            self.add(x)

    def _buckets(self, x):
        if x["first"]:
            d = x["first"]
            while d <= x["last"]:
                yield self.by_day.setdefault(d, [])
                d += datetime.timedelta(days=1)
        elif x["month"] or x["year"]:
            yield self.by_loose.setdefault(x["month"] or x["year"], [])

    def add(self, x):
        """An id once: the first given is kept (STYLE 2)."""
        if x["id"] in self.by_id:
            return False
        self.by_id[x["id"]] = x
        for b in self._buckets(x):
            b.append(x)
        return True

    def remove(self, eid):
        x = self.by_id.pop(eid, None)
        if x:
            for b in self._buckets(x):
                b.remove(x)
        return x

    def near(self, it):
        """STYLE 1: the items that fall on it's days, each once."""
        cands = []
        if it["first"]:
            w = window(it)
            d = w[0]
            while d <= w[1]:
                cands += self.by_day.get(d, [])
                d += datetime.timedelta(days=1)
            if LOOSE:
                for m in sorted(months_of(it)):
                    cands += self.by_loose.get(m, [])
                for y in sorted({m[:4] for m in months_of(it)}):
                    cands += self.by_loose.get(y, [])
        elif it["month"]:
            cands += self.by_loose.get(it["month"], [])
            if LOOSE:
                cands += self.by_loose.get(it["month"][:4], [])
                d = datetime.date(int(it["month"][:4]), int(it["month"][5:7]), 1)
                while d.isoformat()[:7] == it["month"]:
                    cands += self.by_day.get(d, [])
                    d += datetime.timedelta(days=1)
        elif it["year"]:
            cands += self.by_loose.get(it["year"], [])
            if LOOSE:
                for m in range(1, 13):
                    cands += self.by_loose.get("%s-%02d" % (it["year"], m), [])
        out, seen = [], set()
        for x in cands:
            if x["id"] not in seen and meets(it, x):
                seen.add(x["id"])
                out.append(x)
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

RUNLOG = os.path.join(".cache", "dupes-runs.tsv")
FORCE_MARK = os.path.join("inbox", ".require-dupes")


def log_run(it, n):
    """STYLE 8: an ID asked for alone, written to the run log."""
    path = os.path.join(store.ROOT, RUNLOG)
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "a") as f:
            f.write("%s\t%s\t%s\t%d\n" % (datetime.datetime.now().isoformat(timespec="seconds"), it["id"],
                                          it["date"], n))
    except OSError:
        pass


def forced_for(patch_path, root=None):
    """STYLE 8: is PATCH held to the run log? Where FORCE_MARK is there: yes, if the mark is empty or names the
    patch (its file name, with or without .yaml, one a line)."""
    mark = os.path.join(root or store.ROOT, FORCE_MARK)
    if not os.path.exists(mark):
        return False
    names = {ln.strip() for ln in open(mark) if ln.strip()}
    base = os.path.basename(str(patch_path))
    return not names or base in names or base[:-5] in names


def logged_ids(root=None):
    """The ids the run log holds (STYLE 8)."""
    path = os.path.join(root or store.ROOT, RUNLOG)
    if not os.path.exists(path):
        return set()
    with open(path) as f:
        return {line.split("\t")[1] for line in f if line.count("\t") >= 3}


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
        alone = not (a.endswith(".yaml") or os.path.exists(a))
        for it in ents:
            got = rank(it, everyone, level)
            if alone:
                log_run(it, len(got))
            lines.append(f"{it['id']}  {it['date']}  {it['thread'] or '-'}  ({len(got)})  {it['show']}")
            for score, x, keys in got:
                where = "" if x["where"] == "tree" else f"  [{x['where']}]"
                lines.append(f"  {score:5.2f}  {x['id']}  {x['date']}  {x['thread'] or '-'}  {' '.join(keys)}{where}")
                lines.append(f"         {x['show']}")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n", bad
