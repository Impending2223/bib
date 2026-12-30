"""python3 tools/claims/live_cuts.py [MEANT.yaml] [--write]

The entries whose `cut_from` says a part was cut from a number that still stands in the line (tools/bib/cuts.py, STYLE
4): each row, ruling and variant put on the words it was written for, and the false `cut_from` lines taken out (Dec.
30, 2026: 53 entries, tools/claims/live_cuts_2026-12-30.yaml). Without --write it changes nothing. It prints, for every
row whose resolution changes, the words it covered before and covers now.

STYLE
1. With a number both in the line and in `cut_from`, a row that names it takes in the words of the parts said to be cut
   from it (cuts.units_of). Out of `cut_from`, it names the words of its own part alone. That is right for a row written
   while the number stood on those words: nothing is listed for it.
2. The merge that made the fault also widened rows. A row the other side had put on half a part was put on the whole
   part when the lines were joined. MEANT gives such a row its own words, by entry id and the row's name:
       {cal.1960-01-09.elections-1960: {'w.cq-weekly-report Apr. 22, 1960, 681': {words: [first words], from: evidence}}}
   `words` is the first words of each sentence or semicolon clause the row covers, the whole list, each found once in the
   line. `from` says where that is known: a commit whose entry had the row on those words, or the patch that wrote it.
3. A part that straddles a row's words is cut there (cuts.name), and what else named it names the pieces. The new
   numbers are above every number the entry has used, those of the false `cut_from` lines too.
4. No line's words change, and no row that is not in MEANT covers other words than its own numbers' (settle raises
   ValueError)."""
import copy
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from tools.bib import claims, cuts, store  # noqa: E402


def named(e, strict=False):
    """[(name, unit indices)] of what names the line's parts by number: rows, then rulings, then variants. `strict`: a
    number that stands in the line is its own part alone (STYLE 1)."""
    us = cuts.units_of(e)
    if strict:
        us.update({n: i for n, i in cuts.parts(e["c"], e.get("cuts") or []) if n is not None})
    out = []

    def add(name, spec):
        ids = [x for x in re.split(r"[., ]+", spec) if x not in ("date", "time")]
        if ids and all(x.isdigit() for x in ids):
            out.append((name, sorted({i for x in ids for i in us.get(x, [])})))
    for r in (e.get("src") or {}).get("rows") or []:
        name, _, spec = str(r).rpartition(": ")
        add(name, spec)
    for t in e.get("tags") or []:
        if str(t).startswith("vis:") and "@" in str(t):
            add(*str(t).rsplit("@", 1))
    for v in e.get("variants") or []:
        if isinstance(v, dict) and v.get("unit") is not None:
            add(f"variant {v.get('witness')}: {v.get('reads')}", str(v["unit"]))
    return out


def find(e, starts):
    """The unit indices whose first words are given."""
    us, out = claims.units(e["c"]), []
    for s in starts:
        hits = [i for i, u in enumerate(us) if u.startswith(s)]
        if len(hits) != 1:
            raise ValueError(f"{e['id']}: {len(hits)} clauses begin {s!r}")
        out += hits
    return sorted(out)


def settle(e, meant=None):
    """A copy of the entry with its false `cut_from` lines out and the rows of `meant` on their own words."""
    meant, new = meant or {}, copy.deepcopy(e)
    false = {k for k, _ in cuts.live_olds(e)}
    want = named(e, strict=True)
    rows = (new.get("src") or {}).get("rows") or []
    held = {}
    for name, m in meant.items():
        at = [i for i, r in enumerate(rows) if str(r).rpartition(": ")[0] == name]
        if len(at) != 1:
            raise ValueError(f"{e['id']}: {len(at)} rows named {name!r}")
        held[at[0]] = (name, find(e, m["words"]))
    for i in held:                                              # set aside, so that `name` renumbers the others only
        rows[i] = f"@{i}"
    for _, idx in held.values():
        for a in [k for k in idx if k - 1 not in idx]:          # each run of clauses that stand together
            b = a
            while b + 1 in idx:
                b += 1
            new, _ = cuts.name(new, a, b)
    ps = cuts.parts(new["c"], new["cuts"])
    if held:
        new["src"]["rows"] = [
            r if not str(r).startswith("@") else
            "{}: {}".format(held[int(r[1:])][0], ", ".join(n for n, us in ps if set(us) <= set(held[int(r[1:])][1])))
            for r in new["src"]["rows"]]
    left = {k: v for k, v in (new.get("cut_from") or {}).items() if str(k) not in false}
    new.pop("cut_from", None)
    if left:
        new["cut_from"] = left
    on = dict(held.values())
    if new["c"] != e["c"] or named(new) != [(n, on.get(n, us)) for n, us in want] or cuts.live_olds(new) \
            or cuts.problems(new["c"], new["cuts"]):
        raise ValueError(f"{e['id']}: a row would not keep its words")
    return new


def main(argv):
    files = [a for a in argv if not a.startswith("--")]
    meant = store.load_yaml(files[0]) if files else {}
    series, touched, n, moved = store.Series(ROOT), {}, 0, 0
    for sec, e in claims.calendar(series):
        if not cuts.live_olds(e):
            continue
        new, n = settle(e, meant.pop(e["id"], None)), n + 1
        us, was, now = claims.units(e["c"]), named(e), named(new)
        print(f"## {e['id']}: cut_from {e['cut_from']} -> {new.get('cut_from')}")
        for (name, a), (_, b) in zip(was, now):
            if a != b:
                moved += 1
                print(f"  {name}\n    before " + " | ".join(us[i] for i in a) + "\n    now    " + " | ".join(us[i] for i in b))
        sec.entries[next(i for i, x in enumerate(sec.entries) if x is e)] = store.normalize_entry(new)
        touched[id(sec)] = sec
    print(f"{n} entries, {moved} rows on other words" + "".join(f"\nnot met: {i}" for i in meant))
    if "--write" in argv:
        for sec in touched.values():
            series.save_section(sec)


if __name__ == "__main__":
    main(sys.argv[1:])
