"""STYLE: a duplicate flag by shared proper nouns, measured against the merge's old and new flags (the owner, Dec. 16,
2026: "Could we check the match rate on proper nouns in the entry text instead?"). Reads only.

    python3 tools/workflow/nounflag.py            the table: each test's flags on trial A, and what it catches

1. Proper nouns and numbers: tools/bib/nouns.py (the merge's own). Proper nouns: the words of an entry's `c` (markup removed, accents and case folded after the test) that begin with
   a capital letter (a possessive 's dropped), less a short list of words that are capitalized only for their place in a sentence (The, In,
   He ...), the months and days, and single letters. "Common" proper nouns are the COMMON most frequent of them in
   the whole calendar (by the number of entries whose `c` has them: Kennedy, Soviet, United, States ...).
2. The tests, on two calendar entries of the same `date` as stored:
   - old: the merge's flag before Dec. 16, 2026 (the same thread, or a similarity over 0.6; workflow/flags.py)
   - new: the merge's flag since (a similarity over 0.6)
   - nouns>=K: K or more proper nouns shared; rare>=K: K or more shared that are not common;
     share>=R: shared proper nouns at least R of the smaller entry's
   - thread+rare>=1: the same thread and one shared proper noun that is not common
   - names+numbers>=R: as share, the numbers of a line (STYLE 1a) counted with its proper nouns
   - words>=R: shared ordinary words (STYLE 1b) at least R of the smaller entry's; and the mixed tests, by or, and,
     or the sum of the two shares; share>=0.5 or one number shared (dates and years left out)
3. Cost: trial A's new entries (the add ops of inbox/merged/*frus-1961-02-[1-6].yaml, as added), each against every
   other entry of its date in the tree and every other new entry: the pairs a test raises, and the new entries it
   flags (one flagged entry is read once at the merge). The old test's count here is the model's; the merges
   themselves wrote 731.
4. Catches: the trial's own duplicates found by the full comparison on the same date (TRIAL, 7: 4 sure or likely, 3
   probable), as added; and the joined pairs of earlier runs whose two entries carry the same date
   (workflow/dupes_test.py, joined_pairs).
"""
import collections
import functools
import glob
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bib import dupes, merge, store  # noqa: E402
from bib.nouns import MONTHS, STOP, nouns, numbers, overlap  # noqa: E402,F401

COMMON = 60
TRIAL = [("cal.1960-10-27.italy-2", "cal.1960-10-27.italy"),
         ("cal.1961-02-07.foreign-aid-2", "cal.1961-02-07.foreign-aid"),
         ("cal.1961-03-02.testing-2", "cal.1961-03-02.testing"),
         ("cal.1961-03.latin-america-3", "cal.1961-03.latin-america-2"),
         ("cal.1961-02-08.congo-lumumba-2", "cal.1961-02-08.congo-lumumba"),
         ("cal.1961-02-09.congo-lumumba-3", "cal.1961-02-09.congo-lumumba-2"),
         ("cal.1961-02-09.congo-lumumba-4", "cal.1961-02-09.congo-lumumba-2")]


@functools.lru_cache(maxsize=None)
def words(c):
    """STYLE 1b: the ordinary words of a line: lower case, four letters or more, not in STOP, folded."""
    out = set()
    for w in re.findall(r"[^\W\d_]+", merge.plain(str(c or ""))):
        if w[0].isupper() or len(w) < 4:
            continue
        f = store.fold(w).lower()
        if f not in STOP:
            out.add(f)
    return frozenset(out)


def common_nouns(entries, n=COMMON):
    df = collections.Counter()
    for e in entries:
        df.update(nouns(e.get("c")))
    return {w for w, _ in df.most_common(n)}


def tests(common):
    def sim(x, y):
        return merge.similar(merge.plain(x.get("c", "")), merge.plain(y.get("c", ""))) > 0.6

    def shared(x, y, rare=False):
        s = nouns(x.get("c")) & nouns(y.get("c"))
        return s - common if rare else s

    def share(x, y):
        a, b = nouns(x.get("c")), nouns(y.get("c"))
        return len(a & b) / max(1, min(len(a), len(b)))

    def nn(x, y, dates):
        return overlap(nouns(x.get("c")) | numbers(x.get("c"), dates), nouns(y.get("c")) | numbers(y.get("c"), dates))

    def ww(x, y):
        return overlap(words(x.get("c")), words(y.get("c")))

    same_th = lambda x, y: x.get("thread") == y.get("thread")  # noqa: E731
    return [
        ("old (thread or wording)", lambda x, y: same_th(x, y) or sim(x, y)),
        ("new (wording only)", sim),
        ("nouns>=1", lambda x, y: len(shared(x, y)) >= 1),
        ("nouns>=2", lambda x, y: len(shared(x, y)) >= 2),
        ("rare>=1", lambda x, y: len(shared(x, y, True)) >= 1),
        ("rare>=2", lambda x, y: len(shared(x, y, True)) >= 2),
        ("share>=0.5", lambda x, y: share(x, y) >= 0.5),
        ("thread+rare>=1", lambda x, y: same_th(x, y) and len(shared(x, y, True)) >= 1),
        ("names+numbers>=0.5", lambda x, y: nn(x, y, True) >= 0.5),
        ("names+numbers>=0.5, no dates", lambda x, y: nn(x, y, False) >= 0.5),
        ("words>=0.5", lambda x, y: ww(x, y) >= 0.5),
        ("words>=0.4", lambda x, y: ww(x, y) >= 0.4),
        ("share>=0.5 or words>=0.5", lambda x, y: share(x, y) >= 0.5 or ww(x, y) >= 0.5),
        ("names+numbers>=0.5 or words>=0.5", lambda x, y: nn(x, y, False) >= 0.5 or ww(x, y) >= 0.5),
        ("names+numbers>=0.4 and words>=0.25", lambda x, y: nn(x, y, False) >= 0.4 and ww(x, y) >= 0.25),
        ("names+numbers + words >= 0.8", lambda x, y: nn(x, y, False) + ww(x, y) >= 0.8),
        ("names+numbers + words >= 0.7", lambda x, y: nn(x, y, False) + ww(x, y) >= 0.7),
        ("share>=0.5 or a number shared, no dates",
         lambda x, y: share(x, y) >= 0.5 or bool(numbers(x.get("c"), False) & numbers(y.get("c"), False))),
    ]


def trial_adds():
    adds = {}
    for f in sorted(glob.glob(os.path.join(store.ROOT, "inbox", "merged", "*frus-1961-02-[1-6].yaml"))):
        for e in dupes.patch_adds(f):
            adds.setdefault(e["id"], e)
    return adds


def all_adds():
    adds = {}
    for f in sorted(glob.glob(os.path.join(store.ROOT, "inbox", "merged", "*.yaml"))):
        for e in dupes.patch_adds(f):
            adds.setdefault(e["id"], e)
    return adds


def cost(test, new, by_date):
    """STYLE 3: (pairs raised, new entries flagged)."""
    pairs, flagged = set(), set()
    for nid, x in new.items():
        for y in by_date.get(str(x.get("date")), []):
            if y["id"] == nid:
                continue
            if test(x, y):
                pairs.add(tuple(sorted((nid, y["id"]))))
                flagged.add(nid)
    return len(pairs), len(flagged)


def main():
    series = store.Series()
    tree = [e for lst in series.lists.values() if lst.kind == "calendar" for _, e in lst.entries() if "date" in e]
    common = common_nouns(tree)
    new = trial_adds()
    by_date = collections.defaultdict(list)
    for e in tree:
        if e["id"] not in new:
            by_date[str(e["date"])].append(e)
    for e in new.values():
        by_date[str(e["date"])].append(e)
    look = {e["id"]: e for e in tree}
    look.update(all_adds())
    trial = [(look[a], look[b]) for a, b in TRIAL]
    joined = []
    adds = all_adds()
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for _, e in lst.entries():
            for a in store.as_list(e.get("aliases")):
                x, y = adds.get(e["id"]), adds.get(str(a))
                if x and y and str(x.get("date")) == str(y.get("date")):
                    joined.append((x, y))
    print("common proper nouns left out of 'rare':", ", ".join(sorted(common)))
    print("test\tpairs raised on trial A\tnew entries flagged (of %d)\ttrial's same-day duplicates caught (of %d)"
          "\tjoined same-day pairs caught (of %d)" % (len(new), len(trial), len(joined)))
    for name, t in tests(common):
        p, f = cost(t, new, by_date)
        print("%s\t%d\t%d\t%d\t%d" % (name, p, f, sum(1 for x, y in trial if t(x, y)),
                                      sum(1 for x, y in joined if t(x, y))))


if __name__ == "__main__":
    main()
