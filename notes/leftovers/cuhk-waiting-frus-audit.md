# Audit of run waiting-frus (Opus, Dec. 10, 2026)

The run: patch `inbox/2026-12-09-cuhk-waiting-frus.yaml`; the reader's account, "Run waiting-frus" in `notes/book-checks/qian-xiangli-lishi-de-bianju.md`. R0 of the reader's brief and the owner's own words are the only limits on what is an entry. Rules touched: R0, R5, R15a, R17, R18, R19a, R21, R22, R25a, R25c, R27, R30, R32, R33b, R44, R59; ruling 114.

The audit is finished. The patch is corrected in place. `./bib patch-check` shows 0 errors and 28 warnings, all of them same-day or same-month notices on entries that are distinct.

## What I read

- The reader's six records, again, whole, with their notes, at history.state.gov: FRUS 1961–63, VII, doc. 354; XV, doc. 201; XXII, doc. 183 (n.6 only, as the reader read it), doc. 186 and doc. 191; FRUS 1964–68, XXX, doc. 14.
- The tree's entries for July 25–27, 1963, Sept. 5–13, 1963, Oct. 15–18, 1963, Jan.–Feb. 1964, Harriman's trip of Aug.–Sept. 1960, and the earlier Nationalist raids (`cal.1962-10.china`), with the ledger and the other open patches, for doubles. No other open patch touches these days.
- The Historian's page for the Supplement to FRUS 1961–63, XXII–XXIV, only to see whether it is online: the site lists it as "Being Digitized". I read nothing in it.
- I read no record or page the reader had not read.

## The rule I applied to the "By July 26" entries

The audit of run v5-1962l set it: each "By July 26" entry from Harriman's telegram records an act done before the sitting of July 26, dated by the report (R15a); words said at the sitting itself belong to the sitting's own line, `cal.1963-07-26.china-nuclear-diplomacy`, which is one entry (ruling 114). I cut such words from the new lines where they were the sitting's own remarks or repeated what the sitting's line already says. I kept one (Harriman calls the press reports premature, `testing-6`), because it is the U.S. answer to the reports and the sitting's line lacks it.

## Every change, and why

- `cal.1963-07-26.testing-5` (doc. 354, 857). Cut "Harriman takes it that the United States has time to work on de Gaulle": Harriman's own words at the sitting. De Gaulle then leaves the line, so he leaves `Names:` and the tags.
- `cal.1963-07-26.testing-6` (doc. 354, 862). Cut "what comes he does not know", an aside at the sitting.
- `cal.1963-07-26.testing-7` (doc. 201, 541–42). The line had Harriman telling Khrushchev, which is the sitting, under "By July 26". It now records the plan itself: Rusk to stay in Moscow after the signing for talks planned before, by Harriman's word, July 26. Cut Harriman's guess about the allies' answers (sitting talk; the consultations of July 25 are already in `cal.1963-07-25.testing`'s note). Took out `place: moscow`, since the plan's place is not given and Moscow is its subject, not its scene (`ok:fields-place`), and took out `follows: cal.1963-07-26.berlin-and-vienna-4`: that talk with Gromyko fell between July 14 and 25, so the link would run across days (R25c).
- `cal.1963-07-26.europe-and-the-alliance-france-3` and `cal.1963-07-26.defense-2`. Took out `follows:`. Both pairs are "By July 26" acts whose days the record does not give; the order in which Harriman and Khrushchev spoke of them at the sitting is no order between the acts (R25c).
- `cal.1963-07-26.soviet-union-2` (doc. 354, 857). Cut "It stands on his desk at the Kremlin": the scene of July 26, not the gift.
- `cal.1963-07-26.soviet-union-3` (doc. 354, 862). Cut Khrushchev's "clean or unclean" reply, sitting talk. Took the Senators' visit out of "To check:", which holds records and works, not questions; the Check now asks whether they are the Senators at the signing of Aug. 5.
- `cal.1963-07-26.china-moscow` (doc. 354, 858). The line now gives only Khrushchev's earlier statement of the 60 percent cut. The rest (trade at a minimum, the cancelled orders and the refused credit) was said at the sitting, and the sitting's line already has it. Took out "Made public": the statement was public.
- `cal.1963-07-26.defense` (doc. 354, 859). Took out "Made public": the generals' denials were public acts.
- `cal.1963-07-26.defense-2` (doc. 354, 859). Cut "Khrushchev agrees with them", sitting talk; took out "Made public": McNamara's speech was public.
- `cal.1963-07-26.berlin-and-vienna-7` (doc. 201, 543). Cut Khrushchev's threat to force planes down: the sitting's line has it ("civil flights to West Berlin, which would be forced down"). Cut the Potsdam point from the parenthetical for the same reason. Took out "Made public": press reports are public.
- `cal.1962-10.china-2` is now `cal.1963-09-11.china-2` (doc. 186, 388, ¶5). The reader dated a count of 28 raids over eleven months "Oct.–Sept." on Oct. 1962; read in a year's page that is backwards, and the span is far past a week (R17). The record gives the count only as reported on Sept. 11, so the entry is dated by the report, "By Sept. 11" (R15a), with "since October 1962" in the line. The ledger claim is moved (`./bib ledger drop`, then `add`). The line now gives FRUS's own words, "half of four teams" returned, beside the 85 percent; the reader had left them out with a Check that called them inconsistent. Cut Chiang's judgment that the raids did little as military operations: that is his argument at the meeting, and the meeting's line has its point. "See" now points back to the earlier raids, `cal.1962-10.china`.
- `cal.1963-06-27.china` (doc. 186, 388). Pinpoint: page 388 added to ¶5. "See" now points to `cal.1962-10.china`. Took out "Made public": the record itself says the Chinese Communist radio broadcast the fight.
- `cal.1963-07-28.china` (doc. 186, 388). Split (R17, R59 4): the rewards of 205 officers and men came "later", a separate act, now `cal.1963-09-11.china-3`, "By Sept. 11", claimed in the ledger. Took out "Made public" on the same ground as June 27.
- `cal.1963-07.china-4` (doc. 186, 389). Pinpoint: page 389 added to ¶9. Took out "To check: the revolt (a Nationalist intelligence report ...)": the record names no such report. Took out "See [[cal.1962-10.china-2]]": the revolt is not a raid, and that id no longer exists.
- `cal.1963-07.china-5` (doc. 186, 389). Pinpoint: page 389 added to ¶9.
- `cal.1963-09-11.china`, the aide-memoire (doc. 186, 387 n.1). The reader cited n.2; the note is n.1 (n.2 is the Aug. 1 press conference). The line made it Chiang Kai-shek's aide-memoire elaborating his letter; the note says only "an additional aide-memoire addressed to Kennedy" that elaborated on the letter's memorandum, and names no author. The line now says so, adds "but not yet delivered" from the note, and a Check asks for the author. "Not online" is now "which the Historian's site lists as being digitized".
- `cal.1963-09-13.china-nuclear-diplomacy` (doc. 186 n.0). The reader cited n.1; Rusk's meeting of Sept. 13 is in the source note, n.0. Took out `place: washington`: the record gives no place (R59 10). Took out the characters 蒋经国: FRUS prints none (R19a, R21).
- The edit of `cal.1963-09-11.china-nuclear-diplomacy` (doc. 186, 387–92). Pinpoint: pages 387–92 in place of ¶¶1–19. The record settles the length beyond doubt: 10 to 10:25 a.m., the end from Kennedy's Appointment Book. So the edit, `kind: correct`, now also changes "a long meeting" in the line to "10 to 10:25 a.m.", adds the sentence naming the record and Qian's reading (448), and lists "Check: the length" in `settles:`. Qian's cite now carries a parenthetical, so that it stands only for what Qian gives (R32).
- The add-words on the same entry. Cut to about 90 words (ruling 114): the courtesies, the gifts and the thanks for the treaty signature are cut; the U.S. lack of intelligence and the Cuba example are cut because the line already says them. Its record is now pinned 387–92, not by an entry link.
- The Check on the same entry. Reworded: FRUS does not cut an agency's name; it leaves the words naming with whom undeclassified (doc. 186, ¶17).
- New `check` on `cal.1963-09-10.china` (doc. 186, ¶17): whether the "yesterday" discussion of the Baotou raid is that talk. The reader had passed the discussion over as held by that entry, which the record does not say.
- The `primary` and `add-words` on `cal.1963-09-05.china`. The reader cited n.2; the letter is n.1. The `primary` stands for the sentence of airdrops and raids, and FRUS bears out only part of it: the numbers from ¶1 ("such as the letter was suggesting"), the airdrops, the raids and "U.S. involvement unnecessary" from n.1. FRUS does not have the sorties or the "anti-tyranny revolutionary movement", which are Chang's. The parenthetical now says which is which (R32).
- The add-words on `cal.1963-10-15.china-bomb` (doc. 191, 402). "As the Germans do" is now "as the Germans want an unambiguous nuclear commitment": the record compares the two demands, not one.
- The `check` on `cal.1960-01-14.soviet-union`. Took out the link to the entry of July 26, 1963: a note points back, not forward.

What holds as the reader wrote it: `cal.1960-08.africa` (doc. 354, 856–57; dated by the tree's trip, with the Check); `cal.1963-07-26.europe-and-the-alliance-france-2`; the date, time range and zone of the Sept. 11 edit (10 a.m. EDT is 14:00Z); the `names` op (Forrestal, Chiang Kai-shek, both keyed); rows 1–4 and 15 of the leftovers list, which the tree holds as the reader says (`cal.1963-09.china-moscow`, `cal.1963-10-15.china-bomb-3`, `cal.1964-02-26.china-bomb-4`, `cal.1963-07-26.testing-4`, `cal.1963-07-25.testing`, `cal.1963-07-26.berlin-and-vienna`, `-5`). The Jan. 24, 1964 letter from Rostow to Bundy that only encloses the letter of Jan. 21 (doc. 14 n.3) is a covering note (R18).

## The reader's "Passed over" list

- 1958 agreement, Malinovsky "4 years ago", Rapallo, Potsdam: before R1's span. The rows hold.
- Khrushchev's visit to the GDR: the ground holds, since `cal.1963-07-02.testing` carries doc. 201 for it (R44). But the row's "Jan. 1963" is not doc. 201's date; doc. 201 gives none.
- The doc. 14 items and the meeting of Oct. 15: in the tree, cited. The rows hold.
- The "yesterday" discussion of Sept. 10 (doc. 186, ¶17): "the Sept. 10 entry holds the talk with Bundy" is an identification the record does not make, so it is no ground. Checks added to both entries; the event waits for a reader (below).

## For the merger

- Every warning is a distinct act, so `./bib resolve ID --take keep` for each duplicate flag: `cal.1963-07-26.testing-5`, `-6`, `-7`; `cal.1963-07-26.europe-and-the-alliance-france-2`, `-3`; `cal.1963-07-26.soviet-union-2`, `-3`; `cal.1963-07-26.defense-2`; `cal.1963-07-26.berlin-and-vienna-7`; `cal.1963-07.china-4`, `-5`; `cal.1963-09-11.china`, `cal.1963-09-11.china-3`. Nothing to combine.
- The ledger: `cal.1962-10.china-2` released; `cal.1963-09-11.china-2` and `cal.1963-09-11.china-3` claimed under this patch.
- The one `edit` carries base `497dc418`, refreshed from `./bib show` at the end of the audit.

## Persons and works

- Persons: everyone named in a line has a name key. The record also names the interpreters Calvin Mehlert and James Shen and the drafter Popple; none is in a line.
- Works: *Documents on Disarmament, 1963* (doc. 201 n.3) has no card. *American Foreign Policy: Current Documents, 1963* has one, `w.current-documents-1963`, though the reader's section calls it uncarded. The patch cites neither.

## Waiting for a Sonnet reader

Events the reader's records report that are not yet in the tree or the patch. Each waits for a reader: an audit makes no first reading (CLAUDE.md, "Models for reading and auditing"; the audit brief, 2), so each goes to a Sonnet reader first, then an Opus audit.

- FRUS 1961–63, XV, doc. 201, 541: Macmillan's stand on the postwar borders, and the views of Norway, Holland and Belgium, by Khrushchev's account (by July 26, 1963).
- The same, 540: the United States "had said similar things in private" on the borders; Kohler, only that force would not be used to change them (by July 26).
- The same, 541: Adenauer "now leaving arena" (by July 26); a cite to the tree's entry of his retirement, if it is one.
- FRUS 1961–63, VII, doc. 354, 857–58: the Soviets about to start a large chemical fertilizer industry, with orders for equipment in the United States but for Congress (by July 26); compare `cal.1963-09-04.soviet-union`.
- The same, 858: Soviet help to China's nuclear program until 1960, "at initial stage"; a cite to `cal.1960-07.china` or `cal.1960-07-25.china-leadership-6`, or an entry of its own.
- The same, 858: press reports over the past two years that China would soon explode a nuclear device (by July 26).
- The same, 862: the Soviets refabricating all their bombs on the results of the latest tests (by July 26).
- FRUS 1961–63, XXII, doc. 186, 388 (¶4): Soviet military aid to China discontinued, by Chiang Ching-kuo's word (by Sept. 11, 1963).
- The same, n.0: the briefing memoranda for the meeting of Sept. 11 (by Sept. 11): the preparation of a meeting is an entry (R18).
- The same, ¶17: the discussion "yesterday", Sept. 10, of an airborne raid on Baotou, judged feasible, with whom not declassified: whether it is `cal.1963-09-10.china`, `cal.1963-09.china-nuclear-diplomacy-2`, or an entry of its own.

## R0

Nothing in the brief narrowed what is an entry, and I disregarded nothing.
