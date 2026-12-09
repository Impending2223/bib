# Audit of the Sonnet reader's patch, sample 1 (FRUS 1958–60, documents of Dec. 7–10, 1960)

I audited the copy `notes/trial/sample-1/sonnet.yaml` (the reader's patch as handed in) against the 32 documents its note and brief list, and mended it in place. R0 governed: every dated event in the documents was weighed as an entry.

## What I read

The runner, the audit brief, the reader's brief, the guides on changing, entries and reading a copy, the reader's note `notes/leftovers/frus-1960-12-3.md`, the batch brief and the document list. Every document the patch cites, from the FRUS text in `sources/frus-text/`: 142, EC–22, VE–52, VE–53, 619, 128, 39, 40, 41, 278, 476, 477, 478, 261, 262, 264, 263, 129, 335, 300, 279, 480, 481, 482, 157, 130, 131, 332, 383, 88, HO–22, DR–30. Each was read whole and each op compared with it word by word. For every date I listed the calendar entries already in the tree and searched for the same event.

## Counts

- Ops checked: 124 (112 add, 9 primary, 2 edit, 1 check).
- Changed: 75 entries (c, n, name tags, fields or follows), the 2 edit bases, and 2 primaries added.
- Struck: 2 adds.
- Added: 30 adds (one of them re-enters a struck one), and 2 primaries.
- The patch now holds 154 ops: 140 add, 11 primary, 2 edit, 1 check.

## Struck

- `cal.1960-12-07.transition-and-staff-nsc`: Lay's memorandum of Dec. 7 only transmits "The Military Program" (R18). The meeting entry already cites it.
- `cal.1960-12-08.africa-2`: Herter's word to Caccia is dated by Macmillan's letter of the morning of Dec. 9, so it is "By Dec. 9" (R15a), not Dec. 8 by inference. Re-entered as `cal.1960-12-09.africa-20`; the id was never claimed, so the change breaks nothing. The President's decision, known only by Herter's word, is a second event (R17), entered as `cal.1960-12-09.africa-21`.

## Main findings in the reader's work

- Document form and number in the line, against R8a and ruling 114: telegram, despatch, memorandum, instruction, Action and NSC numbers. Removed throughout, from cables, the Austria paper and the Korea and defense lines.
- Cable entries holding several events (R17). `laos-2` held about a dozen separate acts in 184 words; the Dec. 7 and Dec. 9 Laos cables, the Dec. 8 Congo note, the Dec. 9 Cambodia memorandum and the NSC Planning Board's revision of NSC 6021 were split. 22 new entries come from these splits.
- Errors of fact: the Saigon hour (7 p.m. is 11:00Z, since Saigon was UTC+8 in Dec. 1960, not 12:00Z); the Vientiane zone (Asia/Vientiane, not Asia/Bangkok); the Cambodia aid answer (the United States agreed to be guided by Cambodia's proposals, not the reverse); the Hound Dog unreliability (White's, not Gray's); "apparently at Strategic Air Command" (the record says "apparently concerned"); "at the end of Sihanouk's visit" (not in the record); the Bangkok telegram's content (an inference); the Lansdale message (from Washington to Felt at Pearl Harbor); Scott wrote to Hager.
- "Made public:" on acts that were public at the time (speeches, communiqués, public tours); removed.
- `follows` resting on serial numbers alone (R25c): removed on the Congo, Cambodia and Dec. 17 NSC entries.
- Names and `name:` tags: persons in `c` missing from Names, and persons in Names (covering-memorandum signers, drafters) not in `c`. Corrected, with tags.
- Entries over the 100-word measure were cut to the substance and figures: `defense-2`, `congo-2`, `laos-3`, `europe-and-the-alliance` (the Austria paper), the Dominican Republic request.
- Time fields: telegram hours in `n` that are not the act's time are tagged `ok:fields-time`.

## The items the reader's report asked me to check

- The NSC 469th meeting parent with its parts, and the two edits. Both set `part_of`; the tree already has both fields. I refreshed the bases (`cal.1960-12-08.europe-and-the-alliance` 15a3198c, `cal.1960-12-08.middle-east` 9e13a7e7) and wrote `follows` in the middle-east edit as a list. `follows` there rests on the record's order of items, not on serial numbers.
- The primaries on entries only other patches add (`cal.1960-12-13.trade`, `cal.1960-12-14.trade-2`, `cal.1960-12-08.korea`): sound. Each states what the document says of the event and carries the link.
- The Check on `cal.1960-10-22.latin-america`: sound. Herter's reply of Dec. 7 acknowledges a telegram of Oct. 23. The primary on the same entry gives the same.
- The "By" dates: each is the report's day (R15a) with "Check: the day". Herter's word to Caccia is now "By Dec. 9" instead of Dec. 8.
- The Dec. 9 staff meeting's approval of a telegram sent Dec. 8: kept, with `follows` on the telegram (`laos-3`); the note places the approval after the telegram, and the approval is the meeting's own act.
- Doc. 41: nothing to enter. Every event in it is in 1958, before the span (R1).

## Duplicates

- The patch's own entries are in `lists/` and were not counted as duplicates.
- `cal.1960-12-02.defense`: the JCS approval of SIOP-62 is also a clause of the tree's `cal.1960-12-01.defense`. I keep this entry; the clause belongs here and is named for removal there.
- `cal.1960-12-17.transition-and-staff-nsc` and the tree's `cal.1960-12-17.europe-and-the-alliance` (Actions 2336 and 2340): different approvals on the same day; distinct (`--take keep`).
- `cal.1960-12-09.africa-3` against the tree's `cal.1960-12-09.africa-7`: the same call; the tree's has the 6:15 p.m. hour from another record. This patch's document says only "that evening". Keep `africa-3`; the entries may be combined at the merge.
- The flags that patch-check prints on my new entries (`laos-20` to `laos-35`, `congo-20`, `congo-21`, `cambodia-20` to `-23`, `africa-20`, `africa-21`, `vietnam-4`, `space-20`, `latin-america-6`, `korea-2`, `defense-7`, `defense-8`): distinct events of one thread and day, each its own act; `--take keep` on each. No true duplicate of an entry in the tree, the ledger or another open patch was found among the adds.
- Where both open patches add the same event: none found.

## patch-check

- Left, as the runner directs: "the tree has it" and "not claimed in the ledger" on each of the patch's own ids, and "a conflict at the merge" on entries the reader's version in `lists/` differs from.
- `cal.1960-12-09.africa-7` shows an error (time and time_range both). It is a tree entry, not the patch's; it is for whoever owns that entry.
- No other error remains.

## Not done, and what waits

- Name register rows not in `sources/people.yaml`, which I may not edit: Thái Quang Hoàng, Robert Good, Johnson of State (NSC Planning Board).
- New ids (`laos-20` on, `cambodia-20` on, `africa-20`, `africa-21`) are provisional and need ledger claims at the merge.
- The merger decides the `cal.1960-12-01.defense` clause removal.

## Disregarded under R0

- The reader left some items to a Check on the day; R15a dates an event by its report, so those were entered as "By" dates.
- The reader treated a covering note as an entry (Lay's of Dec. 7); R18 takes it out, so it is struck.
