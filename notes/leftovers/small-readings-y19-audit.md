# Small readings, part Y19: the audit

Auditor: Claude (Opus), Dec. 10, 2026. Patch audited and corrected in place: `inbox/2026-12-10-small-readings-y19.yaml` (`./bib patch-check`: 0 errors, 3 warnings, the usual "one event?" and "duplicate" flags on Laos years). Held ops corrected in place: `inbox/held/2026-12-10-small-readings-y19-held.yaml` (0 errors). Witness file unchanged: `inbox/witnesses/2026-12-10-small-readings-y19.yaml`. Reader's note: `notes/leftovers/small-readings-y19.md`. Source: the Hammarskjöld papers on Laos, Royal Library, Stockholm, read at `weburn.kb.se/handskrifter/55N/00435155N,70000NN.pdf`. Rulings applied: 114 as amended Dec. 10, 121, 172.

## What I checked

- I read again, as page images, every page the patch and the held file cite: 554/49 file pp. 3 to 7 (cables 286, 285, 275, 281), 22 (UNAFE 803), 49, 50, 54, 58 and 67 (cables 170, 163, 155, 147, 127); 554/12 file pp. 26 and 28 (*Lao Presse*, Nov. 12, 1959, F-4 and G-2); 554/37 file pp. 45 and 52 (printed 42 and 49); 554/4 file pp. 25 and 26 (printed 14 and 15, the scan upside down); 554/36 file p. 9 (the Presidency's correction of Dec. 7, 1959).
- I checked each new entry against the day, the month, the year and the thread in the tree and the ledger, and against the open patches on these boxes (Y7, Y9, Y10, Y12 to Y18, Y20, Y21 and its held file, W3, W4). No duplicate. Y14's audit struck its own `cal.1960-01.steel` (the Taylor board) and released the claim; this patch's `cal.1960-01.steel` is a different act (the NLRB vote), claimed afresh, and the id was never in the tree.
- I checked the reader's "nothing" for 554/48 and 553/44 by a search of their text layers for 1960, 1961, the months and forward words. Nothing of 1960 came up. A search is not a reading; both files wait for a reader (below).
- R25c: no op adds an entry to a day; the words added name acts of 1959. No `follows` is needed.
- Names and tags: every person the corrected lines name has a key (`carl-j-jakhelln`, `j-f-engers` in the register; `dejean-maurice`, `firyubin-nikolai-pavlovich`, `tuomioja-sakari-severi` from FRUS). No row added to `sources/people.yaml` (ruling 172: none was missing).

## The day the special powers were granted

- Settled: Jan. 14, 1959. The State Department's *The Situation in Laos* (Sept. 1959) says the Assembly met in extraordinary session on Jan. 12 (printed p. 14) and granted the powers on Jan. 14, for twelve months (printed p. 15). FRUS 1958–60, XVI, doc. 205 (an editorial note from the Embassy's telegrams of Jan. 12 and 14) says the same: Phoui spoke to the special session on Jan. 12, and the Assembly approved the powers on Jan. 14. The Presidency's correction of Dec. 7, 1959 says "accordés le 12 Janvier", the day the session opened.
- So the held `check` on `cal.1960-01-13.laos-4` became an `add-words`: the Assembly granted the powers on Jan. 14, 1959, at the session it opened on Jan. 12, the day the correction gives. Y12's `primary` on that entry keeps the correction's reading in its parenthetical; the two now stand side by side, explained.
- FRUS doc. 205 is a record the reader did not read. I read it only to settle the day, as my brief asked. If the session holds that to the rule that an audit makes no first reading, a Sonnet reader should read doc. 205 first.

## Changes, op by op (main patch)

- `cal.1960-01.steel` (new). The line said the steelworkers "went back to work" under the order of Nov. 7; the page says the order enjoined them to go back. The line now says so. Added `also: [labor-disputes]`, as the tree's steel entries of Jan. 4 have. The second Check now points back to the settlement of Jan. 4 by its link.
- `cal.1961.laos-3` (new). The line was wrong. It had the section "to be finished by the end of the 1960–61 dry season" and Hammarskjöld doubting it. Para. 143 (printed p. 42) says it is doubtful that the section can be finished before the end of that dry season; the doubt is the report's, not Hammarskjöld's. The line now says that, and that the Ministry of Public Works began the work lately, helped by the Army Engineers, as a Chantier National. "North–south road" came out: para. 143 does not say it.
- `cal.1960.laos-7` (new). Para. 144 says the funds "will make it possible" to do the works; the line now says "will allow", not "are to". The line now names Hammarskjöld, whom the Names sentence and the tags already named. `place: vientiane` came out: Vientiane is the road's end, not the place of the act; the entry takes `ok:fields-place`.
- `cal.1960-03-23.europe-and-the-alliance-france` (`add-words`). The page says Dejean was received "hier", the same "hier" as de Gaulle's press conference, in a Moscow dispatch printed Nov. 12. The reader wrote Nov. 11, which the page does not give. The words now give November 1959, and a new `check` asks the day. Firyubin is Deputy Foreign Minister on the page; the words say so. The family: "at least part of his family, Mme Khrushchev among them", as the page has it.
- `cal.1960-01-01.laos-7` (`add-words`). The words now add Phoui's answer to the King, which is in cable 286 and which the reader's words lacked: the Government came from the Assembly and could not admit an error on its behalf, the less so with the Assembly not sitting. They also say the account was given on the morning of Dec. 31 ("this morning"). The cable's own sheet is file p. 4; p. 3 is a second copy under the file's slip. The reader's second `check` on this entry came out: it asked the same question as the entry's own Check ("the day of the demand the American Ambassador reports"), which stands.
- `cal.1960-01-02.laos-2` (`check`). Rewritten in plain order, each cable with its own page. Cable 281 says Phoui was expected to bow "tonight", so "that night". The reader's "Eisenhower synopsis" is the tree's `cal.1960-01-06.laos-4` (FRUS 1958–60, XVI, doc. 321); the Check now names the record, in words, since a note does not link forward.
- `cal.1960-01-01.laos-4` (`add-words`). Kept, with "Jakhelln reports", and Jakhelln named and tagged. Cable 281 is addressed to Cordier as an information copy of the cable to Hammarskjöld at Lagos; the cite now says so.
- `cal.1960-01-01.laos-6` and `cal.1960-01-02.laos-15` (`add-words`): struck. They put the same sentence on Katay's death into two more entries. Both entries already point back to `cal.1960-01-01.laos-4`, the event's first entry, which now carries the cable (R17, R29). Ruling 121 is met there.

## Changes, op by op (held file)

- `cal.1960-02-18.united-nations` (Y7's). The words said "The appointment follows Tuomioja's recommendation". The page gives the recommendation, not that the appointment came from it; Hammarskjöld had planned a co-ordinator by Dec. 1, 1959 (Y12's `cal.1960-02.laos-4`). The words now say only that the report of Dec. 11 had recommended the appointment. The cite now gives the printed page, 49.
- `cal.1960-04-03.laos` (Y14's). The `variant` and the `check` came out. Khamphan's word of Nov. 25, 1959 is not another reading of the elections' day; it is an earlier statement of intent, before the Government's decision of Dec. 4. Under ruling 121 it is named in the entry by an `add-words`, with Khamphan and Engers named and tagged. The witness row `x.1959-11-25.engers-to-hammarskjold-unafe-803` stays registered; no op now cites it by `via`.
- `cal.1960-01-13.laos-4` (Y14's). The `check` became the `add-words` above.
- `cal.1960-02.laos-2` (Y14's). The `check` named no detail to verify; it told the trial's earlier postponements. Under ruling 121 those are named in the entry, by an `add-words` citing cables 147, 155 and 170. Cable 147 gives the Minister of Justice's communiqué putting off the criminal court's session due Oct. 26; cable 155, the Ministry's announcement of Oct. 26 that the trial of Souphanouvong and his collaborators would open Nov. 2; cable 170, the postponement of Nov. 3 for two to four weeks.

## For the merger

- The main patch can merge at once. `./bib resolve cal.1961.laos-3 --take keep`: it is a distinct act from `cal.1961.laos` and `cal.1961.laos-2`.
- The held file merges after Y7 and Y14 (its ops touch only their entries). Each op, once they have merged: the `add-words` and `names` on `cal.1960-02-18.united-nations` apply as they stand; the `add-words` and `names` on `cal.1960-04-03.laos` apply as they stand; the `add-words` on `cal.1960-01-13.laos-4` applies as it stands, after Y12's `primary` there if Y12 merges first (the order of the note's sentences does not matter); the `add-words` on `cal.1960-02.laos-2` applies as it stands. No op names words in a line, so none can miss its anchor. Y12's ops on the same ids do not repeat these words.
- No combine is proposed.

## Waiting for a Sonnet reader

- 554/49 file pp. 101 to 115, 119 to 139, 143 to 163 and 167 to 181. The reader read them only by a poor text layer; the pages it saw as images were 92 to 100, 116 to 118, 140 to 142, 164 to 166 and 182. The pages not seen as images are not read.
- 554/48 (91 pp.) and 553/44 (292 pp.), whole, line by line. The reader read their page heads and searched their text; that is not a reading. A reader looks for acts of 1960 and after, and for acts of 1959 that an entry of the span recounts (ruling 121). 554/48 holds other matters too (Kashmir among them).
- 554/12 file p. 27 (*Lao Presse*, Nov. 12, 1959, at G-1), seen in passing: Japan's decision to buy 200 F-104s, and military experts' estimate that Japan will have 1,200 to 1,300 aircraft by 1964 at the latest, perhaps from the end of 1960. Y14's reader read 554/12 and did not enter it; a forecast dated by its report is an entry (R5, R15a). It waits for a reader: a page not yet read by this audit, which makes no first reading.
- FRUS 1958–60, XVI, doc. 205, if the session holds the rule strictly (above).

## Disregarded under R0

- The reader's note leaves the unread sheets of 554/49 "for an Opus audit if one wants them". An audit makes no first reading; they wait for a Sonnet reader.
- Nothing in my brief narrowed the work.
