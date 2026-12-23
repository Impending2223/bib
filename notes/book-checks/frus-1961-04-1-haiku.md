# FRUS 1961–63, documents of Apr. 1–5, 1961 (the uncited documents of notes/frus-reading/1961-04-1.tsv): read against the calendar

Patch `inbox/2026-12-22-frus-1961-04-1-haiku.yaml` (`by:` Claude, reader, 2026-12-22). Witnesses `inbox/witnesses/2026-12-22-frus-1961-04-1-haiku.yaml`. Scratch copies deleted at the end (C36).

## Copy and offset

The series' own copy, `sources/frus-text/1961-04.json.xz` (JSON, under "docs", keyed by `frus:<volume>/dNN`). Extracted to a scratch directory and read there; not the Drive. The copy gives the document text, its footnotes and its editorial notes, and no page numbers of its own, so the cites take the document number of the printed volume (`history.state.gov` `d<NN>`) and no page offset applies.

## Pages read

All 37 documents of the list, whole, with their footnotes and editorial notes, by date: Apr. 1 (8), Apr. 3 (7), Apr. 4 (8), Apr. 5 (14); the list's own rows give the volume and document of each. Each read once. The list ends with Apr. 5; the editorial notes that tell later dates (V-57, V-58, Apr. 12 to May 4) were read, and the units they date are told in this patch, below.

## Cites held up (C29)

No calendar entry cites any of the 37 documents (a search of `lists/cal` by the documents' `frus:` keys found none), so there were no cites to check. The existing entries the documents bear on were checked against the text: `cal.1961-04-01.soviet-union` (V-53, tel. 2365), `cal.1961-04-01.laos-2` (XXIV-46), `cal.1961-04-01.china-2` (XXII-19 n.2), `cal.1961-04-05.berlin-and-vienna` (XIV-14), `cal.1961-04-05.transition-and-staff-nsc` (XXV-12). The patch adds to them where the document gives more (`add-words`, `primary`, `names`); none is re-dated. Dating discrepancies are flagged with `Check`:

- XXV-12 (Bundy's "Crisis Commanders" memo): printed under Apr. 4 in the heading, Apr. 5 in the entry; the entry keeps Apr. 5 and gets the `Check: the day`.
- V-55: the White House announcement printed "April 31"; flagged (`Check: the day`).
- XX-55: the Under Secretary's identity is not given in the text; flagged in `cal.1961-04-04.congo-5`.
- The Coerr memo (X-82): stamped Apr. 4, headed Apr. 5; flagged in `cal.1961-04-05.cuba-3`.

## New entries

49 `add` ops (the patch's `add` count), on the days of the 37 documents and on Mar. 27, 28, 30 (three units dated by footnotes of the documents: Bowles–Dayal, Rusk–Sarit, McCloy–Gromyko) Apr. 6, 7, 8, 10, 11 (units dated by footnotes of V-55, V-56, XVI-2, XXII-18, XXII-209, XX-56), and Apr. 12, 19, 21, 22 (two), May 2 (units dated by V-57 and V-58, the six the calendar lacked). Each was claimed in the ledger and run through `./bib dupes` alone; `patch-check` reports no error on any of them. The `one event?` and `duplicate of ...?` warnings are the dupes outcomes: a second sitting, a second telegram, or a second item on the same day, each kept distinct. The two Apr. 5 European Community sittings (VII–IX supp. 344 and IX-210) are kept as separate entries from the general entry `cal.1961-04-05.european-community`, which is a journal line.

Day order (C15): the day-order tool (`tools/times/day_order.py`) reads the tree, not the patch, so it does not show the patch's entries. Times were set where the record gives them (the telegram's send time is not the act's time and was not used). `follows:` was set where the sources give the order: `cal.1961-04-05.soviet-union-czechoslovakia` after the Apr. 4 entry (the Department's instruction answers Ravndal's tel. 325); `cal.1961-04-07.soviet-union-czechoslovakia` after the instruction; `cal.1961-04-06.congo-2` after the Apr. 4 Rusk–Home entry; `cal.1961-04-11.soviet-union` after the Apr. 10 Gromyko entry. Other untimed entries were left without `follows:`; the day order of the touched days should be printed again after the merge, since the tool does not read patches.

## Witnesses

Nine rows, all `read: false`: the Dean letter of Mar. 31 (not found); the Chiang letter of Apr. 1 (not printed); Thompson telegrams 2358 and 2362 (not printed, dated `1961-04` as their numbers follow tel. 2354 of Apr. 1); the Mitchell memorandum on rules of engagement (its day is not given in the note; NDU Taylor Papers, Box 12); the Acheson memorandum of Apr. 3 (762.00/4-361); the Home–Rusk memorandum of Apr. 4 (762.00/4-461); Department telegram 277 to Prague (Apr. 5); Ravndal's telegram 333 (Apr. 7, the demarche). Each is cited from the document's own footnote.

## Passed over (C31)

None. The units the editorial notes of V-57 and V-58 date from Apr. 12 to May 4 are told in this patch, each against `./bib dupes`:

- New entries: Rusk's telegram 1722 (`cal.1961-04-12.laos-2`, Apr. 12); the Laos Task Force on the British recommendation (`cal.1961-04-19.laos-8`); Rostow's memorandum on a potential Soviet offensive base (`cal.1961-04-21.cuba-5`); Khrushchev's reply of Apr. 22 (`cal.1961-04-22.cuba-6`); the Department's statement of the same day (`cal.1961-04-22.cuba-7`); the State–CIA report of May 2 (`cal.1961-05-02.cuba-2`).
- Already told, and held up by the entry's own cite: the Apr. 17 landings (`cal.1961-04-17.cuba`, X-112 and others); Khrushchev's letter of Apr. 18 (`cal.1961-04-18.cuba`, X-117); Kennedy's reply of Apr. 18 (`cal.1961-04-18.cuba-2`); the CIA paper of Apr. 26 (`cal.1961-04-26.cuba-2`, X-181); the Interagency Task Force paper of May 4 (`cal.1961-05-04.cuba`, X-202); the Gromyko counterproposal of Apr. 16 (`cal.1961-04-16.laos`, XXIV-135).
- Already told, given the V-57 or V-58 cite by `primary`: the Gromyko–British talk of Apr. 19 (`cal.1961-04-19.laos`).

## Leads (C32)

- Mitchell's memorandum on the rules of engagement (X-78 n.1; NDU, Taylor Papers, Box 12): a witness row is written; the text is not held.
- Chiang's letter of Apr. 1 (XXII-19 n.2): quoted in part; the full text is not printed.
- Thompson telegrams 2358 and 2362 (XXIV-46 n.3): not printed; the Apr. 1 Laos exchange with Roberts (tel. 2366) is in the existing `cal.1961-04-01.laos-2` as a `To check`.
- The Prague telegrams 277 and 333 and the Dean letter of Mar. 31 (XVI-2 n.1–2): the telegrams are paraphrased in the note; the letter was not found.
- SNIE 13-61 (XXII-17): paragraphs printed in part; the rest of the estimate is not in the copy.
- The Acheson memorandum of Apr. 3 (XIV-14 n.2) and the Home–Rusk memorandum of Apr. 4 (XIV-14 n.3): not printed.
- Items named in the documents' notes on the later days of the span (Apr. 6 to 11) are for the readers of those days; none was read here.

## People rows added (sources/people.yaml)

Five: `norman-manley`, `m-s-prokofiev`, `g-v-aleksenko`, `s-v-kaftanov`, `shepard-stone`. The people named in the entries and not on the register are tagged `name:` only where they have a row; the rest are named in `Names:` as written.

## Leave-outs

`python3 tools/daybook/leaveouts.py` run on this note: see the result line below.
