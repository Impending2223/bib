# Threads filing f17-file-2: the audit

This audit checks `notes/threads/new/f17-file-2.tsv`. The file should hold data rows 238-474 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (lines 239-475 of that file, 237 entries). A first filer wrote it, and a second pass settled 25 of its unsure rows. The audit was run on Opus on Dec. 17, 2026. I mended the TSV in place. Nothing in `lists/`, `th.yaml` or `sources/` was changed, and nothing was applied.

## What I read

- `rules/briefs/job.md`, `CLAUDE.md`, the owner's Dec. 16 notes under "# threads" and the answers after them in `rules/owner-words/2026-12.md` (answers 1, 3 and 8 above all), `notes/proposals/regional-threads-2026-11-28.md`, the STYLE note at the head of `tools/threads/rebuild.py`, and the docstring of `tools/threads/apply_new.py`.
- The thread tree in `lists/cal/th.yaml`: every slug and its parent, and the statements of the threads this file uses (Europe and the alliance, the European Community, Foreign aid, Trade, Economy, Defense, the Soviet Union, Cyprus, the United Nations, Italy, Britain, France, West Germany, Turkey, Communist parties abroad).
- The two earlier reports: the first filer's (237 rows, 96 unsure) and the unsure pass's (25 rows settled, basis "settled:").
- Every entry of the slice, read whole with `./bib show`. The 25 rows whose basis begins "settled:" came first. Then came a sample of 47 rows, one in five, drawn with Python's `random.Random(20261217).sample(range(1, 238), 47)` over the file's row numbers 1-237 as I found it. Seven settled rows fell in the sample. The sample held two faults (row 18, `cal.1960-08.europe-and-the-alliance`, and row 184, `cal.1961-02-23.congo-3`; both below), so I read all the other rows as well. In all, 238 entries were read: the 237 rows I found, and the missing row 474.

## Checks by script, over the whole TSV

- One row for each id of the slice: no, before the mends. The file held data row 237 (`cal.1960-08-02.congo-10`), which belongs to `f17-file-1.tsv` and is filed there the same way, and it lacked data row 474 (`cal.1962.china-leadership-59`). The file was off by one row at its start. After the mends: 237 rows, no id missing, none extra and none twice.
- Every primary and every `also:` slug is in `th.yaml`: yes, before and after the mends.
- No `also:` holds its row's primary: none does, before or after.
- No thread beside its own parent, child or other ancestor: none, before or after.
- Every row has four columns: yes.
- Rows whose basis begins "settled:": 25. Rows whose basis begins "health:": 0.

## The settled rows

All 25 settled rows stand as the unsure pass left them. One is worth the owner's look. `cal.1960-10-04.europe-and-the-alliance-3` is the round table of the Austrian and U.S. delegations: Article 26 claims, the Austrian Assets Treaty, dollar bonds, and South Tyrol last. It is filed under Italy, with the United Nations in `also:`. Its matter is mostly U.S.-Austrian business. The like Rusk-Platzer talk (`cal.1961-02-14.europe-and-the-alliance`) stays under Europe and the alliance, with Italy in `also:`. I left both as filed, since Austria has no thread.

## Faults, by kind

There are 9 faults, in 9 rows. All 9 are mended. Each changed row keeps its basis, with "| audit:" and the reason added at the end. The added row's basis begins "audit:".

- **The wrong slice (2).** `cal.1960-08-02.congo-10` (data row 237) is struck from this file; `f17-file-1.tsv` holds it with the same filing. `cal.1962.china-leadership-59` (data row 474) is added at the end: `china-retreat-1962`, with `china-famine` and `china-foreign` in `also:`. France and Germany are only two of the grain's suppliers, so Europe and the alliance goes. This is the filing `f17-file-8.tsv` gives the same entry, which the list holds twice, so the two files agree.
- **A thread the entry does not touch (2).** `cal.1960-08.europe-and-the-alliance` (Spain asks the IMF for a loan): struck `economy`, which is the thread of U.S. fiscal and monetary policy. `cal.1960-12-16.foreign-aid-19` (the reactor data exchange with the OEEC agency): struck `britain`. DRAGON is only sited in England, and the British government does not act.
- **A thread the matter needs was missing (4).**
  - `cal.1961-02-23.congo-3`: added `united-nations`. The Belgian Embassy asks how the Security Council's withdrawal provisions will work, as in `cal.1961-02-19.congo`.
  - `cal.1960-12-30.europe-and-the-alliance-5`: added `communist-parties-abroad`. The Finnish Communists take over the trade union confederation.
  - `cal.1960-11-07.transition-and-staff-nsc`: restored `europe-and-the-alliance` in `also:`. The meeting takes up policy toward Scandinavia. This file keeps the other Scandinavia rows (the Swedish defense question, the rescission of NSC 6006/1) under that thread.
  - `cal.1961-02-22.foreign-aid-3`: kept `europe-and-the-alliance` in `also:`. Fessenden warns against joining the aid burden with the allies' common-defense burden, as in NSAM 22 (`cal.1961-02-20.foreign-aid`).
- **A row left open that the entry settles (1).** `cal.1960-10-05.europe-and-the-alliance-4` (a memorandum of conversation, subject withheld) is now `berlin-and-vienna`. Its note gives the file number 462A.62B41. That is the West German–East German interzonal trade file, which `cal.1960-10-11.berlin-and-vienna` also cites. The document sits among FRUS's Berlin papers.

Rows changed: 9 (one struck, one added, seven changed). The file has 237 rows.

## Left for the owner: nations with no thread

68 rows keep Europe and the alliance as their primary thread, though their matter is one nation's own business and not a security arrangement. That breaks the owner's ruling of Dec. 16 (answer 3). But these nations have no thread to move them to, and making a thread is the owner's call. The rows by nation:

- Finland, 31: the Kekkonen and Sessions rows, the Finnish-Soviet trade agreement and EFTA, the Saimaa Canal, NSC 6024 and the other Dec. 30 items, the armed forces under the treaty limit.
- Spain, 13: NSC 6016 and its debate, the IMF loan, the business measures, the Development Loan Fund, technical training, the cancelled credit, the Yturralde rows.
- Greece, 11: the debt settlement, the OCB review and the NSC on Greece, Averoff's lunch with Jones, the aluminum contract, the 51 percent proposal, the Athens talks of Dec. 8 and 15 (the subject of the Dec. 8 talk is withheld).
- Austria, 5: NSC 6020, its revised pages, its approval and its rescission, and the Rusk-Platzer talk.
- Denmark, 3: the royal visit.
- Belgium, 3: the royal wedding and the election campaign.
- The Netherlands, 1: van Roijen on a Luns visit.
- Portugal, 1: the new Air Force chief, which names no security arrangement.

The rows on bases, defense agreements and military aid with these nations (the Azores, Angola, Iceland, Luxembourg, Norway, Denmark's defense plan, the Spanish defense agreement and naval loan, the Swedish defense question) stay under Europe and the alliance as security arrangements. They are not counted here.

## Judgments left as filed, worth the owner's look

- The Jupiter rows of October 1962 add `turkey` and sometimes `italy` to `also:`. The Turkey thread is the Turkish government, army and parties. In most of these rows only the U.S. and the Soviets act. I left the additions as filed. One row of the same kind lacks them (`cal.1962-10-22.missile-crisis-29`).
- The Western powers acting together (the tripartite talks and dinners of 1960) stay under Europe and the alliance, as the Nov. 28 proposal counts them. Answer 3 does not say whether informal three-power consultation counts as a security arrangement.
- `cal.1960-11-25.europe-and-the-alliance` and `-2` add `trade` beside `soviet-union` for the Finnish-Soviet trade agreement, as their sibling rows already had it. The Trade thread is U.S. trade policy.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-file-2.tsv` was run after this note was written. Its last lines are in the auditor's report. Nothing was applied.
