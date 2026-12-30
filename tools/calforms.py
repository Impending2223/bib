"""The calendar's section files written anew in the stored forms (tools/bib/citeform.py, STYLE 2), for the sections no
save has touched since a form was added. A save by ./bib merge does the same for the sections it writes.

    python3 -I tools/calforms.py [--part 1/3]     the sections that hold a line or note not in form
"""
import argparse
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", default="1/1")
    k, n = map(int, ap.parse_args(argv).part.split("/"))
    from bib import citeform, store
    series = store.Series(ROOT)
    done = 0
    for i, sec in enumerate(series.lists["cal"].walk()):
        if i % n == k - 1 and any("when" in e and citeform.problems(e) for e in sec.entries):
            series.save_section(sec)
            done += 1
    print(done, "sections written")


if __name__ == "__main__":
    main()
