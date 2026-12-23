"""cq_assign.py [--part a] [--model sonnet] [--done "text; "] NAME DATE[:PDFPAGES] ...: the reader's assignment for these issues (one Sonnet reader, who rereads: the owner, Dec. 23, 2026)."""
import os, datetime
TODAY = datetime.date.today().isoformat()
import sys,json,os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cq_quality as quality
S = os.environ['CQ_DIR']  # the working folder: readers/, assign/, cq/ocr/ (cq_ocr.py's output)
args=sys.argv[1:]
part=''; models=('sonnet',); done=''
while args[0].startswith('--'):
    k=args.pop(0); v=args.pop(0)
    if k=='--part': part='-'+v
    if k=='--model': models=(v,)
    if k=='--done': done=v
name,*iss=args
import datetime,glob
def long(d):
    x=datetime.date.fromisoformat(d[:10]); return x.strftime('%b. ').replace('May.','May').replace('Jun.','June').replace('Jul.','July').replace('Sep.','Sept.')+f'{x.day}, {x.year}'
for m in models:
    tree=f'{S}/readers/{name}-{m}'
    L=[]
    for i in iss:
        d,_,pp=i.partition(':'); D=f'{S}/cq/ocr/{d}'
        meta=json.load(open(D+'/meta.json'))
        L.append(f'''  - Issue of {long(d)} ("{meta['copy']}", Drive id `{meta['drive_id']}`), {('PDF pages '+pp) if pp else 'whole'}, {meta['pages']} PDF pages. Text: `{meta['text']}`, each page under a line "==== PDF p. N | printed p. M ====" (one page: `{D}/pages/NNNN.txt`). PDF, for the page images: `{D}/copy.pdf`. Pages whose text is poor or short, to be read from the image itself: PDF {", ".join(str(n) for n,_ in quality.bad(d)) or "none"}.''')
    patch=f'inbox/{TODAY}-{name}{part}-{m}.yaml'
    open(f'{S}/assign/{name}{part}-{m}.md','w').write(f'''## Assignment

Your tree is `{tree}`: work there, with `./bib` there, and nowhere else. `/home/user/bib` in the brief means this tree.

- Sources: `w.cq-weekly-report` (*Congressional Quarterly Weekly Report*), these issues, in order, every page (where PDF pages are given, every one of those pages):
{chr(10).join(L)}
  The text is OCR of a scan, uncorrected. Check each date, figure, name and quotation you take from it on the page image (C2): `pdftoppm -f N -l N -r 96 -png {S}/cq/ocr/<date>/copy.pdf {S}/img/{name}{part}-{m}/p` (make that directory; put no image in the tree), then Read the image; the scan's true size is 96, so a larger number adds nothing. The PDF and the text are shared with other agents: do not delete or change them. Cite by the issue's date and the printed page at the foot of the page: `[[w.cq-weekly-report]], Jan. 1, 1960, 12`.
  Read `notes/guide/cq-weekly.md` whole before the first page: Members' scores and box scores are tables, each from a data file, beneath one entry (a box score: `congress/boxscores/<date>.yaml`, its entry tagged `boxscore:<date>`, each dated step in it an entry of its own day); race previews are a parent entry for each State with a subentry for each race; the inside front cover is cited "ii".
  Compare each new entry, whole and not by its opening words, with every entry `./bib dupes` lists. No lesser matter is passed over without a ground the rules allow (C1, C10). Where the calendar has the event from the *Record*, the *Public Papers* or a State, *CQ* adds a cite, or the words those lack (`cite`, `add-words`), not a second entry. Every `cite` op carries `on:`, the words of the line the page supports, or `on: date` where it only bears out the day; never the whole line by default. The issue's list "What's Ahead" repeats the last issue's: the tree and its inbox hold those of the issues before, so look each item up (`./bib find`) and add only what is new or changed. A State's closing date for filing goes under `elections-1960-primaries`, States of one day in one entry. Where a table's matter has a home outside the calendar, its guide says where and in what form: `notes/guide/committees.md`, `rosters-elections.md`, `budgets-bills.md`, `primaries.md`, `elections.md`, `governors.md`.
- Patch: `{patch}`, `by: {name}{part} ({m.capitalize()} reader; w.cq-weekly-report, {', '.join(long(d.partition(':')[0]) for d in iss)}), {long(TODAY)}`. Your book-check file: `notes/book-checks/cq-weekly-report-{name}{part}-{m}.md` (this name, not the brief's, so that the readers' files do not collide). Your witnesses, if any: `inbox/witnesses/{TODAY}-{name}{part}-{m}.yaml`, their `kind`, `form` and edges in the words of KINDS, FORMS and EDGES in `tools/bib/witnesses.py`, and an edge from this work anchored as `at: "{iss[0][:4]}:12 n.few-words"` (the year, the printed page, a few hyphened words of the thing cited).
- Before you report, each of these is done, not left with a note, and the report gives its number (pages reread and entries mended; candidates read whole, of how many listed; bills compared with the image and mended) (no auditor comes after you): every figure, date, name, bill number and quotation checked on the page image; the reread made with each page's text (and its image where the text is poor) printed again beside the lines written from it, never from memory; every entry on the `dupes` lists of your adds, all of them, read whole (`./bib show A B C`), not by its opening line or its score, whatever its thread; the bills pages compared with the page image, sponsor, number, day and what the bill does, not the numbers only; each touched day printed and its order set where the source gives one (C15); each "one event?" and "a duplicate of" warning looked at; `place` given where the source says or plainly implies it, and `ok:fields-place` only on an entry you looked at that has none; `follows` where the source itself gives an order within a day; undated remarks and forecasts told as of the issue's day ("By Jan. 8", with a Check), not left as leads; CQ's judgments of races, bills and leaders told, by State or subject, though they stand beside a table; a list of names that is the substance of an act (the signers of a petition) given in the entry's `gloss`. Keep to your own pages.
- The issues before yours: some of their patches wait in this tree's `inbox/` (`...-cq-196...`), not yet merged. `./bib dupes` compares with them. Where one of them tells your unit, do as with an entry of the calendar; hang words or a cite only on an entry of the calendar or of a `-sonnet` patch; an entry of a waiting patch may still be moved or combined, so say in the op's `item` which unit it is. Change none of those patches.
- Threads that are new: `lobbying` (registrations, spending, the law on lobbyists), `veterans`, `social-security` (old-age, survivors and disability insurance; public assistance stays in `welfare`, medical care for the aged where the calendar has it), and `atomic-power`, "U.S.: Atomic power": civilian reactors, the Joint Committee and the AEC on them, private against public power, the AEC authorization, the industry's insurance and safety. Tests stay in `testing`, weapons in `defense`; Euratom and power for other countries in their own threads with `atomic-power` in `also:`.
- The machine: six to eight agents share four processors, and each `./bib` command loads the whole calendar. Run one `./bib` command at a time, never several side by side or under xargs. Give several ids to one command (`./bib show A B C`), and compare a page's new entries together before you write their `add`s: claim them, then one run with all their ids (`./bib dupes ID ID ID ...`), and read each list. The form `./bib dupes <patch>` does not count (`inbox/.require-dupes`). Stop a process only by the id of one you started, never by name (`pkill`): others run the same commands. A command that takes a minute or two is not broken: wait for it (timeout 600).
- Others at work: {done}readers of other issues, in trees of their own; other sessions on FRUS of 1961, Cuba, civil rights, the Soviet Union, France and Germany, whose entries you do not see. Report once, after the last page.
''')
    rd=f'{tree}/inbox/.require-dupes'
    open(rd,'a').write(f'{TODAY}-{name}{part}-{m}.yaml\n')
    print(f'{S}/assign/{name}{part}-{m}.md')
