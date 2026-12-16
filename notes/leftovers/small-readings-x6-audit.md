# Small readings, part x6: the audit (Dec. 10, 2026; Opus)

Patch `inbox/2026-12-10-small-readings-x6.yaml`, corrected in place. The reader's note is `notes/leftovers/small-readings-x6.md`. `./bib patch-check` now gives 7 errors and no other fault. All 7 are the `part_of` ops of resolutions 791 and 799–804 on x5's parent `cal.1960-08-03.united-nations`, which is not merged yet. They clear when x5 merges.

R0 of the reader's brief was followed whole. One thing in my task was disregarded under R0 and R25c: it said the two `follows` ops that wait on x5 were expected and to be left. Both rest on the resolutions' serial numbers alone (791 before 792, 798 before 799). R25c says a serial number of one body's acts of a day is no order (rulings 55 and 56). So I struck them, and the eight other `follows` the reader wrote on the same ground (766/767, 806/807, and 791 to 804). The x5 audit struck the same kind of link. This is why the patch shows 7 errors and not 9.

## What was read again

- The *Department of State Bulletin*, Nov. 14, 1960, p. 770 (the treaty table) and p. 761 (Wadsworth), as page images of the Internet Archive's copy. The PDF page is the printed page there.
- ECOSOC resolutions 766, 767, 774, 791, 799–807 (XXX), as page images from documents.un.org (pp. 16–17, 20–24 of the 30th session's resolutions; pp. 1–2 of the resumed session's).
- The *Bulletin*, July 18, 1960, pp. 88–93; Aug. 15, 1960, p. 253; Sept. 5, 1960, pp. 376, 379–83, as page images (the July–Sept. volume; PDF page less 56).

## Changes, with the page

- The exchanges of notes (p. 770). The reader's open choice is settled by R17: "a note and its reply" are two acts, each its own entry, dated by its own record. The table gives each exchange two dates and its place, so the first note is an entry on its own day. New entries: `cal.1960-07-21.latin-america-3` (Chile, Santiago), `cal.1960-06-15.europe-and-the-alliance-federal-republic-2` (Germany, Washington), `cal.1960-09-22.europe-and-the-alliance-3` (Luxembourg). Each carries "Check: which government sent the note, and what it proposed", since the table says neither. The completing entries of Sept. 7, Oct. 24 and Oct. 5 now say the exchange is completed, quote the table's words in the cite, and point back. This is a default for one kind of case; the session should record it for the owner. The tree's `cal.1960-04-04.latin-america` (Crowflight, Argentina, notes of Apr. 4 and 8) is one entry for two notes and would split the same way.
- Brazil (p. 770). The table says only "Terminated: October 3, 1960"; it does not say who ended it. The line now says the agreement is terminated, and that it was made by exchange of notes at Washington on Mar. 14, 1942. "Check: who gave notice of termination, and where" is added, and `ok:fields-place`, since Washington is the 1942 act's place.
- The phrases "the place of deposit not given" (Ireland) and "the place of the termination not given" (Brazil) come out of the parentheticals: a place the record does not give is left unset, and the note does not say so (R26a).
- ECOSOC 801 (p. 21). The reader had the annex backward. It says UNESCO cannot present the study on rural women's education to the Commission on the Status of Women in 1962, beside the study on girls' access to primary education it means to submit, and will present it not later than 1963. The line now says so.
- ECOSOC 807 (p. 2 of the resumed session). The Liaison Committee is the Secretary-General and the President of the Bank and of the Association; the Technical Assistance Board's Executive Chairman and the Special Fund's Managing Director are invited as full participants; it meets not less than four times a year. The line now says so.
- `cal.1960-06-27.testing-14` (p. 89). The Department's statement names the Western plan of March 16, not March 14. Corrected.
- `cal.1960-06-27.testing-12` (pp. 92–93). "Supplementing his letter of June 2 with the Soviet disarmament proposals" read as if this letter carried the proposals; it is the June 2 letter that enclosed them. Reworded.
- The three rewrites of old lines from the *Bulletin* (`-12`, `-14`, `cal.1960-07-02.testing`) were `kind: expand`. R8a keeps the record the note cites first as the source of an expand; the reader put the *Bulletin* first. Each is now `kind: correct`, with a sentence naming the settling record ("The Bulletin's text of the letter gives the line."), as the x5 audit did. In `-12` and `-14` "To check:" now stands before "See" (R26).
- `cal.1960-06-27.testing-14` now follows the walkout, `cal.1960-06-27.testing`: the statement is on "the Soviet bloc's walkout today" (p. 89).
- `cal.1960-08-12.testing-8` (pp. 382–83). The report says there is no sign the Soviet Union will resume, not that it has not replied (that is Lodge's letter of July 22). It also reports the final meeting of June 28, which the Eastern delegations did not attend, at which the Western delegations authorized sending the records to the Commission; that is now in the line.
- The Disarmament Commission, Aug. 16–18 (pp. 376–83), under ruling 114 as amended (a sitting is one parent entry, each speech or statement a part):
  - Aug. 16: new parent `cal.1960-08-16.testing-2` (the Commission meets at the United States' request; the Soviet Union, which threatened to stay away, attends, by Wadsworth's account, Nov. 14, 761; Lodge speaks). Lodge's statement, `cal.1960-08-16.testing`, becomes its part. Its line now gives the first proposal as the page does (ending production for weapons; each side to set aside 30,000 kilograms of weapons-grade U-235 as the amount first transferred to peaceful uses under international supervision) and Lodge's figure (well over 1,000 times the force of all the high-explosive bombs of the Second World War, p. 381). The reader's `kind: correct` and its `settles` of "Check: which day he made the offer" hold: p. 381 gives both offers on Aug. 16.
  - Aug. 17: new parent `cal.1960-08-17.testing-2`; Lodge's clarification (`cal.1960-08-17.testing`) is its part. The words check.
  - Aug. 18: the reader's one entry held a resolution and a speech. `cal.1960-08-18.testing` is now the sitting; the resolution is the part `-2` (the line adds its "noting with regret" clause); Lodge's thanks is the part `-3`, which follows `-2` on Lodge's own words that the meeting has done all the United States wanted (p. 382).
- Ledger: claimed `cal.1960-07-21.latin-america-3`, `cal.1960-06-15.europe-and-the-alliance-federal-republic-2`, `cal.1960-09-22.europe-and-the-alliance-3`, `cal.1960-08-16.testing-2`, `cal.1960-08-17.testing-2`, `cal.1960-08-18.testing-2` and `-3`. No claim dropped.

## Checked and left as they were

- The treaty entries for Ireland, Greece, Portugal, the Central African Republic and Dahomey, Germany's GATT signature, the *Rodman*, Uruguay, New Zealand and Colombia: every date, number and place matches p. 770. The *Rodman* entry stays under the China thread, where the tree files the Republic of China.
- ECOSOC 766, 767, 774, 791, 799, 800, 802–806: the lines hold, each dated on its page as the note says. The July 8 parent's "Check: the day" holds (767 calls 766 "of 6 July 1960").
- `cal.1960-06-27.testing-12`: the delivery by Smirnovsky to Kohler at Washington (p. 92 n.8). `cal.1960-07-02.testing`: the note's points (pp. 88–89). `cal.1960-07-22.testing-2`: Lodge's letter (p. 253).
- The cites to the *Bulletin* on `cal.1960-06-27.testing`, `-8`, `-15`, `cal.1960-07-02.testing` and `cal.1960-07-21.testing-3`: each page bears its parenthetical.
- No name was missing from `sources/people.yaml`; no row was added.

## For the merger

- Merge after x4 and x5. The duplicate warnings are distinct acts: the treaty entries, the ECOSOC parts, the first notes, `cal.1960-07-22.testing-2`, `cal.1960-08-12.testing-8` and the Aug. 18 parts. Each takes `./bib resolve ID --take keep`.
- Patch-check this patch again once x5 is in; it should then give 0 errors.

## After the X5 merge

The reader named three steps. With the number-based links struck, two remain:

1. An `edit` on x5's parent `cal.1960-08-03.united-nations`, with the base `./bib show` then prints. The numbers in the line change, so it is `kind: correct`, with a sentence naming the resolutions' pages. The line to say it adopts resolutions 791 to 804 (XXX), among others, its list of matters to add programme appraisal, the Administrative Committee on Co-ordination, consultation with the agencies, concentration of activities, distribution of documents, exchanges in education, science and culture, and scientific research; the note to add E.S.C. Res. 791 (16–17) and 799–804 (20–23), and to drop "resolutions 791 and 799 (XXX)" from its "To check", keeping "any others of the meeting".
2. The two held `follows` (x5's `-2` after x6's `-8`; x6's `-9` after x5's `-7`): none. They rested on the serial numbers alone and are struck (R25c; rulings 55 and 56).
3. Resolution 793, x4's entry `cal.1960-11-22.united-nations-4` (moved to Aug. 3 by x4): an `edit` setting `part_of: cal.1960-08-03.united-nations`. No `follows`, for the same reason.

## Waiting (for a Sonnet reader, then an audit)

On the pages read and not entered, or entered only in part:

- *Bulletin*, Nov. 14, 1960, p. 770, first column: the list of General Assembly documents (the Committee on South West Africa, Sept. 9; the Secretary-General's reports of Sept. 19 and 24; the Soviet letter of Sept. 23 asking for the item on colonial independence, A/4501; the U.S. letter of Sept. 28 on Africa, A/4515; the letter of ten Arab states of Sept. 29 on Oman, A/4521), and p. 769 before it.
- *Bulletin*, July 18, 1960, p. 89: Herter's announcement of June 24 that the U.S. position was under review, and *Pravda*'s notice of it the next day.
- *Bulletin*, Sept. 5, 1960: p. 379, Gromyko's letter of June 27 to the Secretary-General (in the tree as `cal.1960-06-27.testing-13`, which could take Lodge's account as a cite); pp. 381–82, a member's statement of Aug. 16 that the U.S. proposals invited future manufacture of weapons (a part of the Aug. 16 sitting); p. 383, the final meeting of the Ten-Nation Committee, June 28, as its own entry; pp. 377–78, not read by the reader or by me.
- ECOSOC resolution 790 (XXX), A and B, of July 25 (pp. 15–16): B lies whole on p. 16, which the reader read for 791. It is behind "To check" on the July 25 parent.
- Carried from the reader: ECOSOC 752 to 790; the *Bulletin* of Aug. 22, 1960, p. 267, and of June 27, 1960, p. 1018; the TIAS texts of the treaty actions; tel-00492; A/C.1/SR.1157; the press of January–April 1961.
- E/SR.1116, 1129, 1132, 1135 and 1136, the records of the ECOSOC meetings, for the order in which the resolutions were adopted.

## Defaults for the owner

- Where the *Bulletin*'s treaty table gives two dates for one exchange of notes, each note is its own entry (R17, "a note and its reply"); the first note's entry says which government sent it is not known. Applies to every exchange of notes the calendar enters from such a table; the tree's Crowflight entry of Apr. 4, 1960 would split the same way.
