"""File entries under newer threads from sorters' lists (the filings of Dec. 22 and 23, 2026).

    python3 tools/threads/file_sorted.py [--dry-run] [--holders=THREAD,...] OUT.tsv ...      rows: id, thread, P or A (tabs, no header)

STYLE (keep it):
 1. P asks that the thread become the entry's first; A that it join `also:`. A P is taken only where the entry's present
    thread is a wider holder (HOLDERS) or an ancestor of the new thread; else it is taken as an A: a specific thread
    keeps its entry. `--holders=` adds holders for one run, where a new thread was cut from them (Puerto Rico from
    intelligence and students, Dec. 23).
 2. Where the present thread is the new threads' own ancestor and the rows give only A's, the one the line names first
    (the opening letters of the thread's name) becomes the first thread: a region's thread holds only what no
    country's does.
 3. The old first thread goes to the head of `also:`, unless it is an ancestor of a thread the entry now has. An ancestor
    is never beside its descendant. Nothing else of the entry changes; no id changes.
 4. A row whose entry is gone is reported and passed over; an unknown thread stops the run.
"""
import collections
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

HOLDERS = {"africa", "africa-algeria-morocco", "latin-america", "south-asia", "middle-east", "foreign-aid",
           "europe-and-the-alliance", "soviet-union", "comecon", "berlin-and-vienna", "indonesia",
           "china"}


def ancestors(t, parent):
    out = []
    while parent.get(t) and parent[t] not in out:
        t = parent[t]
        out.append(t)
    return out


def filed(thread, also, rows, parent):
    """(thread, also) after the rows [(new thread, 'P' or 'A')]."""
    rows = [(k, v) for k, v in rows if k != thread and k not in also]
    first = next((k for k, v in rows if v == "P" and (thread in HOLDERS or thread in ancestors(k, parent))), None)
    if not first:
        first = next((k for k, _ in rows if thread in ancestors(k, parent)), None)
    new = [k for k, _ in rows if k != first]
    out = ([thread] if first else []) + list(also) + new
    thread = first or thread
    up = {a for t in [thread] + out for a in ancestors(t, parent)}
    down = set(ancestors(thread, parent))
    return thread, [t for i, t in enumerate(out) if t != thread and t not in out[:i] and t not in down
                    and not (t in up and t in {a for k, _ in rows for a in ancestors(k, parent)})]


def main(files, dry):
    from bib import store
    series = store.Series()
    cal = [(s, e) for s, e in series.lists["cal"].entries()]
    parent = {e["id"][11:]: e.get("parent") for _, e in cal if e["id"].startswith("cal.thread.")}
    name = {e["id"][11:]: (e.get("s") or "")[:5] for _, e in cal if e["id"].startswith("cal.thread.")}
    rows = collections.defaultdict(list)
    for f in files:
        for line in open(f, encoding="utf-8"):
            i, k, v = line.rstrip("\n").split("\t")
            if k not in parent:
                sys.exit(f"{f}: no thread {k}")
            if (k, v) not in rows[i]:
                rows[i].append((k, v))
    touched, n, moves = {}, collections.Counter(), collections.Counter()
    for sec, e in cal:
        if e["id"] not in rows:
            continue
        at = lambda r: (e.get("c") or "").find(name[r[0]]) % (1 << 30)
        t, a = filed(e.get("thread"), e.get("also") or [], sorted(rows.pop(e["id"]), key=at), parent)
        if (t, a) == (e.get("thread"), e.get("also") or []):
            continue
        n["first" if t != e.get("thread") else "also"] += 1
        if t != e.get("thread"):
            moves[e.get("thread"), t] += 1
        if dry:
            print(e["id"], "|", e.get("thread"), ",".join(e.get("also") or []), "->", t, ",".join(a))
        e["thread"] = t
        if a:
            e["also"] = a
        else:
            e.pop("also", None)
        touched[id(sec)] = sec
    if not dry:
        for sec in touched.values():
            series.save_section(sec)
    print(dict(n), "| gone:", len(rows), list(rows)[:12])


if __name__ == "__main__":
    HOLDERS |= {t for a in sys.argv if a.startswith("--holders=") for t in a[10:].split(",")}
    main([a for a in sys.argv[1:] if not a.startswith("--")], "--dry-run" in sys.argv)
