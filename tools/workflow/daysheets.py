"""STYLE: trial A's full comparison (work/proposals/workflow-efficiency.md, section 4): one sheet a day, for a job that
compares each entry a set of merged patches added with every entry of its day, by hand, as C7 asks. Reads only.

    python3 tools/workflow/daysheets.py OUTDIR PATCH...

1. The new entries are the `add` ops of the patches (inbox/merged/*.yaml), each marked with its patch's list number
   (the digit after the last hyphen of the file name: frus-1961-02-4 is list 4). An entry since folded into another
   (`./bib combine`) is no longer in the tree and is left out.
2. A day is an entry's `date` as stored: '1961-02-08', or '1961-02' for an entry dated by month, or '1961' by year.
   A sheet is written for each day that holds a new entry: OUTDIR/<day>.txt, every calendar entry of that day in the
   tree, new ones first, then the rest in list order; and OUTDIR/index.tsv, the days with their counts.
3. A line of a sheet: a marker ("NEW 4" for a new entry of list 4, "old" for the rest), the id, the thread with any
   `also:` threads after "+", the `when`, and the whole `c`, on one line.
"""
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import store  # noqa: E402


def new_ids(paths):
    """{id: list number} for each entry the patches add."""
    out = {}
    for path in paths:
        m = re.search(r"-(\d+)\.yaml$", path)
        n = m.group(1) if m else "?"
        with open(path, encoding="utf-8") as f:
            patch = yaml.safe_load(f) or {}
        for op in patch.get("ops") or []:
            if isinstance(op, dict) and "add" in op:
                body = op["add"] or {}
                e = body.get("entry", body)
                if e.get("id"):
                    out[e["id"]] = n
    return out


def line(e, mark):
    th = str(e.get("thread") or "")
    also = e.get("also") or []
    if also:
        th += "+" + ",".join(str(a) for a in also)
    c = " ".join(str(e.get("c") or "").split())
    return f"{mark}\t{e['id']}\t{th}\t{e.get('when', '')}\t{c}"


def sheets(entries, new):
    """{day: [line, ...]} for each day holding a new entry; `entries` in list order."""
    by_day = {}
    for e in entries:
        if "date" in e:
            by_day.setdefault(str(e["date"]), []).append(e)
    out = {}
    for day, es in by_day.items():
        fresh = [e for e in es if e["id"] in new]
        if not fresh:
            continue
        rest = [e for e in es if e["id"] not in new]
        out[day] = [line(e, f"NEW {new[e['id']]}") for e in fresh] + [line(e, "old") for e in rest]
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    outdir, paths = argv[0], argv[1:]
    new = new_ids(paths)
    cal = store.Series().lists["cal"]
    out = sheets([e for _, e in cal.entries()], new)
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "index.tsv"), "w", encoding="utf-8") as idx:
        idx.write("day\tnew\tall\n")
        for day in sorted(out):
            lines = out[day]
            with open(os.path.join(outdir, f"{day}.txt"), "w", encoding="utf-8") as f:
                f.write("\n".join(lines) + "\n")
            idx.write(f"{day}\t{sum(1 for x in lines if x.startswith('NEW'))}\t{len(lines)}\n")
    print(f"{len(out)} days, {sum(len(v) for v in out.values())} lines, {len(new)} new ids")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
