"""STYLE: mends rows of the Drive inventory in place, from a spec of changes (the check of the Dec. 17 inventory).

The spec is a TSV, one change a line, no header: drive_id, field, value. A line starting "#" is a comment.
- field is a column of notes/drive-inventory.tsv (status, work_or_card, batch, queue_item, note, ...): the value
  replaces that column in the file's row.
- field "note+" adds the value to the end of the row's note, after "; " (the note is kept).
- field "card" sets the row's work_or_card and the card of the file's line in notes/drive-cards.tsv (both files).
Only rows whose `inventoried` column is the stamp (--stamp, default 2026-12-17) are touched; a drive id with no such
row stops the run before anything is written. Every other row and line is written back as it was.

Usage: python3 -I tools/works/drive_rows_mend.py SPEC [--root DIR] [--stamp DATE]
"""
import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read_tsv(path):
    """The file's lines split on tabs (no quoting: the inventories hold quote marks in file names)."""
    with open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    end = text.endswith("\n")
    lines = text[:-1].split("\n") if end else text.split("\n")
    return [l.split("\t") for l in lines]


def write_tsv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("".join("\t".join(r) + "\n" for r in rows))


def read_spec(path):
    spec = []
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 3:
            raise SystemExit(f"{path}:{n}: want drive_id, field, value (3 columns), got {len(parts)}")
        spec.append(tuple(parts))
    return spec


def mend(root, spec, stamp):
    inv_path = os.path.join(root, "notes", "drive-inventory.tsv")
    cards_path = os.path.join(root, "notes", "drive-cards.tsv")
    inv = read_tsv(inv_path)
    cards = read_tsv(cards_path)
    head = inv[0]
    col = {c: i for i, c in enumerate(head)}
    ci = {c: i for i, c in enumerate(cards[0])}
    rows = {}
    for r in inv[1:]:
        if len(r) == len(head) and r[col["inventoried"]] == stamp:
            rows[r[col["drive_id"]]] = r
    lines = {}
    for r in cards[1:]:
        if len(r) == len(cards[0]) and r[ci["inventoried"]] == stamp:
            lines.setdefault(r[ci["drive_id"]], []).append(r)
    done = []
    for did, field, value in spec:
        r = rows.get(did)
        if r is None:
            raise SystemExit(f"no row inventoried {stamp} for drive id {did}: nothing written")
        if field == "card":
            r[col["work_or_card"]] = value
            for c in lines.get(did, []):
                c[ci["card"]] = value
        elif field == "note+":
            n = r[col["note"]]
            r[col["note"]] = f"{n}; {value}" if n else value
        elif field in col and field not in ("drive_id", "inventoried"):
            r[col[field]] = value
        else:
            raise SystemExit(f"field {field!r} is not one this script changes: nothing written")
        done.append((did, field))
    write_tsv(inv_path, inv)
    write_tsv(cards_path, cards)
    return done


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--root", default=ROOT)
    ap.add_argument("--stamp", default="2026-12-17")
    a = ap.parse_args(argv)
    done = mend(a.root, read_spec(a.spec), a.stamp)
    print(f"{len(done)} changes, {len({d for d, _ in done})} rows")


if __name__ == "__main__":
    main()
