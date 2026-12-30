"""assign.py NAME 'SOURCES' 'OTHERS'  -> two assignment files"""
import sys,os
import os; S=os.environ['READS']+'/'; HERE=os.path.dirname(os.path.abspath(__file__))+'/'
name,src,others=sys.argv[1:4]; date='2026-12-22'
if len(sys.argv)>4: date=sys.argv[4]
for who in('sonnet',):
    W=who.capitalize(); tree=f'{S}readers/{name}-{who}'; patch=f'{date}-{name}-{who}'
    open(f'{S}runs/{name}-{who}.md','w').write(f"""# Assignment: {name}, the {W} reader

Your tree is `{tree}`. Work only there: wherever the brief, the rules or a guide says `/home/user/bib`, read your tree, and run `./bib` in it. Working files of your own go in `{S}runs/{name}/{who}/` (make it).

- Sources: {src}
- Patch: `inbox/{patch}.yaml` in your tree. Its `by:` line: "{name} ({W} reader), {date}". Your book-check file: `notes/book-checks/{name}-{who}.md`. Your witnesses: `inbox/witnesses/{patch}.yaml`.
- Others at work: {others}

Points for this run:
- Each new entry is compared with every entry `./bib dupes <id>` lists, before you write its `add`: read each one's line, not only the first few. Run it on one id at a time.
- These days are also in FRUS and other records, read by other sessions. Tell what this source adds; do not retell at length what an entry already in carries. A unit the calendar already tells takes this source's cite and the words the source adds (C18).
- The source is not in English: the line is in English, your own translation, plain and exact. Check each name, date and figure against the page before you write it.
- In your witness file, take each `kind`, `form` and edge only from KINDS, FORMS and EDGES in `tools/bib/witnesses.py`; other words are refused. Most edges are "citation". An edge's `at:` is always "PAGE n.NOTE" ("187 n.2"), and only a numbered note makes one; in an e-book with no pages, the year stands for the page ("1966 n.12", the e-book's note number).
- `./bib find` and `./bib dupes` take from a few seconds to a minute; end a command that runs past five minutes (`timeout 300`) and try another search.
- Write each entry with its page open before you, never from working notes: a reader tonight wrote six documents from notes, and about 20 entries had to be corrected (who was present, what was wished against what was done, page numbers).
- A nation's own matters go in its own thread, where lists/cal/th.yaml has one (it has czechoslovakia, poland, hungary, romania, bulgaria, yugoslavia, spain, ghana, egypt, israel, iran and others; west-germany, france); `soviet-union-czechoslovakia` is Moscow's dealings with Prague. Make no thread; name in your report one that is wanting.
- A person: search `sources/people.yaml`, the lists and the calendar's tags (`grep -rho 'name:[a-z-]*SURNAME[a-z-]*' lists | sort -u`) before you add a row; use the key found. A new row is keyed by the full name in its own order.
- Cover the whole of your span before you spend long on any one part of it. If you must stop early, say where.
- Tell every dated act the source gives, whoever did it (another government, a party, a court), if no entry tells it yet: "another source's act" is no ground for leaving it out (C1).
- A witness row is for a document, recording or study that the source's note names, and for each document the volume itself prints (the volume is its print: an edge of `kind: print`, `at:` the page and note of its heading). Register every note you cite, at the page its mark is on.
- Write the patch as you go, a stretch of pages at a time, so that nothing is lost if you are cut off.
- Stop only a program you started, by its process id: never `pkill` by a pattern, since others run the same commands.
- The check before handing in is made from the page, never from memory: print each page (or stretch of the e-book) again, beside the lines you wrote from it, and compare the two; do all of it, every entry and every added word, and look above all for a hedge lost ("seems", "is said to", a condition), a prospect told as a fact, and words given to the wrong person; report how many entries you compared and how many you mended, and write both figures in the note. A run whose report lacks them is sent back.
- `./bib check`, `./bib build` and the tests are not yours to run. `./bib patch-check` is: run it in the foreground with the longest timeout.
""")
    open(f'{tree}/inbox/.require-dupes','a').write(patch+'\n')
