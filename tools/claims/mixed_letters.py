"""Rows by letter left in the map of an entry whose line has numbered parts, made rows by number.

    python3 tools/claims/mixed_letters.py [--write]

STYLE
 1. cuts.convert() makes an entry's letters numbers when its line is first cut; a map whose line had cuts already and that
    was then given rows by letter (40 entries, Jan. 1, 2027) it refuses, and with them every patch that names a part by its
    words. Each such row is taken out and put back by the words its letters stand for now, a run of units at a time
    (addops.src), so the line is cut where it must be.
 2. Nothing else may change: each unit has the same sources, rulings and variants after as before (cuts.state), or the entry
    is left and named. An entry whose map is stale is left.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import addops, claims, cuts, store  # noqa: E402


def mend(e):
    """(the entry with its rows by number, None), or (None, why not)."""
    rows = e["src"]["rows"]
    if e["src"].get("c") != claims.chash(e["c"]):
        return None, "the map is stale"
    named = cuts.stored_letters(e)
    if any(kind != "row" for kind, _, _ in named):
        return None, "a ruling or a variant by letter"
    us, by = claims.units(e["c"]), {i: spec for _, i, spec in named}
    new = dict(e, src=dict(e["src"], rows=[r for i, r in enumerate(rows) if i not in by]))
    for i, spec in by.items():
        at = sorted(claims.LETTERS.index(x) for x in claims.parse_units(spec, len(us)))
        if at[-1] >= len(us):
            return None, f"{rows[i]}: a letter the line does not have"
        while at:
            n = next((k for k in range(1, len(at)) if at[k] != at[k - 1] + 1), len(at))
            new, why = addops.src(new, {"id": e["id"], "row": rows[i].rpartition(": ")[0],
                                        "on": " ".join(us[k] for k in at[:n])})
            if why:
                return None, str(why)
            at = at[n:]
    return (new, None) if cuts.state(new) == cuts.state(e) else (None, "a unit's sources would differ")


def main():
    series, done, secs = store.Series(), 0, {}
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for sec, e in lst.entries():
            if "when" not in e or not e.get("cuts") or not isinstance(e.get("src"), dict) or not cuts.stored_letters(e):
                continue
            new, why = mend(e)
            print(e["id"], why or "")
            if new:
                done += 1
                e.clear()
                e.update(new)
                secs[id(sec)] = sec
    if "--write" in sys.argv:
        for sec in secs.values():
            series.save_section(sec)
    print(done, "entries")


if __name__ == "__main__":
    main()
