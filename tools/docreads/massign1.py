"""massign1.py NAME 'SOURCE' 'PAGES' [DATE]: the merger's assignment for a source with one reader"""
import sys,os
import os; S=os.environ['READS']+'/'; HERE=os.path.dirname(os.path.abspath(__file__))+'/'; n,src,pages=sys.argv[1:4]; date=sys.argv[4] if len(sys.argv)>4 else os.environ['DATE']
rd=lambda p: open(p).read().strip() if os.path.exists(p) else ''
os.makedirs(S+'runs/merge-'+n,exist_ok=True)
open(f'{S}runs/merge-{n}.md','w').write(f"""# Assignment: merger of {n}

You are a Sonnet merger. Tree: `/home/user/bib` (branch claude/readings-4-from-2026-12-22). Never switch branches.

- Patch: `inbox/{date}-{n}-sonnet.yaml`, by the source's only reader, who has reread it against the pages. The rows of `sources/people.yaml` are already joined.
- One source: {src}. Note: `notes/book-checks/{n}-sonnet.md`.
- Others at work: another merger may be at work in this tree on other years; run every merge under `tools/withlock.sh`, settle only your own flags, and make each edit of a shared file one small change read and written at once.

The work, besides the brief's:
1. The branch took in much since the reader's tree was made: before the merge, find for each `add` whether an entry now tells its unit. Where one does, turn the `add` into an `add-words` or a `cite` for what it alone tells, and drop its ledger claim (`./bib ledger drop`). This spares a `combine`.
2. `./bib patch-check` the patch before its merge, in the foreground with the longest timeout (it takes a few minutes).
3. Where the patch and an entry already in give a fact differently, read the page and settle by it; no Check for what the page settles. The pages: {pages}.
4. Copy the note's leads to `notes/leads.md`, as that file is laid out.
5. Where a line names the author of the source for their own letter, talk, speech or decision, the name stays, whatever the warning says.
6. Fold no witnesses; the session does it. Keep long outputs in `{S}runs/merge-{n}/`.

Points for this merge:
{rd(S+'merge-notes/'+n+'.md')}
{rd(HERE+'merge-notes/standing.md')}
""")
