"""Places a reader or the owner gave an entry, written as its hidden tags (tools/bib/about.py, STYLE 6).

    python3 -I tools/places/by_eye.py LIST.tsv [--dry-run]

STYLE
 1. A row: the entry's id, a tab, then marks apart by spaces: `+place:KEY` or `+polity:CODE`, a place it concerns (a `!`
    after it: only addressed); `-place:KEY` or `-polity:CODE`, one it does not. Lines beginning with # are notes, and a
    third column is a remark.
 2. A `+` place the line names has its `a:` tag, or takes it; else it takes `i:`. A `-` place loses its `a:` and `i:`
    tags and takes `x:`, so that no run of about.py puts it back. A second run changes nothing.
 3. The lists are kept in notes/places/, one a review.
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))

from tools.bib import about, places, store, vis  # noqa: E402


def rows(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip() and not line.startswith("#"):
                c = line.rstrip("\n").split("\t")
                yield c[0].strip(), [m.rstrip("!") for m in (c[1] if len(c) > 1 else "").split()]


def mark(e, marks, names):
    """STYLE 2: True where the entry's tags changed."""
    old = [str(g) for g in e.get("tags") or []]
    new, text = list(old), about._text(e.get("c"))
    for m in marks:
        sign, what = m[0], m[1:]
        if sign == "-":
            new = [g for g in new if g not in ("a:" + what, "i:" + what)]
            put = "x:" + what
        else:
            new = [g for g in new if g != "x:" + what]
            put = "a:" + what if any(n in text for n in names.get("a:" + what, ())) else "i:" + what
            if "a:" + what in new or "i:" + what in new:
                continue
        if put not in new:
            new.append(put)
    if new != old:
        e["tags"] = new
    return new != old


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("list")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    series = store.Series(store.ROOT)
    todo, names, bad = {}, {}, 0
    for i, marks in rows(a.list):
        todo.setdefault(i, []).extend(marks)
    for n, (ns, k) in about.Index(series, people=[], common=[]).of.items():
        names.setdefault(ns + k, []).append(n)
    for i, marks in todo.items():
        for m in marks:
            ns, _, k = m[1:].partition(":")
            if m[0] not in "+-" or ns not in ("place", "polity") or (ns == "place" and places.get(k) is None) \
                    or (ns == "polity" and k not in vis.polities()["polities"]):
                print(f"{i}: {m}: no such place")
                bad += 1
    if bad:
        return 1
    n, secs = 0, {}
    for sec, e in series.lists["cal"].entries():
        if e["id"] in todo:
            if mark(e, todo.pop(e["id"]), names):
                n += 1
                secs[id(sec)] = sec
    for i in todo:
        print(f"{i}: no such entry")
    if not a.dry_run:
        for sec in secs.values():
            series.save_section(sec)
    print(f"{n} entries changed in {len(secs)} files" + (" (dry run)" if a.dry_run else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
