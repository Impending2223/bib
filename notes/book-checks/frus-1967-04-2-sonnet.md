# FRUS 1964–68, the documents of Apr. 7–12, 1967 (frus-1967-04-2, Sonnet reader, Dec. 23, 2026)

Patch `inbox/2026-12-23-frus-1967-04-2-sonnet.yaml` (139 new entries; additions to six existing entries); witnesses `inbox/witnesses/2026-12-23-frus-1967-04-2-sonnet.yaml` (41 rows, 26 read). List: `notes/frus-reading/1967-04-2.tsv`.

## Copy and offset

FRUS text of history.state.gov, with footnotes, as supplied to the run; cited by volume and document number, so no page offset. All 28 documents read whole: V, docs. 131–132; X, docs. 176–177; XI, doc. 194; XIII, doc. 246; XVI, docs. 268–269; XVII, doc. 49; XVIII, doc. 401; XXI, docs. 191, 288, 433–434; XXII, doc. 189; XXIV, doc. 379; XXV, docs. 434–437; XXX, doc. 251; XXXI, docs. 540–541; XXXII, docs. 191–195.

Each document was printed again beside its lines before handing in: 50 entries mended, 4 added. Long lines were then split into parts. Parts of documents the editors omit ("Here follows ...", text not declassified) are not in the copy.

## Cites held up (C29)

None existed: no document of the list was cited in the calendar.

Words or records added to existing entries: `cal.1967-04-10.oil`, `cal.1967-04-11.railroads`, `cal.1967-04-12.railroads` (XXXI, doc. 540); `cal.1967-03-29.intelligence`, `cal.1967-02-13.intelligence` (X, doc. 176); `cal.1967-04-11.latin-america` (XXXII, doc. 192).

## Rows added to sources/people.yaml

a-r-khan, el-feki, fernando-amiama-tio, frank-mccullough, ignacio-iribarren-borges, luis-amiama-tio, melido-marte, nivar, perez-sosa, polibio-diaz, sol-stern, soto, tejeda.

## Judgment calls

- X, doc. 176, n.2: the Feb. 15 appointment of the Katzenbach committee is in `cal.1967-02-13.intelligence`; no new entry, words added there.
- XXXII, doc. 191: the patch of frus-1967-03-3 has `cal.1967-04-07.latin-america-dominican-republic`, "The 303 Committee rejects the student proposal" (from doc. 190, n.2): the same act as the first entry here from doc. 191; to be combined at the merge.
- XXXI, doc. 540: the vote counts Johnson gave differ from the roll calls; a "Check:" on `cal.1967-04-11.railroads`.
- XVI, doc. 268: the telegram's own time taken for its word.
- XXIV, doc. 379: "Barnard" is not identified; no name tag, "Check:" on the entry.
- XXI, doc. 191: the copy prints "farms"; kept in quotation marks.
- patch-check warns of possible duplicates at the merge among the patch's own parts; they are units of one sitting or cable. The merger resolves them with `--take keep`.

## Passed over

Every unit within the span that a source dates is told, or is in an entry named above. Cross-references, source notes, transmission data (received, cleared, drafted, approved) and citations to published texts, giving no act of their own, are not units.

## Leads

### National

- The 303 Committee's reversal of its objection to the student-election proposal: XXXII, doc. 191, n.4; doc. 200, not read.
- Johnson's final decisions on aid to Israel: XVIII, docs. 406 and 416, n.6, not read.
- The Freeman–Gaud memorandum on Taiwan, attached and not printed: XXX, doc. 251, n.2, not read; the Apr. 8 entry gives its request as Rostow reports it.

### Foreign

- The unprinted telegrams and memoranda behind "To check:" in the patch, registered in the witnesses file; none was read.

## Merger's preparation (Dec. 24, 2026)

Three adds became words or cites on entries already held (`cal.1967-04-01.latin-america`, `cal.1967-03-29.greece`, `cal.1967-04-07.latin-america-dominican-republic`). Two units added from V, doc. 132, n.6 (`cal.1964.vietnam-saigon`, `cal.1965-05.vietnam-saigon`); the London meeting of XIII, doc. 246 dated on `cal.1966-04.europe-and-the-alliance-2`. Five people tags moved to held keys.

At the merge: take out the rows el-feki, a-r-khan, luis-amiama-tio, ignacio-iribarren-borges, polibio-diaz from `sources/people.yaml`; add `follows` iraq-2 (04-06) to iraq (04-05), pakistan (04-07) to south-asia (04-05), middle-east-yemen-3 (04-07) to middle-east-yemen (04-07), india-2 (04-10) to south-asia (04-05).

Merged Dec. 24, 2026: the follows added, four people rows taken out (luis-amiama-tio was already gone), 57 duplicate flags kept as distinct units.
