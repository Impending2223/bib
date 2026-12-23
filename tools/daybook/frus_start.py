"""STYLE: one FRUS reading list made ready for its reader (rules/running.md, S11, S12; rules/briefs/reader.md).

    python3 tools/daybook/frus_start.py 1966-01-1 --dir DIR --day 2026-12-22 [--others 1966-01-2,1966-01-3] [--commit C]

Does, in order: `./bib readers setup frus-<list> --one --dir DIR`; the list's text (tools/daybook/frus_texts.py) into
DIR/texts/; the reader's patch name into inbox/.require-dupes of its tree; and the reader's assignment, in the
brief's fixed form, into DIR/assign/frus-<list>-sonnet.md. The list must be in the commit the tree is cut from.
Prints the assignment's path. An assignment never states a scope or a ground to pass anything over (S12).
"""
import argparse
import datetime
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FORM = """# Assignment: {src}, {Who} reader

Your tree: `{tree}`. Do all your work there (`cd` there first; `./bib` there). Wherever a brief, rule or guide says `/home/user/bib`, read your tree. Your scratch directory: `{scratch}`.

- Sources: FRUS, every document of the reading list `notes/frus-reading/{lst}.tsv` ({n} documents, {first} to {last}). The copy: their full text with footnotes, `{text}` (from `sources/frus-text/`; no page offset; cite by volume, document and footnote). Do not delete or change it. Read it whole, document by document. The list's last column names entries of the day that may already tell a document; no document of the list is cited in the calendar yet.
- Patch: `inbox/{day}-{src}-{who}.yaml`, `patch: {src}-{who}`, and its line `by: {src} ({Who} reader), {by}`. Witnesses: `inbox/witnesses/{day}-{src}-{who}.yaml` (`kind`, `form` and the edges' words only from KINDS, FORMS and EDGES in `tools/bib/witnesses.py`). Book-check file: `notes/book-checks/{src}-{who}.md`.
- A new row in `sources/people.yaml` has the person's name alone, no title or office, in the name and the key, as the rows there do.
- Each new entry is compared, whole, with every entry `./bib dupes <id>` lists for it. No document's lesser points are passed over without a ground C10 or C11 allows (C1). Models of finished work: `inbox/merged/2026-12-22-frus-1961-03-2-sonnet.yaml`.
- You are the source's only reader. Before you hand in, compare each document with the lines you wrote from it, and add the substance they leave out (C9). In the same pass mend what a line tells wrongly: the wrong actor or speaker, a plan or a proposal told as done, a qualifier dropped or changed, a date or a figure. Say in your report what this second pass added and mended.
- Others at work: {others}no one else on this list. Other sessions read, from other sources, France and Germany (the AAPD, de Gaulle), Nixon and the 1968 campaign, *CQ Weekly*, the Soviet leadership, Cuba, civil rights and the FBI; they give those records, and FRUS's own account is told whole here. A nation with no thread of its own is given one when an entry needs it, however few its entries (C4): `add` it in your patch with a brief statement, after looking in `lists/cal/th.yaml` and `notes/threads.md` for the newest (most of the Middle East, Africa, Latin America, eastern Europe and South Asia have theirs by now). `latin-america-argentina`, `-mexico`, `-uruguay`, `-el-salvador`; `belgium`, `east-germany`, `guinea`, `tanzania`, `uganda`; and `nepal` are being made by other sessions: where the tree lacks one, file under its parent (`latin-america`, `africa`, `south-asia`; `europe-and-the-alliance` for `belgium`, `comecon` for `east-germany`) and name the thread in your report. India's own affairs go to `india` where the tree has it, else to `south-asia`. Aden and South Arabia go to `middle-east-south-arabia` where the tree has it, else to `middle-east`. Any other new thread you propose in your report. An id is `cal.<date>.<thread's slug>`, with -2, -3 where taken (`./bib new-id cal DATE THREAD`), and no other form.
"""


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("list")
    ap.add_argument("--dir", required=True)
    ap.add_argument("--day", required=True)
    ap.add_argument("--others", default="")
    ap.add_argument("--commit", default="HEAD")
    a = ap.parse_args(argv)
    d, src = os.path.abspath(a.dir), "frus-" + a.list
    tsv = os.path.join(ROOT, "notes/frus-reading/%s.tsv" % a.list)
    with open(tsv) as f:
        dates = [r.split("\t")[3][:10] for r in f.read().splitlines()[1:]]
    subprocess.run([sys.executable, os.path.join(ROOT, "tools/daybook/frus_texts.py"), tsv, os.path.join(d, "texts")], check=True)
    subprocess.run([os.path.join(ROOT, "bib"), "readers", "setup", src, "--one", "--dir", d, "--commit", a.commit], cwd=ROOT, check=True)
    os.makedirs(os.path.join(d, "assign"), exist_ok=True)
    day = datetime.date.fromisoformat(a.day)
    by = day.strftime("%b. ") + "%d, %d" % (day.day, day.year)
    others = "".join("the runs `frus-%s`; " % o for o in [", ".join(x for x in a.others.split(",") if x)] if o)
    for who in ("sonnet",):      # one Sonnet reader, who rereads (the owner, Dec. 23, 2026)
        tree = os.path.join(d, "%s-%s" % (src, who))
        with open(os.path.join(tree, "inbox/.require-dupes"), "a") as f:
            f.write("%s-%s-%s.yaml\n" % (a.day, src, who))
        scratch = os.path.join(d, "scratch", "%s-%s" % (src, who))
        os.makedirs(scratch, exist_ok=True)
        p = os.path.join(d, "assign", "%s-%s.md" % (src, who))
        with open(p, "w") as f:
            f.write(FORM.format(src=src, who=who, Who=who.capitalize(), tree=tree, scratch=scratch, lst=a.list,
                                n=len(dates), first=dates[0], last=dates[-1], day=a.day, by=by, others=others,
                                text=os.path.join(d, "texts", a.list + ".txt")))
        print(p)


if __name__ == "__main__":
    main(sys.argv[1:])
