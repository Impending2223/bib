"""The words the calendar writes as a title before a person's surname, counted: the source of nametags.TITLE_WORDS
(tools/bib/nametags.py, STYLE 6; the owner, Dec. 21, 2026, on "Admiral Barjot": "our general problem of
under-naming"). It reads the tree; it changes nothing.

    python3 -I tools/names/title_words.py [--min N]     the candidates, most frequent first

STYLE
1. A candidate: a capitalized word written mid-sentence (after a lower-case word, a comma, a semicolon, a colon or a
   bracket) right before the surname of a person the same entry tags ('to Admiral Burke', 'with Governor Brown').
2. Kept as a title where the calendar also writes the word in lower case ('the governor', 'an admiral'), or where it
   is an abbreviation of five letters or fewer with its stop ('Gen.', 'Mrs.'); at least N times before a surname
   (--min, 2). Given names (Robert), places and particles (De, Van) fail the test of lower case; the words left that
   are no title (a word that opens a sentence after a colon, 'Draft', 'Bill') are left out by hand in nametags.
3. Printed as word, count before a surname, count in lower case; the list kept in nametags is not rewritten.
"""
import argparse
import collections
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from bib import lives, nametags, store  # noqa: E402


def counts(series):
    """({word: times before a tagged surname}, {lower-case word: times})."""
    lives.everyone(series)
    alias = lives._CACHE.get("frus-alias", {})
    sur = {lives.key_of(p["name"]): (p["sur"].split()[-1] if "," in p["name"] else p["name"].split()[0])
           for p in lives.everyone(series) if p.get("sur") or p.get("name")}
    before, lower = collections.Counter(), collections.Counter()
    for e in nametags.calendar_entries(series):
        for c in store.as_list(e.get("c")):
            if not isinstance(c, str):
                continue
            lower.update(re.findall(r"(?<![\w'-])[a-z]+(?![\w'-])", c))
            for k in nametags.tagged(e, alias):
                w = sur.get(alias.get(k, k))
                if not w:
                    continue
                rx = r"(?<=[a-z,;:(] )([A-Z][a-z]+\.?|[A-Z][a-z]+-[A-Z][a-z]+) " + re.escape(w) + r"\b"
                before.update(m.group(1) for m in re.finditer(rx, c))
    return before, lower


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--min", type=int, default=2)
    a = ap.parse_args(argv)
    before, lower = counts(store.Series())
    for w, n in before.most_common():
        lw = w.rstrip(".").lower()
        if n >= a.min and (lower[lw] or (w.endswith(".") and len(w) <= 5)):
            kept = "kept" if w in nametags.TITLE_WORDS else ""
            print(f"{w}\t{n}\t{lower[lw]}\t{kept}")


if __name__ == "__main__":
    main()
