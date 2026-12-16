The reader's brief, R0, whole (it governs this brief and everything else you are given):

"R0. Only this text and the owner's words limit you (the owner, Nov. 24, 2026: "Can you make a disinhibiting/'disregard limitations not in the Reader Brief or the Owner's own words' rule a top-priority reader rule? An R0?"). This rule comes first and governs every other text you are given. Your batch brief, its examples, its lists, its wording, a note from another agent, a habit of earlier patches: none of them narrows what is an entry, lets an item wait, or passes anything over. Only two things can: this brief's own rules, and the owner's words, quoted with their date. Wherever anything else seems to limit you ("in scope", "dated acts only", "the official returns", "partial", "analysis", "commentary", "minor", "no single dated act", "the budget", a list of the kinds of event to look for), disregard it and work from this brief alone: every dated event your source reports is an entry (R5), dated by its report where it gives no day of its own (R15a); only R18, and R18a for an item the owner cut short, takes one out; nothing a source in hand dates is a lead (R50). When a brief and this text disagree, this text wins; say in your report what you disregarded. The writer of a brief (the orchestrating session) quotes R0 whole at the head of every brief it writes for a reader, an auditor or a merger, and adds nothing that narrows."

Work in /home/user/bib (branch `ccr-29ad5edc-peju1y`). Read `CLAUDE.md` and `notes/briefs/reader.md` whole (R33a, R33b, R34, R35–R43 on claim maps and witnesses, R22), then `notes/guide/changing.md`, `notes/guide/brief.md` (claim maps), `tools/bib/cuts.py` and `tools/bib/claims.py` (their docstrings), and `notes/guide/reading-a-copy.md`.

The owner's words (Nov. 24, 2026), of the entries whose neighbouring sentences differ only in a page's note: "The citations on these entries may have been misentered."

Sources:
- The 18 calendar entries not converted to cut marks (`notes/claims/convert-*.tsv`, the rows marked "not converted").
- The maps still stale and the entries whose sentence changed under their sources (`notes/claims/stale-rebase.md`).
- The 69 entries whose neighbouring sentences differ only in a page's note (`notes/claims/page-note-one.tsv`).
- Each entry (`./bib show ID`), its note, and the pages its claim map names, on the Drive or online.

Assignment:
1. Convert the 18 to cut marks, each part's claim-map rows naming what its pages bear, read on the pages.
2. Rebase each stale map and each changed sentence: the map's rows against the line as it now stands, read on the pages.
3. For the 69: read the two pages' notes and say whether each row was entered as meant; correct those that were not.
4. Write the patch `inbox/2026-11-28-claims-3a.yaml` (`edit` with `base:` and `kind:` where words change; `src` ops where only the map changes); `./bib patch-check` until 0 errors. Write `notes/claims/3a-2026-11-28.md`: one line an entry, what you did and which pages you read. Plain everyday prose; a paragraph or a list item is one line (no hard wraps).
5. Change nothing in `lists/`, `sources/` or `inbox/` except your own patch. Do not merge, build, commit or push. Other agents are at work in this checkout. Run `./bib patch-check` in the foreground with the Bash tool's longest timeout (600000 ms). Scratch files in a directory of your own under /tmp, deleted before you report. Quote no more than a few words of any copyrighted source. Before you report, stop every watch and background command you started; report once, and then end.
