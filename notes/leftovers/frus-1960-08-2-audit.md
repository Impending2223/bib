# FRUS documents of Aug. 4–10, 1960 (list 2): the audit

The patch audited is `inbox/2026-12-02-frus-1960-08-2.yaml`, corrected in place. I read all 26 documents of `notes/frus-reading/1960-08-2.tsv` again, whole, with their source notes and footnotes (from `sources/frus-text/1960-08.json.xz`), and the tree's entries they touch (`cal.1960-08-05.congo-3`, `cal.1960-08-06.congo-3`, the Aug. 6 Congo entries, `cal.1960-08-02.europe-and-the-alliance-turkey`). I compared every add with the tree's entries of its day, the ledger, and the open patches of lists 1 and 3 (lists 4 to 6 had no patch yet).

## Counts

- Ops the reader wrote: 67 (65 adds, an `add-words`, a `primary`).
- Held as written: 37 adds, the `add-words` and the `primary`.
- Corrected: 28 adds (the lines below; forward pointers; names, tags and fields).
- Struck: none.
- Added: 27 new entries, each claimed in the ledger under `2026-12-02-frus-1960-08-2`.
- The patch now holds 94 ops: 92 adds, 1 `add-words`, 1 `primary`.
- `./bib patch-check`: 2 errors, 94 warnings. The 2 errors are the two pointers the reader asked for (below), which name entries list 1's patch adds; they clear when list 1 is merged. No other error.

## The two pointers to list 1

As the reader's note asked, `cal.1960-08-09.europe-and-the-alliance-france` (de Gaulle's answer) now has "See [[cal.1960-08-02.europe-and-the-alliance-france-2]]" (Eisenhower's letter of Aug. 2), and `cal.1960-08-05.congo-5` (Nkrumah's answer) has "See [[cal.1960-08-02.congo-3]]" (Eisenhower's message of Aug. 2), in place of a forward pointer to Aug. 6. Both target entries are in list 1's patch and are not yet in the tree, so `patch-check` cannot test these pointers until list 1 is merged: it reports each as an error now. Merge list 1 first, then list 2.

## Duplicates

None found. Every duplicate flag `patch-check` prints (94 warnings, nearly all of them such flags) is a distinct act on a day that holds other entries of its thread: Aug. 4 Congo (Burden's letter, the instruction to Canup, Linner's two Katanga meetings, against the tree's Hammarskjöld reply and Bunche's departure), Aug. 5 and 6 Congo, Iran on Aug. 4 (the tree's entry is Herter to Ben Gurion), Korea on Aug. 8 (the tree's entry is the new Assembly), Africa on July 19 (the tree's entry is an estimate on South Africa), Latin America on July 5, 23 and 26 and Aug. 16 (the tree's Aug. 16 entry is the San José meeting, not the delivery of Frondizi's letter). At the merge, `--take keep` for each. Burden's talk with Wigny of Aug. 4 is list 1's `cal.1960-08-04.congo-7`; this patch's `cal.1960-08-04.congo-3` (Burden's letter to Herter) is a different act.

## Long lines cut

Twenty-two lines of 112 to 144 words were cut to 85–110: the Shah and Wailes's comment; Burden's letter; the instruction to Canup; Bartlett's letter on Nepal; Herter on Food for Peace; Rubottom to Willauer; Herter on the Ivory Coast; Nkrumah's letter; the instruction to the UN Mission; Lodge and Hammarskjöld; State to Seoul; Lightner's letter; Eisenhower to Macmillan on Cuba; MacArthur on Japan; the Panama call; de Gaulle's letter; Eisenhower's memorandum for the files; the estimate on Sino-Soviet relations; Lansdale to Kent; Betancourt's meeting; the OCB on Iraq.

## Corrections of substance

- Rubottom to Willauer: the reader's Check said the letter dates Escalante's talk with State and the DLF Aug. 14; the letter says Aug. 1. The Check is struck, and the talk is entered on its day (`cal.1960-08-01.latin-america-3`).
- Eisenhower's message to Gürsel: its delivery on Aug. 5 taken out of the Aug. 4 line and entered as its own act. Touré's message: its delivery by Guinea's Chargé likewise.
- Eisenhower's memorandum for the files of Aug. 10: the talk with Herter it records and the memorandum written after it are separate acts (R8a): the talk is the new `cal.1960-08-10.europe-and-the-alliance-france-2`, the memorandum follows it.
- Paarlberg's memorandum: the Tariff Commission's finding is the Commission's own act, entered apart (`cal.1960-08-09.trade-2`), the memorandum after it.
- The Panama call: Eisenhower's talk with Farland that came before it is entered apart (`cal.1960-08-09.latin-america-panama-2`), the call after it.
- Lodge and Hammarskjöld: Hammarskjöld's word of "systematic action by Soviet agents" against the UN added.
- `cal.1960-08-07.cuba` (the pastoral letter) now follows the Cathedral protest, by the letter's "has been followed by".
- Forward pointers taken out: Burden's letter of Aug. 4 pointed to Aug. 5, Nkrumah's letter of Aug. 5 to Aug. 6.
- Notes: Nkrumah's letter of July 26 is in the Eisenhower Library, not the Department's files; Lansdale's memorandum is in the Washington National Records Center, not the Department; "the President initials the copy" and the copy of Lansdale's memorandum to Irwin, both covering acts, taken out of the lines.
- Tags added where the line names a person with a name entry: Ulbricht, Gizenga, Winzer, Benson, Betancourt, Frondizi. Places: Washington on the press stories of Aug. 2; `ok:fields-place` on eight entries whose named place is not where the act was done.

## Entries added

The reader passed over as leads several items the documents report without a day ("recent", "now", "this week"). Under R15a they are dated by the report, and under R0 nothing a source in hand dates is a lead, so I entered them:

- Berlin (IX, doc. 206): the Western note to Moscow on the Bundeswehr, Aug. 8, from which the French had two sentences struck; Lincoln White's statement of Aug. 2 on the Potsdam agreement; the press stories of the same day that the Department thought Khrushchev was not bluffing; the UPI story and the intelligence official's denial; Ulbricht's talks with Khrushchev; the intelligence report quoting Winzer.
- Cuba (VI, doc. 573): the Havana Cathedral protest ("Cuba, Yes; Communism, No"), by Aug. 7; the students' opposition to the seizure of the University of Havana, by Aug. 8.
- Japan (XVIII, doc. 197): leftist agitation over the *Grayback* incident curtailed, by Aug. 9.
- Food for Peace (IV, doc. 127): Benson's tour of Europe and the Middle East, by Aug. 5.
- Venezuela (V supp., VE–46): Betancourt's statements to Juan de Onis, *New York Times*, July 23.
- The Congo (XIV, docs. 161, 166, 167): Burden's return to Brussels, Aug. 3; Lumumba's order to Gizenga to fire Bomboko and Kanza, by Aug. 2; Hammarskjöld to the U.S. Chargé on Katanga, "brutal", by Aug. 7; his move of Friday, Aug. 5, to call the Security Council; the delivery of Touré's message, by Aug. 8.
- Costa Rica (V supp., CR–25): Escalante's talk with State and the DLF, Aug. 1; his word that the Juntas Rurales loan would not be renewed, by July 26; the World Bank's letters on the Plan Vial, Mar. 2 and by July 5; Alvaro Castro's word to the Export-Import Bank, by Apr. 7.
- Others: the delivery of Eisenhower's message to Gürsel, Aug. 5; the Tariff Commission's finding, by Aug. 9; the end of Harrington's tenure in Panama, July 14; the delivery of Frondizi's letter, Aug. 16; and the two acts split from the Panama call and the memorandum for the files.

The reader's other passed-over items stand: Eisenhower's request of November 1959 to the Tariff Commission and Dillon's talk with Gbedemah of Oct. 6, 1959, are outside the span (R1); the Department's draft under Merchant's memorandum of Aug. 6, and the signed original of de Gaulle's letter sent to Goodpaster, are covering papers (R18).

## What waits

- The two pointers above wait on list 1's merge.
- List 3's patch has `add-words` on this patch's `cal.1960-08-09.europe-and-the-alliance-turkey` and `cal.1960-08-09.europe-and-the-alliance-france` (the reader's note): merge list 2 before list 3.
- Nothing in this patch names an entry that only list 3 adds.
