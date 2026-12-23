"""Set up one issue of *CQ Weekly Report* for its readers: the assignments, in the reader's brief's form.

    python3 tools/survey/cq_assign.py 1960-07-01 --readers DIR --ocr DIR --day 2026-12-23 \\
        --sonnet 2-33 34-65 --haiku 2-17 18-33 34-49 50-65

--readers: where `./bib readers setup cq-DATE --dir DIR` made the two trees. --ocr: DIR/DATE/text.txt and copy.pdf.
Each range is the PDF pages of one reader; the parts of a model share its tree, each with a patch and a book-check
file of its own (-a, -b ...). Written: DIR/assign/cq-DATE-PART-MODEL.md, and the patches' names into the trees'
inbox/.require-dupes. It prints one line an agent: the assignment's path and its tree.
"""
import argparse
import datetime
import os
import re

TEXT = """# Assignment: {run} ({Model} reader)

Your tree is `{tree}`. Work there: wherever your brief says `/home/user/bib`, use this tree, and run `./bib` there. Your scratch directory, yours alone: `{work}`.

- Sources: `w.cq-weekly-report`, *Congressional Quarterly Weekly Report*, issue of {day}, PDF pages {a} to {b} ({printed}), whole. A sentence or an article that runs over from the page before your first is the other reader's; one that begins on your last page is read to its end. The copy: `{pdf}` (a scan; do not fetch it again). Its OCR text: `{text}`, each page under a line `==== PDF p. N | printed p. M ====`: read it to find, and check every date, figure, name and quotation you take on the page image (C2): `pdftoppm -f N -l N -r 90 -png {pdf} {work}/p`, then open the image. Cited `[[w.cq-weekly-report]], {short}, <printed page>.`
- Patch: `inbox/{stamp}-{run}.yaml`; `patch: {run}`; `by: {run} ({Model} reader; w.cq-weekly-report, {short}, pp. {a}-{b} of the PDF), {made}`.
- Book-check file, yours alone: `notes/book-checks/cq-weekly-report-{run}.md`. Witnesses, if any: `inbox/witnesses/{stamp}-{run}.yaml`; their words come from KINDS, EDGES and FORMS in `tools/bib/witnesses.py`.
- Others at work: {others}

How the brief's steps are carried out here:
- Claim the new entries of a page together in the ledger, then run `./bib dupes ID ID ID ...` on them in one call, and compare each, whole, with every entry the list gives it, before you write its `add`. The calendar often has the event already, from the *Record*, the *Public Papers* or a State: CQ then adds a cite, or the words the entry lacks, not a second entry.
- No lesser matter is passed over without a ground the rules allow (C1, C10).
- Roll-call tables, committee lists, election figures and CQ's own scores and studies: `notes/guide/` says where each is kept (`budgets-bills.md`, `committees.md`, `primaries.md`, `conventions.md`, `elections.md`, `governors.md`).
- Run `./bib patch-check` in the foreground, with the longest timeout. Report once, after your last page.
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("date")
    ap.add_argument("--readers", required=True)
    ap.add_argument("--ocr", required=True)
    ap.add_argument("--day", required=True, help="the day the patches are dated")
    ap.add_argument("--sonnet", nargs="+", default=[])
    ap.add_argument("--haiku", nargs="+", default=[])
    a = ap.parse_args()
    base = os.path.abspath(a.readers)
    issue = os.path.join(os.path.abspath(a.ocr), a.date)
    heads = re.findall(r"^==== PDF p\. (\d+) \| printed p\. (\S+)", open(os.path.join(issue, "text.txt"), encoding="utf-8").read(), re.M)
    folio = {int(p): f for p, f in heads}
    d = datetime.date.fromisoformat(a.date[:10])
    short = f"{d.strftime('%b')}. {d.day}, {d.year}" if d.month not in (5, 6, 7) else f"{d.strftime('%B')} {d.day}, {d.year}"
    m = datetime.date.fromisoformat(a.day)
    os.makedirs(os.path.join(base, "assign"), exist_ok=True)
    for model, ranges in (("sonnet", a.sonnet), ("haiku", a.haiku)):
        names = [f"cq-{a.date}-{chr(97 + i)}-{model}" if len(ranges) > 1 else f"cq-{a.date}-{model}" for i in range(len(ranges))]
        tree = os.path.join(base, f"cq-{a.date}-{model}")
        for run, r in zip(names, ranges):
            lo, hi = (int(x) for x in r.split("-"))
            if not (1 <= lo <= hi <= len(heads)):
                raise SystemExit(f"{r}: the issue has {len(heads)} PDF pages")
            nums = [folio[p] for p in range(lo, hi + 1) if folio[p].isdigit()]
            work = os.path.join(base, "work", run)
            os.makedirs(work, exist_ok=True)
            rest = [n for n in names if n != run]
            others = "none on these days." if not rest else (
                "in this same tree, on the issue's other pages, each with a patch of its own: " + ", ".join(rest)
                + ". Use the ledger, and touch no file of theirs.")
            path = os.path.join(base, "assign", run + ".md")
            with open(path, "w", encoding="utf-8") as f:
                f.write(TEXT.format(run=run, Model=model.capitalize(), tree=tree, work=work, day=short, short=short, a=lo, b=hi,
                                    printed=f"printed pp. {nums[0]} to {nums[-1]}" if nums else "no printed numbers read",
                                    pdf=os.path.join(issue, "copy.pdf"), text=os.path.join(issue, "text.txt"),
                                    stamp=a.day, made=f"{m.strftime('%b')}. {m.day}, {m.year}", others=others))
            mark = os.path.join(tree, "inbox", ".require-dupes")
            have = open(mark, encoding="utf-8").read().split() if os.path.exists(mark) else []
            if f"{a.day}-{run}" not in have:         # the patch's file name: dupes.forced_for
                with open(mark, "a", encoding="utf-8") as f:
                    f.write(f"{a.day}-{run}\n")
            print(path, tree)


if __name__ == "__main__":
    main()
