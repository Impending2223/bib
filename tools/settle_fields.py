"""The open fields a join of branches leaves (`./bib conflicts`), settled where the two sides only added.

    python3 tools/settle_fields.py [--dry-run]      after settle_merge.py; what it leaves is settled by hand

STYLE (keep it):
 1. A note (`n`): each side is compared with the base word by word. Changes at different places are all taken; two
    additions at one place stand, ours first, the same words once. A stop, comma or semicolon ending a word is a word of
    its own, so that "270." made "270; [[x]], 3." by both sides is two additions. Where both sides changed the same words
    differently, the field is left.
 2. The claim map (`src`): the rows of both sides, less those a side dropped, ours first; the line's hash (`c`) from the
    side that changed it. Left where both changed it, or where the line or its cuts are open: a part number both sides
    gave may name two parts (cal.1960-01-19.defense: theirs renumbered by hand).
 3. A line (`c`) both sides changed is always left: which words stand is a judgment. So is any other field.
 4. An entry is printed with what was done; the words added at one place by both sides are printed whole, for reading
    (two cites of one document, or one fact told twice, are mended by hand).
"""
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def words(s):
    return re.findall(r"\s*\S+?(?=[.;,]?(?:\s|$))|[.;,]", s or "")


def edits(base, new):
    """[(i, j, words)]: base[i:j] becomes these words."""
    sm = difflib.SequenceMatcher(None, base, new, autojunk=False)
    return [(i, j, new[a:b]) for tag, i, j, a, b in sm.get_opcodes() if tag != "equal"]


def merge_text(base, ours, theirs):
    """(text, additions at one place), or (None, why)."""
    b = words(base)
    o, t = edits(b, words(ours)), edits(b, words(theirs))
    out, both, pos = [], [], 0
    todo = sorted([(i, j, 0, w) for i, j, w in o] + [(i, j, 1, w) for i, j, w in t], key=lambda x: (x[0], x[2], x[1]))
    k = 0
    while k < len(todo):
        i, j, side, w = todo[k]
        n = todo[k + 1] if k + 1 < len(todo) else None
        if n and n[2] != side and (n[0] < j or (n[0] == i)):
            if (n[0], n[1], n[3]) == (i, j, w):                       # the same change on both sides
                pass
            elif i == j == n[0] == n[1]:                              # two additions at one place
                both.append(("".join(w).strip(), "".join(n[3]).strip()))
                w = w + n[3]
            else:
                return None, "both sides changed: " + "".join(b[i:max(j, n[1])]).strip()[:80]
            k += 1
        out += b[pos:i] + w
        pos = j
        k += 1
        if k < len(todo) and todo[k][0] < pos:
            return None, "changes that overlap"
    return "".join(out + b[pos:]).strip(), both


def merge_src(base, ours, theirs):
    base = base or {}
    if not isinstance(ours, dict) or not isinstance(theirs, dict):
        return None
    bc, oc, tc = base.get("c"), ours.get("c"), theirs.get("c")
    if oc != tc and bc not in (oc, tc):
        return None
    br, o, t = base.get("rows") or [], ours.get("rows") or [], theirs.get("rows") or []
    gone = {r for r in br if r not in o or r not in t}
    key = [r.rsplit(": ", 1)[0] for r in o if r not in gone]
    new = [r for r in t if r not in gone and r not in o]
    if any(r.rsplit(": ", 1)[0] in key for r in new):                  # one source, two readings of what it holds
        return None
    return {**ours, "c": tc if oc == bc else oc, "rows": [r for r in o if r not in gone] + new}


def main(dry):
    from bib import merge, store
    series = store.Series()
    left = 0
    for lst in series.lists.values():
        for sec, e in list(lst.entries()):
            if not e.get("conflict"):
                continue
            eid, new, keep = e["id"], dict(e), []
            openline = any(c.get("field") in ("c", "cuts", "cut_from") for c in e["conflict"])
            for c in e["conflict"]:
                f, got = c.get("field"), None
                if f == "n" and c.get("base"):
                    got, why = merge_text(c["base"], c["ours"], c["theirs"])
                    if got is None:
                        print(f"left: {eid} n: {why}")
                    else:
                        for a, b in why:
                            print(f"{eid}: at one place\n    ours   {a}\n    theirs {b}")
                elif f == "src" and not openline:
                    got = merge_src(c.get("base"), c["ours"], c["theirs"])
                    if got is None:
                        print(f"left: {eid} src")
                else:
                    print(f"left: {eid} {f or c.get('kind')}")
                if got is None:
                    keep.append(c)
                else:
                    new[f] = got
            left += len(keep)
            if len(keep) == len(e["conflict"]):
                continue
            new["conflict"] = keep
            if not keep:
                del new["conflict"]
            if not dry:
                merge._replace(sec, e, store.normalize_entry(new))
                series.save_section(sec)
            print(f"settled: {eid}, {len(e['conflict']) - len(keep)} of {len(e['conflict'])}")
    print(f"{left} left")


if __name__ == "__main__":
    main("--dry-run" in sys.argv)
