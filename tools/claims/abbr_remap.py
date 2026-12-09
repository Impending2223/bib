"""A title before a name no longer ends a unit: the parts a cut split there joined, and every row, ruling and variant
that named either part remapped to the joined part (queue item 5, "Mrs." and "Col." with a remap; owner-rulings 92).

    python3 -I tools/claims/abbr_remap.py            dry run: what would change, the counts
    python3 -I tools/claims/abbr_remap.py --write    the changes written in lists/cal

The unit splitter (claims.py, STYLE 1; notemerge.ABBR) ended a sentence at "Mrs. " and "Col. " and the other titles
of a person (notemerge.TITLES), so "Johnson to Mrs. Kennedy." was two units, and a reader's cut could stand between
them. notemerge.TITLES now keeps them whole. This script mends what the old split left stored in the entries.

STYLE
 1. A cut whose words end in a title ("... with Mrs.{1} Johnson ...") no longer follows a unit's end (cuts.py, STYLE
    1-2). It is taken out, and its part is joined to the part after it: the later cut, and its number, stay. Every
    row of the map, `vis:` ruling and variant that named the earlier number names the later one (cuts.rename): the
    sources of both halves now stand for the whole sentence, which is what they were read for. The earlier number is
    not used again (cuts.py, STYLE 3): where it is the highest the entry has used, `cut_from` records it as the
    joined part's (`{later: earlier}`), so next_id passes it and the old number still resolves to its words.
 2. A row, ruling or variant that names units by letter counts them on the line as the splitter cuts it: under the
    old split a letter after the joined place named a later unit than now. Each such letter is moved to the unit
    that now holds that old unit's words (the old units, split as before, matched to the new by joining).
 3. `c`'s words do not change, nor the map's hash (`src.c`, the hash of the plain line). Nothing is written where an
    entry cannot be mended by rule (a cut_from already on the joined number; an old unit not found in the new ones):
    it is listed for a reader.
"""
import collections
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bib import claims, cuts, notemerge, store  # noqa: E402

TITLE_END = re.compile(r"\b(?:" + "|".join(notemerge.TITLES) + r")\.$")


class _OldAbbr:
    """The splitter's abbreviations before the titles were added."""
    def __init__(self, new):
        self.new = new

    def search(self, s):
        return None if TITLE_END.search(s + ".") else self.new.search(s)


def old_units(c):
    new = notemerge.ABBR
    notemerge.ABBR = _OldAbbr(new)
    try:
        return list(claims._units.__wrapped__(c or ""))
    finally:
        notemerge.ABBR = new


def unit_map(c):
    """old unit index -> new unit index, or None where the old units do not join into the new."""
    old, new = old_units(c), claims.units(c)
    out, j, acc = {}, 0, ""
    for i, u in enumerate(old):
        acc = (acc + " " + u).strip()
        out[i] = j
        if j >= len(new):
            return None
        if " ".join(acc.split()) == " ".join(new[j].split()):
            j, acc = j + 1, ""
    return out if j == len(new) and not acc else None


def spec_of(idx):
    """Indices -> 'A, C-E' (claims STYLE 2)."""
    idx, L, out, k = sorted(set(idx)), claims.LETTERS, [], 0
    while k < len(idx):
        m = k
        while m + 1 < len(idx) and idx[m + 1] == idx[m] + 1:
            m += 1
        out.append(L[idx[k]] if m == k else f"{L[idx[k]]}-{L[idx[m]]}")
        k = m + 1
    return ", ".join(out)


def remap_letters(e, umap):
    """STYLE 2: the entry's letters moved; the changes as (what, old, new)."""
    L, changes = claims.LETTERS, []

    def move(letters):
        return {umap[L.index(x)] for x in letters}

    src = e.get("src")
    if isinstance(src, dict):
        rows = []
        for r in src.get("rows") or []:
            p = claims.parse_row(r)
            if p and cuts.LETTER_SPEC.match(p[4]):
                key = r.rpartition(": ")[0]
                got = claims.parse_units(p[4], len(umap))
                nr = f"{key}: {spec_of(move(got))}"
                if nr != r:
                    changes.append(("row", r, nr))
                r = nr
            if r not in rows:
                rows.append(r)
        src["rows"] = rows
    tags = []
    for t in e.get("tags") or []:
        m = cuts.RULE_AT.match(str(t))
        if m and not m.group(2)[:1].isdigit():
            got = set()
            for part in m.group(2).split("."):
                a, _, b = part.partition("-")
                got |= set(L[L.index(a):L.index(b or a) + 1])
            nt = f"{m.group(1)}@{spec_of(move(got)).replace(', ', '.')}"
            if nt != t:
                changes.append(("rule", t, nt))
            t = nt
        tags.append(t)
    if e.get("tags"):
        e["tags"] = tags
    for v in e.get("variants") or []:
        if isinstance(v, dict) and re.fullmatch(r"[A-Z]{1,2}", str(v.get("unit") or "")):
            nu = L[umap[L.index(v["unit"])]]
            if nu != v["unit"]:
                changes.append(("variant", v["unit"], nu))
                v["unit"] = nu
    return changes


def join_cuts(e):
    """STYLE 1: (changes, problem). Each cut after a title taken out, its number renamed to the next cut's."""
    c, cs = e.get("c") or "", sorted(e.get("cuts") or [], key=lambda x: x[0])
    bad = [k for k, (p, _) in enumerate(cs[:-1]) if TITLE_END.search(c[:p])]
    if not bad:
        return [], None
    changes = []
    for k in reversed(bad):                      # from the end, so a run of joins ends on the last cut's number
        p, num = cs[k]
        nxt = str(cs[k + 1][1])
        cf = {str(a): str(b) for a, b in (e.get("cut_from") or {}).items()}
        if nxt in cf or str(num) in cf or str(num) in cf.values():
            return [], f"cut_from names part {num} or {nxt}"
        del cs[k]
        e["cuts"] = [list(x) for x in cs]
        cuts.rename(e, str(num), [nxt])
        used = [int(n) for _, n in cs] + [int(x) for kv in cf.items() for x in kv]
        if int(num) > max(used, default=0):
            cf[nxt] = str(num)
            e["cut_from"] = cf
        changes.append(("cut", f"{num} after {c[max(0, p - 30):p]!r}", f"joined to {nxt}"))
    prob = cuts.problems(c, e["cuts"])
    return changes, ("; ".join(prob) if prob else None)


def main():
    write = "--write" in sys.argv
    series = store.Series(ROOT)
    counts, touched, report = collections.Counter(), set(), []
    for sec, e in claims.calendar(series):
        c = e.get("c") or ""
        if not isinstance(c, str):
            continue
        old = old_units(c)
        if len(old) == len(claims.units(c)):
            continue
        counts["entries whose units join"] += 1
        counts["units joined"] += len(old) - len(claims.units(c))
        changes, problem = [], None
        if cuts.stored_letters(e):
            umap = unit_map(c)
            if umap is None:
                problem = "the old units do not join into the new"
            else:
                changes += remap_letters(e, umap)
        if not problem:
            ch, problem = join_cuts(e)
            changes += ch
        if problem:
            counts["left for a reader"] += 1
            report.append((e["id"], "LEFT", problem))
            continue
        if changes:
            counts["entries changed"] += 1
            for what, a, b in changes:
                counts[what] += 1
                report.append((e["id"], what, f"{a} -> {b}"))
            touched.add(sec)
    for r in report:
        print("\t".join(r))
    print("; ".join(f"{k}: {v}" for k, v in counts.items()))
    if write:
        for sec in touched:
            series.save_section(sec)
        print(f"written: {len(touched)} files")
    else:
        print("dry run: nothing written (--write to write)")


if __name__ == "__main__":
    main()
