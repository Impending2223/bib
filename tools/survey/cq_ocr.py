"""OCR of *CQ Weekly Report*'s issues, one after another, each by tools/survey/ocr.py.

    python3 tools/survey/cq_ocr.py ISSUES.tsv OUTDIR [--jobs 3]

ISSUES.tsv: date, the copy's name on the Drive, its Drive id (further columns ignored), in reading order. Each issue
goes into OUTDIR/<date> (a second copy of one date: <date>-2): copy.pdf, pages/, meta.json, and the text for the
Drive. An issue with a meta.json is done and is skipped, so a run cut short is started again with the same line.

STYLE (keep it):
 1. The scans are about 1,485 pixels wide and call themselves 96 dpi. They are rendered at 150: on three pages
    (pp. 7, 12 and 20 of Jan. 1, 1960) 150 agreed best with the words that 96, 150, 200 and 250 have in common,
    and took half the time of 250.
 2. CQ prints its page number at the foot ("PAGE 12 -- Week ending Jan. 1, 1960"), so it is looked for there.
 3. The PDF is kept, for the readers' page images; delete OUTDIR/<date> when the issue is merged.
"""
import argparse
import collections
import os
import re
import sys
import traceback
import types

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ocr  # noqa: E402

PPI = 150
FOOT = re.compile(r"\bPAGE\s+([\dOlI]{1,4})\b")


def foot_folio(text):
    """The printed page number at the foot of a CQ page, or None."""
    for line in reversed([x for x in text.splitlines() if x.strip()][-8:]):
        m = FOOT.search(line)
        if m:
            n = m.group(1).replace("O", "0").replace("l", "1").replace("I", "1")
            return int(n)
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("issues")
    ap.add_argument("out")
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args(argv)
    ocr.read_folio = foot_folio
    ocr.native_ppi = lambda pdf, n: {p: PPI for p in range(1, n + 1)}
    seen, failed = collections.Counter(), []
    for line in open(a.issues, encoding="utf-8"):
        date, name, drive_id = line.rstrip("\n").split("\t")[:3]
        seen[date] += 1
        d = os.path.join(a.out, date + (f"-{seen[date]}" if seen[date] > 1 else ""))
        if os.path.exists(os.path.join(d, "meta.json")):
            continue
        try:
            ocr.run(types.SimpleNamespace(drive_id=drive_id, name=name, lang="eng", dir=d, jobs=a.jobs, force_ocr=False))
        except (Exception, SystemExit) as e:        # one bad copy does not stop the rest
            traceback.print_exc()
            failed.append((date, str(e)))
        sys.stdout.flush()
    print("failed:", failed or "none")


if __name__ == "__main__":
    main()
