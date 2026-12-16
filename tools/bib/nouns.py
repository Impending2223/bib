"""STYLE: the merge's duplicate test for two calendar entries of one date: whether their lines name the same matter
(the owner, Dec. 16, 2026: "make that the merge flag"; measured in tools/workflow/nounflag.py, notes/workflow-trial.md).

1. Proper nouns: the words of a line (`c`, markup removed) that begin with a capital letter, a possessive 's dropped,
   folded to lower case without accents; less STOP (words capitalized only for their place in a sentence) and the
   months and days.
2. Numbers: the numbers of two digits or more ('71'; '1,500' gives '1500'), less a day after a month ('Feb. 14') and a
   year 1900-1999.
3. Two lines name the same matter where at least half the proper nouns of the line with fewer are in the other, or
   they share a number. On trial A (Feb. 1961) this raised 1,620 pairs where the old flag (the same thread, or nearly
   the same words) raised 2,736, and caught 119 of 153 same-day pairs joined by hand in earlier runs (the old: 92).
"""
import functools
import re

from . import store
from .markup import plain

STOP = frozenset("""the a an in on at by for with after before his her their its it he she they this that these those
both all some most many no not each one two three four five six seven eight nine ten if as of to from and or but when
while where whether there here what which who whom whose why how than then so also only yet still once again among
between under over into upon about against during without within through new first second third last next mr mrs dr
gen general sir""".split())
MONTHS = frozenset("""january february march april may june july august september october november december jan feb
mar apr jun jul aug sep sept oct nov dec monday tuesday wednesday thursday friday saturday sunday""".split())
MONTH_ABBR = r"(?:Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)\.?"


@functools.lru_cache(maxsize=None)
def nouns(c):
    """STYLE 1."""
    out = set()
    for w in re.findall(r"[^\W\d_][\w'’.-]*", plain(str(c or ""))):
        w = re.sub(r"['’]s$", "", w).strip(".'’-")
        if len(w) < 2 or not w[0].isupper():
            continue
        f = store.fold(w).lower()
        if f not in STOP and f not in MONTHS:
            out.add(f)
    return frozenset(out)


@functools.lru_cache(maxsize=None)
def numbers(c, dates=False):
    """STYLE 2. dates=True keeps the days after a month and the years."""
    t = plain(str(c or ""))
    if not dates:
        t = re.sub(MONTH_ABBR + r"\s+\d{1,2}(?:[–-]\d{1,2})?\b", " ", t)
    out = set()
    for m in re.findall(r"\d[\d,.]*\d", t):
        n = re.sub(r"[,.]", "", m)
        if not dates and re.fullmatch(r"19\d\d", n):
            continue
        out.add(n)
    return frozenset(out)


def overlap(a, b):
    """The share of the smaller set found in the other (0 where either is empty)."""
    return len(a & b) / max(1, min(len(a), len(b))) if a and b else 0.0


def same_matter(x, y):
    """STYLE 3, for two entries."""
    cx, cy = str(x.get("c") or ""), str(y.get("c") or "")
    return overlap(nouns(cx), nouns(cy)) >= 0.5 or bool(numbers(cx) & numbers(cy))
