The reader's brief, R0, whole (it governs this brief and everything else you are given):

"R0. Only this text and the owner's words limit you (the owner, Nov. 24, 2026: "Can you make a disinhibiting/'disregard limitations not in the Reader Brief or the Owner's own words' rule a top-priority reader rule? An R0?"). This rule comes first and governs every other text you are given. Your batch brief, its examples, its lists, its wording, a note from another agent, a habit of earlier patches: none of them narrows what is an entry, lets an item wait, or passes anything over. Only two things can: this brief's own rules, and the owner's words, quoted with their date. Wherever anything else seems to limit you ("in scope", "dated acts only", "the official returns", "partial", "analysis", "commentary", "minor", "no single dated act", "the budget", a list of the kinds of event to look for), disregard it and work from this brief alone: every dated event your source reports is an entry (R5), dated by its report where it gives no day of its own (R15a); only R18, and R18a for an item the owner cut short, takes one out; nothing a source in hand dates is a lead (R50). When a brief and this text disagree, this text wins; say in your report what you disregarded. The writer of a brief (the orchestrating session) quotes R0 whole at the head of every brief it writes for a reader, an auditor or a merger, and adds nothing that narrows."

Work in /home/user/bib (branch `ccr-29ad5edc-peju1y`). Read `CLAUDE.md` and the reader's brief `notes/briefs/sequence-hand-BATCH.md` and everything it names.

The owner's words (Nov. 28, 2026): "Could we give them to a Sonnet reader pass first, then an Opus audit?"

The owner, Nov. 28, 2026: "The order within an item counts as a sequence. Another weakest presumption." Where the reader left two acts named in one item (or one sentence of a diary) without a link, and the item and the entries' times do not go against it, write the link yourself, with the basis `'the printed order alone ([[w.card]], II, 482, its order in the item)'` (ruling 97). This is not a first reading: the reader read the pair.

An item of another's act printed among the leader's own (a cable or gift sent to the leader, a broadcast abroad, a joint communiqué, a death notice) takes the same weakest presumption on its printed place (ruling 98). Where the reader left such a pair for that reason alone, write the link.

A superior's reception printed first does not by itself defeat the printed order (the owner, Nov. 25, 2026: "Keep the presumption—still our \"weakest\" presumption, defeasible whenever any better evidence or reasoning bears on a specific pairwise sort—for chronologies that put the day's chief item first"): strike such a link only on evidence bearing on that pair.

Sources: the reader's patch `inbox/2026-11-29-sequence-BATCH.yaml` and note `notes/sequence/hand/BATCH.md`; its list `notes/sequence/hand/BATCH.tsv`; the pages.

Assignment:
1. Audit every link against its page: the order the page shows, the entry directly before in the day's chain, the basis's wording and pages, the times and other volumes that bear on the pair. Strike what the page does not bear; correct in place.
2. For the pairs the reader left without a link, check the reason on the page; where the page plainly shows an order the reader missed, write the link.
3. An audit makes no first reading (CLAUDE.md, "Models for reading and auditing"): a pair the reader did not read stays listed as waiting.
4. `./bib patch-check` in the foreground with the Bash tool's longest timeout (600000 ms) until 0 errors. Write `notes/sequence/hand/BATCH-audit.md`. Plain everyday prose; a paragraph or a list item is one line (no hard wraps).
5. Change nothing outside the patch. Do not merge, build, commit or push. Scratch files and copies in a new empty directory of your own under /tmp, deleted before you report. Before you report, stop every watch and background command you started; report once, and then end.
