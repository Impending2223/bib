# FRUS 1964–68, Mar. 1–7, 1966 (frus-1966-03-1, Haiku reader, Dec. 22, 2026)

Patch: `inbox/2026-12-22-frus-1966-03-1-haiku.yaml` (87 add ops, every id claimed in the ledger under `frus-1966-03-1-haiku`). Witnesses: `inbox/witnesses/2026-12-22-frus-1966-03-1-haiku.yaml` (37 cards).

## Copy and pages

The FRUS copy is the text file `/tmp/claude-0/s/530152238032/scratchpad/readers/texts/1966-03-1.txt`, 42 documents, read through. Citations give the FRUS volume and document number, with the archive and file the document names. Telegram times are as the documents give them (Z for Greenwich; Washington times taken as Eastern standard time, since US daylight time began in late April 1966).

`./bib patch-check` on the patch: 0 errors, 68 warnings. The warnings are for the merger:

- "one event?" (same day, same thread): the transition-and-staff group of Mar. 1–7 (Komer, Taylor, Raborn, Rostow, Harriman), the Africa group of Mar. 3–8, the Holt and Johnson group of Mar. 4–8, the Laos napalm pair, and the France circulars. Each is a separate act in its document; none is a copy of another.
- "a duplicate of ... at the merge": the merge's flag, from the `./bib dupes` scores. The pairs scoring 5 or more, and the judgement on each:
  - cal.1966-03-07.africa and cal.1966-03-07.africa-2 (6.32): the Africa memorandum and the resignation are one day's business; to be read against each other at the merge (a `perhaps:` pair if the merger cannot settle it).
  - cal.1966-03-07.france-2 and cal.1966-03-07.europe-and-the-alliance (6.95): not read against each other here; the merger should compare the two sources.
  - cal.1966-03-01.transition-and-staff-5 and the Mar. 1 state-directive and taylor-vn-director entries: three documents of one day's staffing, each with its own act (the Valenti memo, the final draft, the Taylor view); distinct.
  - cal.1966-03-02.france-4, french-nato-action, and cal.1966-03-03.france-4, lucet-ball: the circular (Mar. 2), the Ball memorandum (Mar. 2), Bohlen's reply (Mar. 3), and Ball's call on Lucet (Mar. 3). Distinct acts.
  - cal.1966-03-04.vietnam-force-levels and cal.1966-03-06.vietnam-force-levels, cal.1966-03-08.vietnam-force-levels-2, cal.1966-03-08.vietnam-force-levels: a letter, a reply, a welcome and an announcement. Distinct.
  - cal.1966-03-23.laos-4 and cal.1966-03-25.laos-2 (6.56): the Rusk message of Mar. 23 and the Souvanna meeting of Mar. 25. Distinct in date; the merger should keep both.
  - cal.1966-04-01.transition-and-staff-2 and cal.1966-03-31.transition-and-staff (8.30): the newspaper's report and the staffing of Mar. 31. To be checked at the merge.
- Untagged names (about 30 warnings): a surname in the text whose person is tagged elsewhere in the thread (Holt, Fowler, Connor, Crockett, Rusk, Holt, Johnson, Poage, Ma, Sullivan, Subramaniam, Mrs. Gandhi, General Sukendro, Secretary Loy). These are for the people rows and the `names` op at the merge; none blocks.

## People rows

Added to `sources/people.yaml` in this clone (uncommitted): Georgios Papadopoulos, Grigorios Spandidakis, Kostas Papadopoulos, Dimitrios Stamatelopoulos, Michail Roufogalis (Greece), and Rick Haynes (US). Existing rows used for Sukarno, Subandrio, the Shah (`pahlavi-mohammed-reza`), Raborn (`raborn-william-f-jr`), and Wheeler (`wheeler-earle`).

## Facts corrected while entering

- The telegram of the Congo (944.1) names "Lelyfeld" for the article; the entry keeps the document's spelling and gives the writer's name in the note.
- The Syria circular (1677) is at 10:08 p.m. Washington time; the entry gives 03:08Z the next day.
- The Ghana circular number (1637) is in the note, not the line.
- The Chalfont briefing: the telegram's 2116Z is the time of the report, not of the briefing; the entry is marked `time_approx`.
- The Iran speech: the telegram gives 1250Z for its report; the speech was earlier on Mar. 2.

## Passed over

None.

## Leads

The entries marked "Check" in the patch, to be verified against the next source or the owner's copy:

- cal.1966-03-31.transition-and-staff-2: the Public Papers for the news conference (the note cites 1965, Book I, pp. 384–392, for a 1966 event).
- cal.1966-04-04.transition-and-staff: the day.
- cal.1966-03-11.foreign-aid-2: that it took place as announced.
- cal.1966-03-14.laos-2 and cal.1966-03-23.laos-4: who General Ma is (the RLAF commander named in the telegram).
- cal.1966-03-04.india-and-china-food-3: the full names of Subramaniam, Kamaraj and Poage.
- cal.1966-03-02.indonesia-2: that Sukendro's row is the General of this remark.
- cal.1966-03-04.transition-and-staff-8: the Taylor memorandum of Mar.
- cal.1966-03-02.vietnam-6: the day of each item.
- cal.1966-03-02.middle-east-iran-arms-3: the day of the speech (the telegram reports it, Mar. 2 Tehran time).
- cal.1966-03-08.vietnam-force-levels: that it was announced as planned.
- cal.1966-03-05.latin-america-guatemala-2 and cal.1966-03-06.latin-america-guatemala-2: the returns, and whether any candidate won an absolute majority.
- cal.1966-03-07.greece-2: the Palace contact named as an aide to the King.
- cal.1966-03-07.transition-and-staff-9: the meeting with Ball set for Mar.
- cal.1966-03-09.transition-and-staff-2: the Bureau's summary of the meeting, in Mosher and Harr.
- cal.1966-03-11.transition-and-staff-2: that the meeting took place; no other record has been found.
- cal.1966-03-03.congo-3: Litho and Mulamba (the names as the telegram gives them).
- cal.1966-03-03.congo-4: the termination date (the memorandum reads "effective 30 June 1965 [1966?]").
- cal.1966-03-07.syria: that they were delivered on Mar. 7.

## Pairing at the merge (merger, Dec. 23, 2026)

All 87 `add`s told units the Sonnet reader's entries or the tree's already tell: taken out of the patch, their ledger claims released; what they had and those entries had not is in the patch as `add-words`, `check`, `to-check` and `names`. The ids named above are therefore not entries. The witness file is unchanged (its rows name no entry).

Read against the text (`1966-03-1.txt`) and not carried over: XIII, doc. 138, "I have called Rusk; you follow up with Ball and Leddy" and "Komer/Bator should instruct State" are choices Bator offers at the foot of his memorandum, not pencilled instructions of the President (n.2: none marked). XXXIII, doc. 62, n.1: the meeting that did not take place is the planned discussion with the Secretary, not Ball's 3:30 p.m. meeting of Mar. 7. XI, doc. 122 (cabled Mar. 3) reports the same briefing of Mar. 2.
