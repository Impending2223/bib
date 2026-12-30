"""The witnesses a reader tied to entries, written into their claim maps (after tools/witnesses/join_notes.py, for the
notes a script cannot settle).

    python3 -I tools/witnesses/by_eye.py LIST.tsv --book w.CARD [--missing FILE] [--write]

STYLE
 1. A row: the entry's id, a tab, a row of the claim map ("via x.1960-06-16.finch-to-spindell: A, C"; "via w.x 12 n.3: all";
    "via w.sorensen-kennedy: A", a work's card alone, takes the page note the book's registry has); `none` rows, with
    why, are skipped. A work's card alone ("via w.sorensen-kennedy: A") goes behind "To check:", cited by the book at the
    page the entry cites, unless the entry cites the work already.
 2. A witness the registry has not, or a letter the line has not, is printed and not written. A row the map has already is
    skipped, so a second run changes nothing. An item of --missing (page, the item as printed, the
    entry's id: a source the registry lacks) goes behind "To check:" in its own words. An entry with no stored map takes the mechanical one's rows first.
 3. The list names a row's units in letters; the map is written on the numbers of the line's parts
    (letters_to_numbers.with_rows). Where that cannot be done (a stale map), the entry's rows are printed as refused.
"""
import collections
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, ROOT)

from tools.bib import addops, claims, footnotes, store  # noqa: E402
from tools.witnesses import letters_to_numbers  # noqa: E402


def main():
    a, n, bad = sys.argv[1:], collections.Counter(), []
    book = a[a.index("--book") + 1]
    series = store.Series(ROOT)
    known, todo, touched = footnotes._load(series)[0], collections.defaultdict(list), {}
    for ln in open(a[0], encoding="utf-8"):
        r = ln.rstrip("\n").split("\t")
        if len(r) > 1 and r[1].startswith("via "):
            todo[r[0]].append(r[1])
        else:
            n["none"] += 1
    lack = collections.defaultdict(list)
    for ln in open(a[a.index("--missing") + 1], encoding="utf-8") if "--missing" in a else []:
        r = ln.rstrip("\n").split("\t")
        if len(r) > 2 and r[2].startswith("cal."):
            lack[r[2]].append((r[0], r[1]))
    for sec, e in series.lists["cal"].entries():
        for pg, what in lack.pop(e["id"], []):
            was = e["n"]
            e["n"] = addops.to_check(e, {"add": [f"{what} (cited by [[{book}]], {pg})"]})[0]["n"]
            n["not in the registry"] += e["n"] != was
            touched[id(sec)] = sec
        if e["id"] not in todo:
            continue
        ls = claims.letters(len(claims.units(e["c"])))
        src = e.get("src") if isinstance(e.get("src"), dict) else None
        rows = [str(r) for r in (src or {}).get("rows") or []] or list((claims.mechanical(e) or {"rows": []})["rows"])
        have, new = {r.rsplit(":", 1)[0] for r in rows}, []
        for r in dict.fromkeys(todo.pop(e["id"])):
            head, spec = r.rsplit(": ", 1)
            units = [] if spec == "all" else re.split(r",\s*", spec)
            x = head[4:].split(" ")[0]
            if x.startswith("x.") and x not in known or any(u not in ls for u in units):
                bad.append(f"{e['id']}\t{r}")
            elif x.startswith("w.") and " n." not in head:
                n["a card alone"] += 1
                if any(k == "card" and c == x for _, k, c, *_ in claims.resolve(e)):
                    continue                                 # read, and cited already
                pg = next((str(p) for _, k, c, p, *_ in claims.resolve(e) if k == "card" and c == book and p), "")
                if pg:
                    e["n"] = addops.to_check(e, {"add": [f"[[{x}]] (cited by [[{book}]], {pg})"]})[0]["n"]
                    touched[id(sec)] = sec
            elif head in have:
                n["had"] += 1
            else:
                new.append(r)
                have.add(head)
        if new:
            try:
                done = letters_to_numbers.with_rows(e, new)
            except (ValueError, KeyError, IndexError) as x:
                bad += [f"{e['id']}\t{r}\t{x}" for r in new]
                continue
            n["entries"] += 1
            n["rows"] += len(new)
            e.clear()
            e.update(done)
            touched[id(sec)] = sec
    if "--write" in a:
        for sec in touched.values():
            series.save_section(sec)
    print(dict(n), "not found:", list(todo)[:10], "refused:", *bad, sep="\n")


if __name__ == "__main__":
    main()
