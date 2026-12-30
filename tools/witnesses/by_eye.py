"""The witnesses a reader tied to entries, written into their claim maps (after tools/witnesses/join_notes.py, for the
notes a script cannot settle).

    python3 -I tools/witnesses/by_eye.py LIST.tsv [--write]

STYLE
 1. A row: the entry's id, a tab, a row of the claim map ("via x.1960-06-16.finch-to-spindell: A, C"; "via w.x 12 n.3: all";
    "via w.sorensen-kennedy: A", a work's card alone, takes the page note the book's registry has); `none` rows, with
    why, are skipped.
 2. A witness the registry has not, or a letter the line has not, is printed and not written. A row the map has already is
    skipped, so a second run changes nothing. An entry with no stored map takes the mechanical one's rows first.
"""
import collections
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, ROOT)

from tools.bib import claims, footnotes, store  # noqa: E402


def main():
    a, n, bad = sys.argv[1:], collections.Counter(), []
    series = store.Series(ROOT)
    known, todo, touched = footnotes._load(series)[0], collections.defaultdict(list), {}
    for ln in open(a[0], encoding="utf-8"):
        r = ln.rstrip("\n").split("\t")
        if len(r) > 1 and r[1].startswith("via "):
            todo[r[0]].append(r[1])
        else:
            n["none"] += 1
    for sec, e in series.lists["cal"].entries():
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
            elif head in have:
                n["had"] += 1
            else:
                new.append(r)
                have.add(head)
        if new:
            n["entries"] += 1
            n["rows"] += len(new)
            e["src"] = dict(src or {"c": claims.chash(e["c"])}, rows=rows + new)
            touched[id(sec)] = sec
    if "--write" in a:
        for sec in touched.values():
            series.save_section(sec)
    print(dict(n), "not found:", list(todo)[:10], "refused:", *bad, sep="\n")


if __name__ == "__main__":
    main()
