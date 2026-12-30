"""The lines of a join of branches that both sides added to (`./bib conflicts`), joined with their parts and claim maps.

    python3 tools/settle_lines.py [--choices FILE] [--dry-run]      before settle_fields.py, which settles the notes

STYLE (keep it):
 1. One side (ours, or theirs by `swap: true`) stands whole. After it come the other side's units (sentences, semicolon
    clauses) that neither the base nor the standing side has, in their order, each run of them a new numbered part.
 2. What the two sides both told is a judgment, made by a person and written in the choices (YAML), by entry id:
      edit: [[old words, new words], ...]      on the other side's new units, before they are joined
      drop: [[start of its unit, start of the standing unit that tells it], ...]   its sources go to that unit's part
      stand: [[old words, new words], ...]     on the standing side's line
      tells: {its part: standing part}     its part was only reworded by the standing side: its sources go there
      gone: [part numbers]     parts of the other side that the standing side moved to another entry: their rows go too
    Where one side moved parts of the line to entries of their own, that side stands (`swap`): the other's old parts must
    not come back. A row left with no part is printed ("ROW GONE"): see that the entry the part went to has the source.
    A base unit the other side reworded or left out stands as the standing side has it, and is printed ("reworded").
 3. A row of the other side's claim map follows its parts: to the standing parts that hold the same units, and to the new
    ones. One source on both sides: its parts are the two lists together.
 4. Only entries whose line or cuts are open; the note is left to settle_fields.py. An edit or a drop that finds nothing
    stops the run before anything is saved.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

FIELDS = ("c", "cuts", "src", "cut_from")


def units(c, cuts):
    """[(unit, its part's number or None)]"""
    from bib import cuts as k
    out, at, marks = [], 0, sorted((int(p), str(n)) for p, n in cuts or [])
    for end in k.unit_ends(c):
        out.append((c[at:end].strip(), next((n for p, n in marks if p >= end), None)))
        at = end
    return out


def join(e, ch):
    """(line, cuts, src, cut_from, messages)"""
    from bib import claims
    by = {x.get("field"): x for x in e["conflict"]}
    a, b = ("theirs", "ours") if ch.get("swap") else ("ours", "theirs")

    def side(f, k):
        return by[f].get(k) if f in by else e.get(f)
    ac, bc = side("c", a), side("c", b)
    if "c" not in by:                                      # the line itself was joined: each side's own ends at its last cut
        ends = {k: max(int(p) for p, _ in side("cuts", k)) for k in (a, b)}
        ac, bc = ac[:ends[a]], bc[:ends[b]]
    for old, new in ch.get("stand") or []:
        if old not in ac:
            raise SystemExit(f"{e['id']}: not in the standing line: {old}")
        i, d = ac.index(old), len(new) - len(old)
        ac = ac.replace(old, new, 1)
        if side("cuts", a):
            by.setdefault("cuts", {})[a] = [[p + d if p > i else p, n] for p, n in side("cuts", a)]
    A, B = units(ac, side("cuts", a)), units(bc, side("cuts", b))
    base = {u for u, _ in units(by["c"].get("base") or "", None)} if "c" in by else set()
    msgs = [f"reworded: {u[:110]}" for u in base if u not in [x for x, _ in B]]
    if any(n is None for _, n in A):
        A = [(u, "1") for u, _ in A]
    have, used, drops = dict(reversed(A)), [int(n) for _, n in A], {}
    cf = side("cut_from", a) or {}
    used += [int(x) for kv in cf.items() for x in kv]
    for start, to in ch.get("drop") or []:
        hit, tgt = [u for u, _ in B if u.startswith(start) and u not in have], [n for u, n in A if u.startswith(to)]
        if not hit or not tgt:
            raise SystemExit(f"{e['id']}: drop finds nothing: {start} -> {to}")
        drops[hit[0]] = tgt[0]
    line, cuts, to, run = "", [], {}, None
    for i, (u, n) in enumerate(A):
        line = f"{line} {u}".strip()
        if i + 1 == len(A) or A[i + 1][1] != n:
            cuts.append([len(line), n])
    edits = [list(x) + [False] for x in ch.get("edit") or []]
    for u, n in B:
        t = to.setdefault(n, [])
        if u in have or u in drops or u in base:
            m = have.get(u) or drops.get(u) or (n if n in [y for _, y in A] else None)      # a base unit reworded: its part's number
            if m and m not in t:
                t.append(m)
            run = None
            continue
        for x in edits:
            if x[0] in u:
                u, x[2] = u.replace(x[0], x[1], 1), True
        if not u.strip():
            continue
        if run != n or run is None and not cuts:
            used.append(max(used) + 1)
            cuts.append([0, str(used[-1])])
            t.append(str(used[-1]))
        elif cuts[-1][1] != str(used[-1]):
            raise SystemExit(f"{e['id']}: the parts cross")
        line = f"{line} {u.strip()}"
        cuts[-1][0], run = len(line), n if n is not None else ""
    if any(not x[2] for x in edits):
        raise SystemExit(f"{e['id']}: edit finds nothing: " + "; ".join(x[0] for x in edits if not x[2]))
    for x, y in (ch.get("tells") or {}).items():
        to[str(x)] = to.get(str(x), []) + [str(y)]
    to.update({str(x): [] for x in ch.get("gone") or []})
    every = {a: list(dict.fromkeys(n for _, n in A)), b: list(dict.fromkeys(m for v in to.values() for m in v))}
    rows, order = {}, []
    for k in (a, b):
        for r in (side("src", k) or {}).get("rows") or []:
            key, spec = r.rsplit(": ", 1)
            if key not in rows:
                order.append(key)
            got = rows.setdefault(key, [])
            for x in spec.split(", "):
                if x == "all":
                    new = every[k]
                elif x.isdigit() and k == b:
                    new = to[x] if x in to else every[b] if set(to) == {None} else None
                    if new is None:                        # a part since divided: its pieces, by `cut_from`
                        new = [m for y, w in (side("cut_from", b) or {}).items() if str(w) == x for m in to.get(str(y), [])] or None
                    if new is None:
                        raise SystemExit(f"{e['id']}: a row names a part the line has not: {r}")
                else:
                    new = [x]
                got += [y for y in new if y not in got]
    out = []
    for key in order:
        v = rows[key]
        if not v:                                              # its part was moved to another entry by the standing side
            msgs.append(f"ROW GONE: {key}")
            continue
        nums = sorted((x for x in v if x.isdigit()), key=int)
        rest = [x for x in v if not x.isdigit() and not (x == "?" and nums)]
        out.append(f"{key}: {', '.join(nums + rest)}")
    return line, cuts, {"c": claims.chash(line), "rows": out}, cf, msgs


def main(argv):
    import yaml
    from bib import cuts as k, merge, store
    ch = yaml.safe_load(open(argv[argv.index("--choices") + 1])) if "--choices" in argv else {}
    todo, secs, series = [], {}, store.Series()
    for lst in series.lists.values():
        for sec, e in lst.entries():
            if {"c", "cuts"} & {x.get("field") for x in e.get("conflict") or []}:
                line, cuts, src, cf, msgs = join(e, ch.get(e["id"]) or {})
                bad = k.problems(line, cuts)
                print(f"## {e['id']}\n{k.insert(line, cuts)}\n   " + "\n   ".join(src["rows"] + msgs + [f"BAD {x}" for x in bad]))
                if bad:
                    raise SystemExit(1)
                todo.append((sec, e, line, cuts, src, cf))
    for sec, e, line, cuts, src, cf in todo if "--dry-run" not in argv else []:
        new = {f: v for f, v in e.items() if f not in ("cut_from", "conflict")}
        k.set_line(new, line, cuts)
        new["src"] = src
        if cf:
            new["cut_from"] = cf
            k.drop_live(new)                                # a number of the line that stands was never cut (cuts.py, STYLE 4)
        keep = [x for x in e["conflict"] if x.get("field") not in FIELDS]
        if keep:
            new["conflict"] = keep
        merge._replace(sec, e, store.normalize_entry(new))
        secs[sec.lst.key + sec.file] = sec
    for sec in secs.values():                               # a section saves only when all its lines fit their cuts
        series.save_section(sec)
    print(len(todo), "lines")


if __name__ == "__main__":
    main(sys.argv[1:])
