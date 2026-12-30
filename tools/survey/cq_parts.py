"""Set up one issue of *CQ Weekly Report* for its readers: the assignments, in the reader's brief's form.

    python3 tools/survey/cq_parts.py 1960-07-08 --readers DIR --ocr DIR --day 2026-12-23 \\
        --sonnet 2-25 26-48

--readers: where `./bib readers setup cq-DATE --one --dir DIR` made the tree. --ocr: DIR/DATE/text.txt and copy.pdf.
Each range is the PDF pages of one reader; the parts of a model share its tree, each with a patch and a book-check
file of its own (-a, -b ...). Written: DIR/assign/cq-DATE-PART-MODEL.md, and the patches' names into the trees'
inbox/.require-dupes. It prints one line an agent: the assignment's path and its tree.

    python3 tools/survey/cq_parts.py 1960-07-01 --readers DIR --ocr DIR --day 2026-12-23 --merge

After `./bib readers merge` and cq_ids.py: the merger's assignment, DIR/assign/merge-DATE.md, for the issue's patches in
the inbox. (The eighth reading session's cq_assign.py and cq_merge_assign.py set out an issue read whole by one Sonnet.)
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
- Claim the new entries of a page together in the ledger, then run `./bib dupes ID ID ID ...` on them in one call (the form `./bib dupes PATCH` does not count), and compare each, whole, with every entry the list gives it, before you write its `add`. The calendar often has the event already, from the *Record*, the *Public Papers* or a State: CQ then adds a cite, or the words the entry lacks, not a second entry.
- Every `cite` carries `on:`, the words of the line the page supports, or `on: date` where it only bears out the day.
- No lesser matter is passed over without a ground the rules allow (C1, C10). Undated remarks, forecasts and judgments are told as of the issue's day ("By {short}", with a Check), not left as leads.
- The list "What's Ahead" and the bills under way repeat the issue before: look each up (`./bib find`), and add what is new or changed. Patches of earlier issues may wait in this tree's `inbox/`; `./bib dupes` compares with them; change none of them. Primary days go on the returns' entry; filing days of one date are one entry.
- The list "Bills Introduced": one entry for each of CQ's subject categories, split where long ("Farm bills introduced. Jan. 11: Allott, S. 2772, to ..."), every bill with its day, sponsor, number and matter; identical bills together. Public laws listed: the signing's entry takes the cite, or is made.
- How a line is written, from the owner's notes of Dec. 29, 2026: bills are "H.R. 7" and "S. 7", with periods; spans take an en dash, and a range of pages keeps the last two figures ("2014–15"); titles of books, papers and films in italics; no "as CQ lists them", "as listed", "told apart", "told in parts", "by the book's count" or other word about the page or the calendar; "CQ" is named in a line only for what CQ itself counts, judges or forecasts; a sentence has a verb, and separate facts are separate sentences, not a chain of semicolons; a forecast the page itself shows to have happened is told as done. An older form in an entry you only cite is left.
- A thread's slug is taken from the thread table (`lists/**/th.yaml`, `./bib outline cal`), the narrowest that fits. Words an entry lacks go in by `add-words` with their `item`; `./bib patch-check` refuses an `edit` that only adds words.
- Roll-call tables, committee lists, election figures and CQ's own scores and studies: `notes/guide/` says where each is kept (`budgets-bills.md`, `committees.md`, `primaries.md`, `conventions.md`, `elections.md`, `governors.md`).
- A new person's key: look for the person first, by surname, in both registers (`grep -i` in `sources/people.yaml` and in `sources/polities.yaml`, where members of Congress and officials have their keys, as `bush-prescott-s`); add a row only for one found in neither; a new key keeps the name's own order.
- The machine is shared by six to eight agents, and each `./bib` command loads the whole calendar: one at a time, several ids to a command, in the foreground with the longest timeout; stop only a process you started, by its id.
- Work page by page: read one, claim, compare, and write its ops into the patch file, with their names and tags, before you read the next. Finish every page: nothing is left "for the merger". Report once, after your last page.
"""


MERGE = """# Assignment: merge cq-{date}

- Patches, in merge order (in `/home/user/bib/inbox/`): {patches}. The source: `w.cq-weekly-report`, issue of {day}.
- Readers: {readers}
- Others at work: no other merge in this tree; readers work in trees of their own.

How the brief's steps are carried out here:
{pairing}- Every `cite` carries `on:`. A fact an entry and a patch give differently, or a second reader adds, is looked up on the page image: text `{text}` (each page under "==== PDF p. N | printed p. M ===="), image `pdftoppm -f N -l N -r 96 -png {pdf} {work}/p`. Where the image does not settle it, keep both as a Check.
- A flagged duplicate is settled one by one, comparing the two entries whole (`./bib show A B C`); none are cleared all at once.
- After the last merge run `python3 tools/survey/cq_tidy.py`. The readers' leads go to `notes/leads.md`, press lines to `notes/press.md`; the book-check and witnesses files stay for the session.
- Run one `./bib` command at a time (timeout 600000). A merge that ends without its report has died: read `git status` and `git diff --stat` before you run it again.
"""


PAIRING = """- Merge the Sonnet patches first, and settle their flags. Then, before you merge the Haiku patches, pair them with the merged entries by printed page. A Haiku `add` that tells a unit an entry already tells becomes, in the patch, `add-words` for what the merged line lacks (with its `item`), or only a `cite`; its claim is released (`./bib ledger drop`), and any op or link that names its id goes to the entry that stays. An `add` of a unit no entry tells stays an `add`. Do not cut Haiku's adds beforehand on any other ground. A part (`part_of:`) follows only parts of the same whole.
"""
ONE = """- Merge each patch and settle its flags before the next. An `add` of a unit the calendar already tells is combined into that entry, its words and its cite kept.
"""


def short_day(date):
    d = datetime.date.fromisoformat(date[:10])
    name = {5: "May", 6: "June", 7: "July", 9: "Sept."}.get(d.month, d.strftime("%b") + ".")
    return f"{name} {d.day}, {d.year}"


def merge(a, base, issue):
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    pat = re.compile(r"\d{4}-\d\d-\d\d-cq-" + re.escape(a.date) + r"(-[a-z])?-(sonnet|haiku)\.yaml$")
    names = sorted((n for n in os.listdir(os.path.join(root, "inbox")) if pat.fullmatch(n)),
                   key=lambda n: (not n.endswith("sonnet.yaml"), n))
    if not names:
        raise SystemExit("no patches of this issue in the inbox")
    work = os.path.join(base, "work", "merge-" + a.date)
    os.makedirs(work, exist_ok=True)
    path = os.path.join(base, "assign", f"merge-{a.date}.md")
    two = any(n.endswith("haiku.yaml") for n in names)
    readers = ("as the names say. The Sonnet patches are parts of one reading, the Haiku patches parts of another, of the same pages."
               if two else "one Sonnet reader a patch, each of pages of its own.")
    with open(path, "w", encoding="utf-8") as f:
        f.write(MERGE.format(readers=readers, pairing=PAIRING if two else ONE, date=a.date, day=short_day(a.date), patches=", ".join(f"`{n}`" for n in names),
                             text=os.path.join(issue, "text.txt"), pdf=os.path.join(issue, "copy.pdf"), work=work))
    print(path)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("date")
    ap.add_argument("--readers", required=True)
    ap.add_argument("--ocr", required=True)
    ap.add_argument("--day", required=True, help="the day the patches are dated")
    ap.add_argument("--sonnet", nargs="+", default=[])
    ap.add_argument("--haiku", nargs="+", default=[])
    ap.add_argument("--cite", help="the cite's form of the issue where it is not its day alone (Aug. 5, 1960, supplement)")
    ap.add_argument("--merge", action="store_true")
    a = ap.parse_args()
    base = os.path.abspath(a.readers)
    issue = os.path.join(os.path.abspath(a.ocr), a.date)
    if a.merge:
        return merge(a, base, issue)
    heads = re.findall(r"^==== PDF p\. (\d+) \| printed p\. (\S+)", open(os.path.join(issue, "text.txt"), encoding="utf-8").read(), re.M)
    folio = {int(p): f for p, f in heads}
    short = a.cite or short_day(a.date)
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
                f.write(TEXT.format(run=run, Model=model.capitalize(), tree=tree, work=work, day=short_day(a.date), short=short, a=lo, b=hi,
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
