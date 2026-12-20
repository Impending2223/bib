"""Turkey takes the old Turkish thread's entries; the 1960 coup keeps the coup's months (the review of Dec. 17, 2026,
of commit 2a9ad0fd; the owner, Dec. 16, rules/owner-words/2026-12.md, "# threads": "create a 'Turkey' thread, which
takes all of the current 'Turkish coup' entries"; his answer, Threads 1 of 8, "Turkey: 1960 coup", given on the
premise that the coup's entries were dated Jan.-June 1960). tools/threads/rebuild.py renamed every entry of the old
thread into the coup's subthread, and left Turkey with none: 146 primary and 17 `also:`, from Jan. 1960 to Nov. 1961,
the 1961 elections, İnönü's government, the Soviet note on the missiles, labor law, the steel mill.

    python3 -I tools/threads/turkey_parent.py --dry-run     each entry that would move
    python3 -I tools/threads/turkey_parent.py               the files rewritten

STYLE
 1. An entry filed under `turkey-1960-coup`, or with it in `also:`, dated outside April-June 1960 (COUP), takes
    `turkey` in its place. The coup's months stay with the coup; the filing pass (notes/leftovers/
    threads-to-file-2026-12-16.tsv, "Turkey, or the coup?") may still move an entry of its aftermath (the trials of
    Yassıada) back to the coup, or one of April-June 1960 that is not the coup up to Turkey.
 2. A thread never sits beside its parent: where `turkey` is then both the thread and in `also:`, or twice in `also:`,
    it is kept once.
 3. The second list's rows for the entries moved say so: their `thread` column the new thread, the `why` column
    "filed under Turkey (Dec. 17); the coup's aftermath?". No id changes; a second run changes nothing.
"""
import argparse
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..")))

OLD, NEW = "turkey-1960-coup", "turkey"
COUP = ("1960-04", "1960-05", "1960-06")
TSV = os.path.join("notes", "leftovers", "threads-to-file-2026-12-16.tsv")


def refile(e):
    """The entry's (thread, also) after STYLE 1-2, or None where nothing moves."""
    d = str(e.get("date") or "")
    if d.startswith(COUP):
        return None
    th, also = e.get("thread"), list(e.get("also") or [])
    if th != OLD and OLD not in also:
        return None
    th = NEW if th == OLD else th
    out = []
    for a in also:
        a = NEW if a == OLD else a
        if a != th and a not in out:
            out.append(a)
    return th, out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    from bib import store
    series = store.Series(store.ROOT)
    lst = series.lists["cal"]
    moved, secs = {}, {}
    for sec in lst.walk():
        for e in sec.entries or []:
            r = refile(e)
            if r is None:
                continue
            th, also = r
            moved[e["id"]] = th
            print(f"{e['id']}: {e.get('thread')} {e.get('also') or ''} -> {th} {also or ''}")
            e["thread"] = th
            if also:
                e["also"] = also
            else:
                e.pop("also", None)
            secs[id(sec)] = sec
    print(f"entries moved: {len(moved)} in {len(secs)} files" + (" (dry run)" if a.dry_run else ""))
    if a.dry_run:
        return 0
    for sec in secs.values():
        series.save_section(sec)
    path = os.path.join(store.ROOT, TSV)
    if os.path.exists(path):
        with open(path, encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f, delimiter="\t"))
        n = 0
        for r in rows[1:]:
            if r and r[0] in moved and r[1] == OLD:
                r[1] = moved[r[0]]
                r[4] = "filed under Turkey (Dec. 17); the coup's aftermath?"
                n += 1
        with open(path, "w", encoding="utf-8", newline="") as f:
            csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)
        print(f"{TSV}: {n} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
