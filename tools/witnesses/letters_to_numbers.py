"""python3 tools/witnesses/letters_to_numbers.py [--write] [--stale FILE]

Source rows given in letters on an entry whose line has numbered parts, put on numbers (Dec. 29, 2026).

join_notes.py and notes_left.py write a row's units as letters ("via w.gellman-... 61 n.2a: F, G"). On a line that has
numbered parts the two cannot stand together: add-words and `on:` refuse the entry ("its letters cannot be
converted"). Each lettered row is put on the parts that are its units, a part that straddles them cut there
(tools/bib/cuts.py, `name`), so that every source keeps the words it had. No line's words change. An entry whose map
is stale is left, and listed with --stale. Run it after join_notes.py. Without --write it only counts."""
import collections
import copy
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bib import claims, cuts, store  # noqa: E402

LETTERS = re.compile(r"[A-Z]{1,2}(, [A-Z]{1,2})*")


def lettered(row):
    return LETTERS.fullmatch(str(row).rpartition(": ")[2])


def supports(e):
    """[(row name, the unit indices it covers)], letters or numbers; "date" and "time" stand as they are."""
    ls, us = claims.letters(len(claims.units(e["c"]))), cuts.units_of(e)
    out = []
    for r in e["src"]["rows"]:
        key, _, spec = str(r).rpartition(": ")
        if lettered(r):
            out.append((key, sorted((ls.index(x) for x in spec.split(", ")), key=str)))
        elif claims.NUMBERED.match(spec):
            out.append((key, sorted({i for x in spec.split(", ") for i in us.get(x, [x])}, key=str)))
        else:
            out.append((key, spec))
    return out


def fix(e):
    want, new = supports(e), copy.deepcopy(e)
    held = [i for i, r in enumerate(e["src"]["rows"]) if lettered(r)]
    for i in held:                                              # set aside, so that `name` renumbers the others only
        new["src"]["rows"][i] = f"@{i}"
    for i in held:
        idx, runs = sorted(want[i][1]), []
        for k in idx:
            if runs and runs[-1][1] == k - 1:
                runs[-1][1] = k
            else:
                runs.append([k, k])
        for a, b in runs:
            new, _ = cuts.name(new, a, b)
    ps, rows = cuts.parts(new["c"], new["cuts"]), []
    for r in new["src"]["rows"]:
        if r.startswith("@"):
            key, idx = want[int(r[1:])]
            r = f"{key}: {', '.join(n for n, us in ps if set(us) <= set(idx))}"
        rows.append(r)
    new["src"]["rows"] = rows
    have = supports(new)
    if new["c"] != e["c"] or [x for x in want if x not in have]:
        raise ValueError("a source would lose its words")
    return new


def main():
    series, n, touched, stale = store.Series(ROOT), collections.Counter(), {}, []
    for sec, e in series.lists["cal"].entries():
        src = e.get("src")
        if not e.get("cuts") or not isinstance(src, dict) or not any(map(lettered, src.get("rows") or [])):
            continue
        if src.get("c") != claims.chash(e["c"]):
            n["stale"] += 1
            stale.append(e["id"])
            continue
        try:
            new = fix(e)
        except (ValueError, KeyError, IndexError) as x:
            n[f"left: {type(x).__name__} {x}"] += 1
            stale.append(e["id"])
            continue
        n["put on numbers"] += 1
        if "--write" in sys.argv:
            e.clear()
            e.update(new)
            touched[id(sec)] = sec
    for sec in touched.values():
        series.save_section(sec)
    if "--stale" in sys.argv:
        store.atomic_write(sys.argv[sys.argv.index("--stale") + 1], "\n".join(stale) + "\n")
    print(dict(n))


if __name__ == "__main__":
    main()
