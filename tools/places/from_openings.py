"""An entry's `place:` from the place its line opens with: "Detroit, a one-day trip ...", "San Francisco, the Hilton: ...",
"The White House, lunch."

    python3 -I tools/places/from_openings.py [--not ID,ID] [--write]

STYLE
 1. Read: calendar entries with a line of words and no `place:`, not tagged `ok:fields-place`. The opening is a
    gazetteer name (its State's or country's name with it or not), then a comma, a full stop or a colon.
 2. Left alone: a name two rows share; a State or a country (a line that opens "Indonesia: ..." names its subject);
    a name standing for a government or a wire's dateline, `STANDS`, unless a full stop follows it; a name followed by
    another place or by "and" (a list); a line whose next word is a verb of saying ("Paris, says ...").
    A name that is some person's surname in the calendar's tags ("Mansfield:", "Houston, ...") is left for the eye.
 3. "The White House" and "the Senate caucus room" are Washington.
 4. A dry run prints what it would set; --write sets it, less the ids given to --not. Read the dry run first. A second run finds nothing.
"""
import collections
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))

from tools.bib import places, store  # noqa: E402

STANDS = {"washington", "moscow", "peking", "hanoi", "saigon", "london", "paris", "bonn", "tokyo", "taipei", "cairo",
          "havana", "new-delhi", "pretoria", "belgrade", "rome", "warsaw", "prague", "budapest", "ottawa"}
ROOMS = {"The White House": "washington", "The Senate caucus room": "washington"}
SAYS = re.compile(r"\s*(?:says?|said|and|or|to|in|which|that|the capital)\b")


def names():
    """name -> the one key it names (STYLE 2)."""
    out = collections.defaultdict(set)
    countries = {str(p.get("name")) for p in store.load_yaml("sources/polities.yaml")["polities"].values()}
    countries |= {str(r["name"]) for r in places._load()[0] if r.get("kind") == "state"} | {"New York"}
    for r in places._load()[0]:
        if r.get("kind") == "state" or not r.get("name") or str(r["name"]) in countries:
            continue
        n = str(r["name"])
        out[n[:1].upper() + n[1:]].add(r["key"])
        if n.split(",")[0] not in countries:
            out[n.split(",")[0]].add(r["key"])
    got = {n: next(iter(v)) for n, v in out.items() if len(v) == 1}
    got.update(ROOMS)
    return got


def surnames(s):
    """The first part of every person's key the calendar tags: a line that opens with one may be about the person."""
    return {str(g)[5:].split("-")[0] for _, e in s.lists["cal"].entries() for g in e.get("tags") or []
            if str(g).startswith("name:")}


def opening(c, by):
    m = re.match(r"((?:The |the )?[A-ZÀ-Ỵ][\w.'’À-ỹ-]*(?: (?:[A-ZÀ-Ỵ][\w.'’À-ỹ-]*|de|del|la|of|the))*)", c)
    if not m:
        return None
    words = m.group(1).rstrip(".")
    key = by.get(words)
    if not key:
        return None
    rest = c[len(words):]
    if not re.match(r"[,.:]\s", rest) or (rest[0] == "," and SAYS.match(rest[1:])):
        return None
    if rest[0] != "." and key in STANDS and words not in ROOMS:
        return None
    nxt = re.match(r"[,.:]\s+((?:[A-ZÀ-Ỵ][\w.À-ỹ-]*\s?)+)", rest)
    if rest[0] == "," and nxt and nxt.group(1).strip() in by:
        return None
    return key


def main():
    a = sys.argv[1:]
    s, by = store.Series("."), names()
    sur = surnames(s)
    by = {n: k for n, k in by.items() if n.lower() not in sur}
    skip = set(a[a.index("--not") + 1].split(",")) if "--not" in a else set()
    did, files = collections.Counter(), set()
    for f, e in s.lists["cal"].entries():
        if e.get("place") or not isinstance(e.get("c"), str) or "ok:fields-place" in (e.get("tags") or []):
            continue
        if e["id"].startswith("cal.thread.") or e["id"] in skip:
            continue
        k = opening(e["c"], by)
        if k:
            did[k] += 1
            print(e["id"], k, e["c"][:110], sep="\t")
            e["place"] = k
            files.add(f)
    print(sum(did.values()), "entries;", did.most_common(12))
    if "--write" in a:
        for f in files:
            s.save_section(f)


if __name__ == "__main__":
    main()
