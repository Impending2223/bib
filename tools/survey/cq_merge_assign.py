"""cq_merge_assign.py DATE OFFSET-SENTENCE [NOTE ...]: the merger's assignment for one issue (one Sonnet reading; two readings for the issues begun before Dec. 23, 2026)."""
import sys,json,glob,os
S = os.environ['CQ_DIR']  # the working folder: readers/, assign/, cq/ocr/ (cq_ocr.py's output)
d=sys.argv[1]; notes=sys.argv[2:]
R='/home/user/bib/inbox/'
TODAY=os.path.basename(glob.glob(R+f'*-cq-{d}-sonnet.yaml')[0])[:10]  # the day the patches bear
son=f'inbox/{TODAY}-cq-{d}-sonnet.yaml'
hk=[f'inbox/{os.path.basename(p)}' for p in sorted(glob.glob(R+f'{TODAY}-cq-{d}-*-haiku.yaml'))]
assert os.path.exists('/home/user/bib/'+son)
off=notes.pop(0)
two=f'''- Patches, in order: `{son}` (Sonnet, the whole issue), then the Haiku reading of the same issue in parts: {", ".join(f"`{h}`" for h in hk)}. The source: *CQ Weekly Report*, issue of {d}.
- Readers: as the names say. All patches are in the tree's inbox; the ids are already made distinct.
- First merge the Sonnet patch and settle its flags. Then, before you merge the Haiku patches, pair them with the Sonnet's entries by printed page. Where a Haiku `add` tells a unit that a merged entry already tells, turn it, in the patch, into `add-words` for what the merged line lacks (with its `item`), or into nothing but a `cite` where the merged entry does not cite that page; a repeated add never goes in as a second entry. When an add goes, release its claim (`./bib ledger drop PATCH ID`) and move any op or link that names its id to the entry that stays. An add that tells a unit no entry tells stays an add. Take care with units the Haiku patches have in one entry and the Sonnet's in several, or the other way about.
'''
one=f'''- Patch: `{son}` (one Sonnet reader, the whole issue). The source: *CQ Weekly Report*, issue of {d}. Its ids are already made distinct.
- Before the merge: patch-check it, and mend an op whose entry an earlier merge has moved or combined. Compare its adds with what the earlier CQ issues have now put in the calendar (a State's race, a candidate, a scheduled hearing, a bill, "What's Ahead"): where one tells the unit already, turn the add into `add-words` for what the line lacks, or a `cite`; release its claim (`./bib ledger drop PATCH ID`) and move any op or link that names its id. Check on the page image (C2) a sample of a dozen figures, names, dates and quotations across the issue, and every one in an op you change; if the sample shows more than one fault, say so in the report with the pages. Then merge, and settle its flags.
'''
body=two if hk else one
txt=f'''## Assignment

{body}- Threads made since most of these patches were written: `lobbying` (registrations, spending, the law on lobbyists), `veterans`, `social-security` (old-age, survivors and disability insurance; public assistance stays in `welfare`, medical care for the aged where the calendar has it). Before the merge, set them in the patch as the `thread` of its adds on those matters (the thread they had goes to `also` where it still fits); ids stay. Entries already in the calendar keep their thread.
- Every `cite` carries `on:`, the words of the line the page supports, or `on: date`.
- A fact the two readers give differently is looked up on the page image, and the line told as the page prints it: text `{S}/cq/ocr/{d}/pages/NNNN.txt` (PDF page), image `pdftoppm -f N -l N -r 96 -png {S}/cq/ocr/{d}/copy.pdf {S}/img/m{d}/p` (make the directory). {off}
- Flags of kind duplicate are settled one by one, by comparing the two entries whole (`./bib show A B C` takes several ids; `./bib resolve ID --take keep`, or `combine`); no clearing of all at once. Where the calendar already told the event from another source, the CQ entry is combined into it.
- After the last merge run `python3 tools/survey/cq_tidy.py` (it drops a cite printed twice running).
- Book-check files of the readers: `notes/book-checks/cq-weekly-report-cq-{d}-*.md`: their leads go to `notes/leads.md` (each once, a lead only as C32 means it), press lines to `notes/press.md`. Leave the files themselves; the session folds them. A witnesses file in `inbox/witnesses/` is left for the session too.
{"".join("- "+n+chr(10) for n in notes)}- The machine: other agents share four processors, and each `./bib` command loads the whole calendar. Run one at a time, never side by side; a command that takes some minutes is not broken (timeout 600). A merge that ends without its report has died: look at `git status` and `git diff --stat` before you run it again. Stop a process only by the id of one you started.
- Others at work: no other merge in this tree. Readers work in trees of their own.
'''
open(f'{S}/assign/merge-{d}.md','w').write(txt); print(f'{S}/assign/merge-{d}.md')
