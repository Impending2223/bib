"""Apply the audited pass by eye over the exempt place names (the queue's "Places"; notes/guide/places.md, A2).

    python3 -I tools/places/eye_apply.py [--dry-run] [FILE.tsv ...]    default: notes/places/eye-2026-12-17-*.tsv

STYLE
 1. Each row of an eye file (id, name, tag, decision, basis) whose decision is "yes" adds its `a:place:` or
    `a:polity:` tag to the calendar entry; "no" adds nothing. The audited file is the one read (a row the audit
    changed carries its change in the file itself).
 2. The tag goes after the entry's other tags, once; a tag already there is left. An id or a decision the script does
    not know is an error, and nothing is written.
 3. The tags stay on a later run of tools/places/about.py while the line still gives the name (its STYLE 5).
 4. A second run changes nothing. Tests: tests/unit/test_eye_apply.py.
"""
import argparse
import csv
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))

PREFIXES = ("a:place:", "a:polity:")


def read_rows(paths):
    """[(id, tag)] for every "yes" row; ValueError on a bad decision or tag."""
    out = []
    for p in paths:
        with open(p, encoding="utf-8", newline="") as f:
            for n, r in enumerate(csv.DictReader(f, delimiter="\t"), 2):
                if r["decision"] not in ("yes", "no"):
                    raise ValueError(f"{p}:{n}: decision {r['decision']!r}")
                if r["decision"] == "yes":
                    if not r["tag"].startswith(PREFIXES):
                        raise ValueError(f"{p}:{n}: tag {r['tag']!r}")
                    out.append((r["id"], r["tag"]))
    return out


def add_tags(entries, rows):
    """entries: {id: entry dict}. Add each row's tag; return the ids changed. KeyError on an unknown id."""
    changed = []
    for i, tag in rows:
        e = entries[i]
        cur = [str(g) for g in e.get("tags") or []]
        if tag not in cur:
            e["tags"] = cur + [tag]
            if i not in changed:
                changed.append(i)
    return changed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("files", nargs="*")
    a = ap.parse_args(argv)
    from tools.bib import store
    paths = a.files or sorted(glob.glob(os.path.join(store.ROOT, "notes", "places", "eye-2026-12-17-*.tsv")))
    rows = read_rows(paths)
    series = store.Series(store.ROOT)
    secs, entries = {}, {}
    for sec, e in series.lists["cal"].entries():
        entries[e["id"]] = e
        secs[e["id"]] = sec
    missing = sorted({i for i, _ in rows if i not in entries})
    if missing:
        print("unknown ids:", *missing[:20], file=sys.stderr)
        return 1
    changed = add_tags(entries, rows)
    if not a.dry_run:
        for sec in {id(secs[i]): secs[i] for i in changed}.values():
            series.save_section(sec)
    print(f"{len(rows)} yes rows, {len(changed)} entries changed" + (" (dry run)" if a.dry_run else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
