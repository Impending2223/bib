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
 4. Numbered parts (`cuts`) both sides gave to one line, where the line itself is not open: one side numbered the old
    line's parts, the other took the old line as one part and put new words after it. The first side's parts stand, each
    new part takes the next number, and the second side's rows follow (join_cuts). Any other case is left. An open line
    whose cuts do not fit it cannot be saved, and stops the run: settle the lines first (tools/settle_lines.py).
 5. An entry is printed with what was done; the words added at one place by both sides are printed whole, for reading
    (two cites of one document, or one fact told twice, are mended by hand).
"""
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


ABBREV = r"(?:Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec|[Nn]os?|[Dd]ocs?|[Vv]ols?|pts?|pp?|n|ch|ed|Rept|Res|Rec|Cong|Pub|St|Mr|Mrs|Dr|Jr|[A-Z])"


def words(s):
    """The words, a closing stop, comma or semicolon apart; an abbreviation keeps its stop ("Sept. 2" cut at the stop let
    a cite be put into the middle of a date)."""
    return re.findall(rf"\s*(?<![^\s])\(?{ABBREV}\.(?=\s)|\s*\S+?(?=[.;,]?(?:\s|$))|[.;,]", s or "")


def edits(base, new):
    """[(i, j, words)]: base[i:j] becomes these words."""
    sm = difflib.SequenceMatcher(None, base, new, autojunk=False)
    return [(i, j, new[a:b]) for tag, i, j, a, b in sm.get_opcodes() if tag != "equal"]


def one_piece(base, new):
    """(place, words) where the new text is the base with one piece put in, else None."""
    k = len(os.path.commonprefix([base, new]))
    n = len(new) - len(base)
    while k and n > 0 and new[k + n:] != base[k:] and new[:k] == base[:k]:
        k -= 1
        if new[k + n:] == base[k:]:
            break
        if len(base) - k > len(os.path.commonprefix([base[::-1], new[::-1]])):
            return None
    if n <= 0 or base[:k] + new[k:k + n] + base[k:] != new:
        return None
    j = k                                       # the same piece one letter back, to the space it begins with, so that two
    while j and not new[j].isspace() and new[j - 1] == new[j + n - 1]:    # pieces put in at one place have one place
        j -= 1
    k = j if new[j].isspace() else k
    return k, new[k:k + n]


def merge_text(base, ours, theirs):
    """(text, additions at one place), or (None, why)."""
    x, y = one_piece(base, ours), one_piece(base, theirs)
    if x and y and x != y:                               # each side put in one piece: both stand whole, never word by word
        (i, a), (j, b) = x, y
        if i <= j:
            return base[:i] + a + base[i:j] + b + base[j:], [(a.strip(), b.strip())] if i == j else []
        return base[:j] + b + base[j:i] + a + base[i:], []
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


def join_cuts(line, base_src, ours, theirs):
    """STYLE 4. ours, theirs: (cuts, src). (cuts, src) joined, or None."""
    whole = [x for x in (ours, theirs) if x[0] and x[0][-1][0] == len(line)]
    if len(whole) != 1 or not ours[0] or not theirs[0]:
        return None
    long, short = whole[0], theirs if whole[0] is ours else ours
    end = short[0][-1][0]
    old = [n for at, n in long[0] if at <= end]
    if len(old) != 1 or end not in [at for at, _ in long[0]] or not isinstance(long[1], dict) or not isinstance(short[1], dict):
        return None
    cuts, to = [list(x) for x in short[0]], {old[0]: [n for _, n in short[0]]}
    for at, n in long[0]:
        if at > end:
            new = str(max(int(m) for _, m in cuts) + 1)
            cuts.append([at, new])
            to[n] = [new]
    rows, had = list(short[1].get("rows") or []), (base_src or {}).get("rows") or []
    for r in long[1].get("rows") or []:
        k, spec = r.rsplit(": ", 1)
        if r in had or r in rows:
            continue
        if any(x.rsplit(": ", 1)[0] == k for x in rows):
            if set(spec.split(", ")) <= set(old):                    # the old line's own source: the other side's row stands
                continue
            return None
        if spec not in ("?", "all") and not all(x in to for x in spec.split(", ")):
            return None
        rows.append(f"{k}: {spec if spec in ('?', 'all') else ', '.join(y for x in spec.split(', ') for y in to[x])}")
    return cuts, {"c": long[1].get("c"), "rows": rows}


def main(dry):
    from bib import merge, store
    series = store.Series()
    left, secs = 0, {}
    for lst in series.lists.values():
        for sec, e in list(lst.entries()):
            if not e.get("conflict"):
                continue
            eid, new, keep, joined = e["id"], dict(e), [], False
            by = {c.get("field"): c for c in e["conflict"]}
            if "cuts" in by and "src" in by and "c" not in by:
                j = join_cuts(e["c"], by["src"].get("base"), *((by["cuts"][k], by["src"][k]) for k in ("ours", "theirs")))
                if j:
                    e["conflict"] = [c for c in e["conflict"] if c.get("field") not in ("cuts", "src", "cut_from")]
                    new.update(cuts=j[0], src=j[1])
                    if "cut_from" in by:                     # that of the side whose numbers stand (cuts.py, STYLE 4)
                        k = next(k for k in ("ours", "theirs") if j[0][:len(by["cuts"][k])] == [list(x) for x in by["cuts"][k]])
                        new.pop("cut_from", None)
                        if by["cut_from"].get(k):
                            new["cut_from"] = by["cut_from"][k]
                    new["conflict"] = e["conflict"]
                    print(f"settled: {eid}, its numbered parts")
                    joined = True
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
            if len(keep) == len(e["conflict"]) and not joined:
                continue
            new["conflict"] = keep
            if not keep:
                del new["conflict"]
            if not dry:
                merge._replace(sec, e, store.normalize_entry(new))
                secs[sec.lst.key + sec.file] = sec
            print(f"settled: {eid}, {len(e['conflict']) - len(keep)} of {len(e['conflict'])}")
    for sec in secs.values():                                              # each section written once, when all is settled
        series.save_section(sec)
    print(f"{left} left")


if __name__ == "__main__":
    main("--dry-run" in sys.argv)
