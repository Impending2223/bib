"""assign.py JSON: writes the assignment file (reader brief's fixed form) for a run, and the dupes mark in its tree. `shared`: the source whose one tree the run's spans share (bringin.py)."""
import json,sys,os
S=os.environ['READRUN']  # the session's scratchpad folder
def write(name,src,card,others,hist=False,date='2026-12-23',extra='',day='Dec. 23, 2026',shared=''):
    for who,Who in (('sonnet','Sonnet'),):
        tree=f'{S}/readers/{shared or name}-{who}'; patch=f'{date}-{name}-{who}'
        t=f"""## Assignment

Your tree is `{tree}`. Wherever your brief, a rule or a guide says `/home/user/bib`, or gives a path in the repository, use this tree, and run `./bib` there. Touch no other tree. Put your own working files in `{S}/work/{name}-{who}/` (make it).

- Sources: {src}
- Patch: `inbox/{patch}.yaml`; its first line: `by: {name} ({Who} reader), {day}; {card}`.
- Your book-check file: `notes/book-checks/{name}-{who}.md` (a new file of your own; do not edit the work's older book-check file, but read it first if there is one). Your witnesses: `inbox/witnesses/{patch}.yaml`.
- Others at work: {others}

How three things are done in this run:
- Compare each new entry with every entry `./bib dupes <id>` gives for it, one new entry at a time, before you write its `add`. `patch-check` refuses an `add` on which it was not run.
- The copy may be shared with other readers: read it where it lies and do not delete it. Do not fetch it again.
- Before you report, `./bib patch-check` ends with 0 errors. Run it in the foreground with a 600000 ms timeout, only when the patch is whole, not after each entry.
"""
        if hist: t+="- A plain fact is told in the line with no writer named. Where books differ, a \"Check:\" in the note. A historian's judgment goes in the gloss (C16). The writer is named in the line only where present in the scene.\n"
        t+='- Where the copy is a scan with OCR, every date, figure, name and quotation your patch takes is checked on the page image (C2), one page at a time at 150 dpi (never sheets of several pages), and the pages viewed are listed in your note. No line over 100 words (C8), an entry already in counted with your `add-words`: where they would take its line past 100, tell the matter in a part or an entry of its own.\n'
        t+='- In witness rows take `kind` only from: diary, oral history, report, statement, letter, press, notes, telegram, manuscript, interview, minutes, study, other, transcript, memoir, file, collection, speech, hearing, memorandum, recording; `form` only from: copy, translation, transcription, original, study, print, account; an edge\'s kind only from: recollection, edition, report, quotation, transcription, print, citation, copy, translation (most are "citation"); `made` is `contemporaneous` or `later`, never a year.\n'
        t+='- Do not run `./bib check`, `./bib lives` or a build: memory is short, and the session runs the full check after the merge.\n'
        t+='- In the by-work edge file every `at:` is `PAGE n.NOTE`: the page, then the note\'s number, or, where there is no note, one word for the thing (`233 n.eldredge`).\n'
        t+='- Other agents work on this machine: stop only a process you started, by its own pid; never `pkill` or `killall` by a name.\n'
        t+='- The check before you hand in is made with the pages before you: print each page\'s text again beside the lines you wrote from it, not from memory, and say in your note how many entries it mended.\n'
        if shared: t+=f'- Your tree is shared with the readers of the same source named above: its ledger and people register are common, so write only your own files, and claim before you write. Your edges go in `notes/book-checks/{name}-edges.yaml` (a list in the by-work file\'s form), not in the by-work file.\n'
        t+=extra
        os.makedirs(f'{S}/assign',exist_ok=True); open(f'{S}/assign/{name}-{who}.md','w').write(t)
        p=f'{tree}/inbox/.require-dupes'
        have=open(p).read() if os.path.exists(p) else ''
        open(p,'w').write(have+patch+'.yaml\n')
if __name__=='__main__':
    for r in json.load(open(sys.argv[1])): write(**r)
