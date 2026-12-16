"""STYLE: a month of the FRUS survey cut into reading lists, whole days to a list, the lists near equal in size.

    python3 tools/daybook/frus_lists.py 1961-02 6        writes notes/frus-reading/1961-02-1.tsv ... -6.tsv

Reads notes/proposals/frus-survey.tsv (made by tools/daybook/frus_survey.py; run that first). Each list has the
columns of the January 1961 lists: key, volume, number, date, heading, and the entries of its days that may record
it. A day is never split between two lists, so two readers never work on the same day. Refuses to overwrite a list
that is already there.
"""
import csv
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
HEAD = ["key", "volume", "number", "date", "heading", "entries of its days that may record it"]


def split(rows, n):
    """rows sorted by date -> n lists of whole days, cut where the running count passes each share."""
    days = []
    for r in rows:
        d = r["date"][:10]
        if days and days[-1][0] == d:
            days[-1][1].append(r)
        else:
            days.append((d, [r]))
    total = len(rows)
    out, cur, done = [], [], 0
    for i, (d, rs) in enumerate(days):
        cur += rs
        done += len(rs)
        left_days = len(days) - i - 1
        left_lists = n - len(out) - 1
        if left_lists and (done >= total * (len(out) + 1) / n or left_days == left_lists):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def main(argv):
    month, n = argv[0], int(argv[1])
    src = os.path.join(ROOT, "notes/proposals/frus-survey.tsv")
    with open(src, newline="") as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t") if r["date"].startswith(month)]
    rows.sort(key=lambda r: (r["date"], r["key"]))
    lists = split(rows, n)
    paths = [os.path.join(ROOT, "notes/frus-reading/%s-%d.tsv" % (month, i + 1)) for i in range(len(lists))]
    for p in paths:
        if os.path.exists(p):
            sys.exit("already there: %s" % p)
    for p, rs in zip(paths, lists):
        with open(p, "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(HEAD)
            for r in rs:
                w.writerow([r["key"], r["volume"], r["number"], r["date"], r["heading"], r["entries"]])
        print("%s\t%d documents\t%s to %s" % (os.path.relpath(p, ROOT), len(rs), rs[0]["date"][:10], rs[-1]["date"][:10]))


if __name__ == "__main__":
    main(sys.argv[1:])
