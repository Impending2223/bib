# The regional threads: what they lend, and re-filing Europe and the Alliance

The owner wrote on Nov. 28, 2026: "More generally, are all these units going to be on **all* the "Europe and the alliance" items? I've never been a fan of "Europe and the alliance" as originally implemented, and this seems to point up how inappropriate it is as a thread for merely "European" entries, rather than true "European Alliance" entries. I'd be wary of doing the same for Comecon, either. They're just regional groupings, not "matters that concern all member nations.""

## The answer to the question

Until tonight, yes, in most cases. The "Places:" line and the nation pages gave an entry the nations of all its threads whenever its tags named no nation. Europe and the Alliance's row in the register lists the United States, the United Kingdom, France and West Germany. So every entry filed there, or carrying it as a second thread, with no person or place tag of its own, got those four.

Two changes tonight end that:

- **Ruling 101.** An entry with a place of its own, set on the entry or named in its line, no longer borrows nations from any thread. A place its line names now brings that place's nation. About 4,200 entries changed. After it, 19 entries still took the four nations from Europe and the Alliance: those with no place and no tag.
- **Ruling 102 (this note).** A regional thread lends no nations at all. That changes 88 more entries across the regional threads, the 19 among them. Such an entry now lists only the nations its own tags and places give, or none.

The threads marked as regions in the register (`region: true` in `sources/polities.yaml`):

| Thread | Entries filed there | Entries with it as a second thread |
|---|---|---|
| Europe and the Alliance | 248 | 272 |
| Comecon | 20 | 1,295 |
| Latin America | 218 | 223 |
| Africa | 235 | 1,335 |
| Middle East | 196 | 333 |
| South Asia | 157 | 1,046 |
| Japan and Korea: Far East | 13 | 4 |

Their subthreads with a nation of their own still lend it: Britain, the Federal Republic, France and Turkey under Europe and the Alliance; Peru, Panama and the Dominican Republic under Latin America; and so on. Comecon has no nations in the register and gets none, as you asked.

The register's other use, the visibility record (who knew what, and when), still reads these threads' rows as before. That is a separate question. Changing it would change the visibility of every entry these threads hold, so I have left it alone.

## What remains: the threads themselves

Your point goes past the "Places:" line. Europe and the Alliance holds two kinds of entry:

- **Entries about the Alliance.** NATO's councils and commands, the allies' summits and their nuclear sharing (the multilateral force, the Jupiters), the Western powers acting together on Berlin or Germany, de Gaulle's withdrawal from NATO's command.
- **Entries about one European nation.** An Italian cabinet crisis, a Belgian strike, a British by-election, Dominion Day traffic deaths in Canada. These were filed there for want of a nation's thread.

Comecon, Africa, Latin America, the Middle East and South Asia are the same kind of catch-all. The register already marks four of them "to re-pot by state".

**The proposal: a re-filing pass.** For each regional thread, in order (Europe and the Alliance first, then Comecon, then the rest):

1. A script lists the thread's entries, and the entries that carry it as a second thread, with the nations their tags and places give.
2. A Sonnet reader rules on each entry: it stays (a matter of the grouping itself), or it moves to its nation's thread, made where none exists, as Canada's was. A second thread that only marked the region is struck.
3. An Opus audit reads every move.
4. Each new nation thread is given its nation in the register.

The pass reads only the entries, not their sources, so it is cheap: perhaps 30,000 to 60,000 tokens per 100 entries, reader and audit together. Europe and the Alliance, with 520 entries, would cost roughly 150,000 to 300,000 tokens; all seven, with about 5,000 entries counted once each, roughly 1.5 to 3 million.

## Defaults taken

- Ruling 102: a regional thread lends no nations to the "Places:" line or the nation pages. Done tonight.
- The re-filing pass is queued as item 5a, with the re-threading already at item 5 (owner-rulings 30). Europe and the Alliance comes first, then Comecon.

Yours to choose:

- Whether the re-filing pass should run, and where in the queue.
- Which of Europe and the Alliance's entries count as the Alliance's own. My default is the list above; you may want it narrower (NATO alone) or wider (the Common Market too, now a thread of its own).
- Whether the visibility record should stop reading the regional threads' nations too.
