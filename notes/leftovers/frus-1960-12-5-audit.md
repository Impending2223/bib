# Audit of FRUS reading run 1960-12-5 (Dec. 15–19, 1960)

The patch is `inbox/2026-12-03-frus-1960-12-5.yaml`. I read all 32 documents on `notes/frus-reading/1960-12-5.tsv` again, with their source notes and footnotes. I also read the calendar's entries for the days the patch touches, the ledger, and the other open patches. I corrected the patch in place. `./bib patch-check` now shows 0 errors.

## Counts

- Ops checked: all 124 of the reader's ops (119 adds, 4 primaries, 1 gloss edit).
- Adds changed: 46 of the 114 kept. The changes were to wording, length, place, time, `follows`, `name:` tags, `Names:` and notes.
- Adds struck as true duplicates: 5. The Algeria committee vote is patch 12-4's `cal.1960-12-15.africa-algeria-morocco-4`. The guarantors' statement is patch 12-3's `cal.1960-12-07.latin-america-4`. Chiriboga's telegram is the tree's `cal.1960-10-22.latin-america`. The June 29 port-security approval is the tree's `cal.1960-06-11.defense`. The NATO afternoon session belongs in the tree's `cal.1960-12-16.europe-and-the-alliance`.
- Primaries:
  - Struck 1: the doc. 277 primary on the tree's `cal.1960-12-16.europe-and-the-alliance`. Doc. 277 reports the afternoon session, not the terms of Herter's offer, which doc. 276 already holds.
  - Relabeled 1: the doc. 50 primary on `cal.1960-12-14.congo-lumumba` now says what it supports: the offer, quoted, and the refusal, but not the bonuses.
  - Kept 2: `cal.1960-12-02.congo-lumumba`, on the date, and `cal.1960-12-17.congo-lumumba`, now with an `on:` for the two quotations doc. 50 bears.
  - Added 2: EC–23 on the tree's `cal.1960-10-22.latin-america`, for its first clause, and EC–23 on patch 12-3's `cal.1960-12-07.latin-america-4`, for the date.
- The gloss edit on `cal.1960-12-17.congo-lumumba` was checked against doc. 50. Its base, 6f1ccd6c, is still current.
- New adds: 110, all claimed in the ledger under this patch. One of them reuses the id the reader had claimed and released, `cal.1960-12-19.africa-algeria-morocco`.
- Other new ops: 4.
  - Added words on the tree's `cal.1960-12-16.europe-and-the-alliance`: the long-range planning session, with doc. 277 as their source.
  - A names op on the same entry: Home, Green, Spaak.
  - A check on the tree's `cal.1960-06-11.defense`: doc. 281 has the President approve on June 29.
  - Added words on patch 12-4's `cal.1960-12-15.africa-algeria-morocco-4`: the count, 47 to 20, 28 abstaining, from doc. 325.
- Register: one row appended to `sources/people.yaml`, John Bugher.

## Ops on entries that only another open patch adds

- Added words on `cal.1960-12-15.africa-algeria-morocco-4`, which only patch 2026-12-03-frus-1960-12-4 adds. Merge 12-4 before this patch.
- A primary on `cal.1960-12-07.latin-america-4`, which only patch 2026-12-03-frus-1960-12-3 adds. Merge 12-3 before this patch.

## Corrections, by document

- XIV 284–289 (Congo):
  - The deputies' meeting and the tripartite dinner are now placed at Paris.
  - The dinner line is cut to the four ministers' points, and the Stanleyville airport point is added.
  - The Secretary-General's representatives' protest against the College is corrected.
  - A wrong Tshombe tag is removed.
  - The Dec. 16 and 17 Léopoldville lines are rewritten to their cables.
  - Mobutu's statements on a compromise government are entered from XXIII doc. 49.
  - On `cal.1960-12-16.congo`, a Check now notes that XXIII doc. 51 has the Sudan's refusal on Dec. 15, perhaps the same assurance.
- II 259–261 (UN):
  - The line on the reaction to the abstention is cut to about 100 words.
  - Riad is moved out of the Presidency line.
  - Adeel and Fawzi are tagged.
  - The Mission's proposal on Outer Mongolia is added, also: mongolia.
  - The instruction of Dec. 19 is the Department's, with Sisco signing for Herter.
- XIII 325–326 (Algeria):
  - Bohlen's recommendations are restated in the record's terms.
  - Herter's decisions are moved to their own entry, `cal.1960-12-19.africa-algeria-morocco`.
  - The vote is set to the afternoon in New York, after that entry (`follows`).
  - Jones, Satterthwaite and Parsons are tagged.
- V supp. EC–23, EC–24 (Ecuador):
  - Velasco's meeting with Bernbaum is cut to the meeting.
  - The cabinet vote stands alone.
  - Arosemena and Araujo are tagged.
  - A dangling link is removed.
- X pt. 1, 362–363 (Cyprus):
  - The unionist's task is restated.
  - The "primary Greek, Turkish and British interest" is set in the line.
  - One item is dated "By Dec. 17".
  - A Check is added for Chiakalous and Nile.
- XVIII 203 (Japan):
  - The line is rewritten to MacArthur's points.
  - MacArthur, Kishi and Ikeda are tagged.
  - Rusk's talks get their own entry.
- I 268 (Vietnam): the instruction is cut to 114 words; Thuận is taken out of the line and its tags.
- IX 239 (Berlin): the place is set to East Berlin.
- IX 240 (Federal Republic):
  - Adenauer's illness is split out.
  - Blankenhorn is tagged.
- XVI 490–491 (Laos):
  - The staff meeting holds Hare's draft reply.
  - The clearance with Dillon stands alone.
  - "By Dec. 17" replaces a wrong day.
  - The Dulles paper is split from Goodpaster's report.
  - The Dec. 22 answer no longer names the telegram that carried it.
- III supp. 608 (peaceful uses): the transmittal line is rewritten with the report's figures, and the September and July lines are completed from the report.
- III supp. 281–282 (defense, space): both briefing-note lines are rewritten to about 100 words.
- VI 623 (Cuba), XV 272 (South Asia), XV 574 (Thailand) and X pt. 2, 176 (Yugoslavia) are trimmed. For Thailand, "no action" is moved to the note.

## Added entries, by document

- III supp. 608: 66 entries. Each is a dated act or a scheduled act in Lay's progress report on peaceful uses, dated by the report (R15a). They include the agreements that came into force or lapsed, the grants, the exhibits, the Euratom and OEEC acts, the Savannah's calls, the IAEA conferences, and the U.S. power plants scheduled for 1961–63. The report's own judgments on the future (U.S. capacity above 1,000,000 kilowatts by 1964, at least $2 billion for the Government's power program in the 1960s) are now in the transmittal line, `cal.1960-12-16.foreign-aid`, with their paragraphs, ¶¶54 and 57; Euratom's forecast is its own entry, `cal.1960-12-16.european-community-4`. To keep the line near 100 words, the IAEA Board's January meeting comes out of it; it has its own entry, `cal.1961-01.foreign-aid`.
- IX 240: 10 entries. Adenauer's illness, the ambassadorial changes of October and the November speculation, Blankenhorn's return, Grewe's wish on the GDR decrees, the U.S. views on the interzonal talks, Leopold's report, Grewe's leaving on Dec. 18, the Embassy's report of Dec. 15, and the press criticism.
- XIV 288: 7 entries, the events Dulles reported to the NSC on Dec. 20, each dated "By Dec. 20". Patch 12-6's `cal.1960-12-20.congo` is the briefing itself. Doc. 288 is the same Dulles briefing that 12-6 enters, so the reader was right to drop its own.
- XVIII 203: 7 entries. Rusk's talks, Ikeda's press conference in July, Kosaka's restatement, the Okinawa resolution, the "ICA" candidacy, the Fuji–McNair sit-ins, and Kosaka's proposal.
- IX 240 and X pt. 2, 176: 3 Yugoslav entries. Harcourt's confirmation, the request to Bonn, and the BIS in January.
- Doc. 259: 2 entries, Ali Sastroamidjojo's candidacy as reported, and the February 1961 announcement.
- Doc. 285: 2 entries, Merchant's concern and the Kamina and Kitona departures of Jan. 1.
- Doc. 287: 2 entries, the Conciliation Commission and Songolo.
- XVI 491: 2 entries, Goodpaster's report and the Dulles paper.
- I 268: 2 entries, Mẫu and the press complaint.
- Doc. 260: 1 entry, George.
- Doc. 281: 1 entry, the 1961 detection device.
- XIII 325: 1 entry, Herter's decisions of Dec. 19.
- EC–24: 3 entries, Velasco in private, Araujo, Velasco in public.
- XXIII 49: 1 entry, Mobutu on Parliament.

## Duplicate flags at the merge

Every remaining patch-check flag ("a duplicate of …?" or "one event?") pairs distinct events that share a day and a thread. The merge should settle each with `--take keep`. These include:

- the peaceful-uses entries against one another and against the tree's foreign-aid entries of Feb. 29, June 30 and July 1;
- the Dec. 16 Laos entries against the tree's Vientiane and Cambodia entries;
- `cal.1960-12-17.congo-lumumba-2`, the CIA message, against the tree's Devlin cable;
- the Dec. 19 space briefing against Mercury-Redstone;
- `cal.1960-12-06.vietnam`, the suppressed journal, against patch 12-2's Dec. 6 entries.

Entries in other patches that look close but are distinct:

- patch 12-3's `cal.1960-12-09.latin-america-4`, the Brazilian appeal, against the Quito demonstrations;
- patch 12-6's `cal.1960-12-20.congo` and `-12`, against the seven "By Dec. 20" events;
- patch 12-1's `cal.1960-12-15.europe-and-the-alliance-8` and `-9`, Herter and Couve at dinner, which are other talks than the Congo dinner;
- patch 12-7's `cal.1960-12-16.laos-9`.
- entries patch 12-4 and patch 12-2 claimed while this audit ran: `cal.1960-12-08.congo-5`, `cal.1960-12-09.congo-4`, `cal.1960-12-14.congo-13` to `-16`, `cal.1960-12-20.congo-15` and `cal.1960-12-14.latin-america-2`. None of them is an event this patch adds.

## The reader's four points

- The Dec. 20 Dulles briefing is patch 12-6's `cal.1960-12-20.congo`: the same NSC meeting, citing the same doc. 288. Confirmed.
- The Nov. 7 NSC meeting stays unlinked in the Dec. 19 briefing line, because `cal.1960-11-07.space` is only in patch 11-2. Link it after that merge. The U.S. note to the Soviets on Laos is in the same position: it is only in patch 12-4, as `cal.1960-12-17.laos`.
- Arosemena: the register refuses a row because `sources/frus-names/persons.json` already holds him, as `arosemena-monroy-carlos-julio`, and a register row may not repeat a person another source holds (`lives.py`). His name already has an entry. The patch now tags `name:arosemena-monroy-carlos-julio` on the cabinet-vote entry, and its Names line carries him.
- IX doc. 241 is an editorial note on talks of December 1957 to July 1958. That is before the span opens (R1), not R18. Nothing is entered.

## What waits, and on what

- 158 of the patch's entries end in a Check. Most are the day of an act that the report dates only by its own date (R15a), or whether a scheduled act took place. They wait on the records the notes name, and for the peaceful-uses entries on the AEC's annual reports.
- Some Checks ask who someone is: Harcourt; Chiakalous and Nile at Nicosia; the man Mobutu spoke to; the members of the Conciliation Commission.
- Some Checks ask about a body or an act: the body the Japan telegram calls "ICA" (perhaps the International Court of Justice); the day of the Sudanese assurance, against XXIII doc. 51; the clearance of the Laos reply; the terms of Herter's letter to Boun Oum.
- XVIII 203 reviews Kishi's twelve grievances of 1957 and what the United States did about them. That review is the telegram's own matter, and it is in the telegram's line. The acts it recounts are of 1957–59, before the span opens on Jan. 6, 1960 (R1), except three: the new treaty and the Bonin compensation bill, which the tree holds in January 1960, and the turmoil of May and June, which it also holds. The candidacy "ICA" and Ikeda's July press conference are entered.
- Four lines run 113–118 words: the tripartite dinner (four ministers), Wadsworth's request (the draft paragraph by paragraph), Bohlen's recommendations (five votes), and Dillon's instruction to Durbrow (the list of reforms). Each record gives that many separate points, and none is color.
- Nothing in the brief was disregarded under R0.
