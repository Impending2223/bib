# The Republican convention of 1960 from its own records: the audit of Nov. 28, 2026

The audit of the patch `inbox/2026-11-28-conventions-1960-rep-records.yaml`, the 1960-R block in `elections/conventions.yaml`, the card `w.committee-official-report-of-the-1960` and the reader's book-check files. The brief is `notes/briefs/conventions-1960-rep-records-audit.md`; the reader's note is `notes/conventions/1960-rep-records-2026-11-28.md`. The patch now has 189 ops. `./bib patch-check` ends with 0 errors and 248 warnings, the same kinds the reader had: a day with many entries of one thread, the duplicate notice on entries that are distinct acts, and edits that set only a note. Nothing was merged, built or committed.

## What I read

- The Proceedings, from the owner's ZIP of the HathiTrust page texts: every page an op cites, for each session, from the call to order (9) to the sine die adjournment (357), with both roll calls State by State (291–302, 323–333), the title page and the pages after 357. The offset holds: file number less 6 through p. 320, less 26 from p. 321.
- The Secretary of the Senate's report, in the owner's PDF: p. 36 (the majority, 666) and Table H, 46–47 (the apportionment of Dec. 12, 1959, State by State). Both are as the reader gave them.
- Kallina, *Kennedy v. Nixon*, 89–96, in the owner's PDF, text and page images (PDF pages 107, 109 and 110 read as images).
- Perlstein, *Before the Storm*, 84–85, and Smith, *On His Own Terms*, 348, in the owner's copies.

## Kallina's pages

The printed page is the PDF page less 15. I checked the folio on the images of PDF pages 107 (p. 92), 109 (p. 94) and 110 (p. 95), and on the text layer of 104 to 111. The reader is right and the first audit was wrong. Eisenhower's objection and "no price ceiling on America's security" are on p. 92, so `cal.1960-07-24.elections-1960-2` keeps 92. The meeting of the party leaders begins on p. 94 and ends on p. 95, so `cal.1960-07-27.elections-1960` keeps 94–95. The marker of note 37 is on p. 95, after "Eisenhower liked him," as the witness registry has it, so no witness edit is needed. The reader's twelve edits that move pinpoints one page later all hold on the pages: Brownell's call, the terms and the flight to the apartment on 91; the release "early Saturday morning," the "crawled" remark, the arrival on Monday and the photographs on 92; Goldwater's assurance, nomination, demonstration and withdrawal on 93; the conference of July 23 on 94; the applause for Lodge on 95.

## The two Goldwater assurance entries

`cal.1960-07.goldwater-2` and `cal.1960-07.goldwater-3` are one event. Both rest on the same sentence of Kallina, p. 93 ("Just before the convention"), and say the same thing. The merger should combine them, keeping `-2`.

## What I corrected in the patch

New entries:
- The Pueblo medallions (`cal.1960-07-25.elections-1960-chicago-13`): Emmons names twelve Pueblos, two represented by a deputy, not nineteen (19–20). Nineteen is the number of Pueblo tribes he speaks of.
- The committees on permanent organization and on rules (`-22`, `-24`): "constituted as the committee on credentials" is not on the page. Each resolution gives the committee's own make-up, one member from each State and the three other delegations, chosen by the delegations (34–36).
- Hoover's introduction (`-37`): the chant "We want Hoover" comes near the end of a demonstration of about four minutes (52).
- The demonstration of about two minutes follows Underwood's address (72), not Mrs. Williams's. I struck it, and the reader's Check about a misprint, from `-40`, and added it to `-44`. There is no misprint: "The Temporary Chairman" speaks after Underwood's address, when he held the chair.
- The fifth session (`cal.1960-07-28.elections-1960-chicago-4`): the Proceedings say it "reconvened at 6 p.m." with Wendell Corey as master of ceremonies, and Halleck called it to order after the colors (304). The line now says so, and the note says the time is the reconvening's, with a Check on the hour of the call to order.
- The roll for Vice President (`-5`): Nevada drops its plan to name Lieutenant Governor Rex Bell (309); Rhode Island supports Lodge and passes (310).
- Jack Miller (`-7`): Morton introduces him and says he will beat Governor Loveless (312–313).
- Ford's seconding speech (`-16`): it is Lodge whom Ford calls Vandenberg's "true disciple," not himself (322–323).
- Davis's resolution (`-21`): the wording.
- Rockefeller and Riland (`cal.1960-07-26.elections-1960-rockefeller-2`): Smith, 348, has Riland warning that they will be caught in Eisenhower's parade, not that Rockefeller is slow to leave for it. The line now says so, and leaves open who speaks the threat in the car (a Check).
- Goldwater's diary (`cal.1960-07-23.goldwater-2`): the note pointed forward to July 25; it now points back to the press conference it follows in Perlstein, `cal.1960-07-23.elections-1960-chicago-3`.
- Name tags the reader left off, for people who have a name entry: Church, Boggs, Baker, Bricker, St. George, Clarence Brown (twice), Budge, Bridges, Reed, Weis, Pelly, Peterson, Humphrey, Jack Miller, Loveless, Allott, Dworshak, Beall, Poff, Prescott Bush, Folger, Hitt, Vandenberg and Margaretta Fitler Rockefeller, with the "Names:" lines to match.
- The hours. The reader gave each act without an hour the band of its session ("morning," "evening," "night"). The bands cut off acts the record allows: the evening band ends at 10 p.m., but the sessions ran to 10:37, 10:58, 11:38 and 10:42 p.m. Each of these 104 entries now carries the span the record gives it, with the basis in its note: the morning session from the Call's 10 a.m. to the recess at 12:23 p.m.; Monday evening from 7:18 to 8:58 p.m. (Morton's chair) and from 8:58 to 10:37 p.m. (Underwood's); Tuesday from 7:16 to 10:58 p.m.; Wednesday from 7:14 to 11:38 p.m., and the acts after the roll call from 11:13 p.m. (White's hour for the roll call) to 11:38; Thursday from 6 to 10:42 p.m.

Entries already in the tree:
- Hoover (`cal.1960-07-25.elections-1960-chicago-4`) and Judd's keynote (`-6`): the line says "the opening session," but the Proceedings put both in the second session, Monday evening (46, 52–57, 74–89); the first session sat in the morning and recessed at 12:23 p.m. (45). A Check on each, and the Proceedings' cite says which part it does not bear. Judd's questions, as the Proceedings print them, also take in Manchuria and the Kuriles.
- Morrow (`cal.1960-07-26.elections-1960-chicago-2`): the Proceedings' cite now says it does not bear "who flew in with him" or the words as Perlstein quotes them.
- The Nixon demonstration (`cal.1960-07-27.elections-1960-chicago-7`): a Check. Perlstein, 93, tells it after the Goldwater demonstration; the Proceedings put it after Hatfield's nomination (273) and before Fannin's (282–284).
- The opening (`cal.1960-07-25.elections-1960`): the tag `conventions:1960-R`, which the block needs to be drawn, and the words "The Call apportions 1,331 delegates: the delegations, table below." With them, a gloss "The Call" quoting the Call's formula from 20–29, as the guide on conventions asks and as the 1968 opening has it, with the Senate report's agreement (36, 46–47). The 1956 rules the convention adopted are not quoted: their text waits for a reader.

The roll calls: I checked every State of both against the Proceedings' calls and tabulations. Nixon 1,321, Goldwater 10, all Louisiana's (294, 300–302). Lodge 1,330 with one Texas delegate not voting, then 1,331 when Texas changed to 54 (329–333). The block's `pres1` and `vp` agree. The result form on the nomination's line stands as it was. The platform's adoption is on Wednesday, July 27, in the fourth session, on Laird's motion, by voice vote (217, 230–231), as the reader has it.

## The block

Mississippi and South Carolina were entered with their single-seat districts counted at large (8 and 7 at large), which made the table say what the Call does not. They now carry the Call's own words in `apportion` (4 at large; the single and double districts named), with 4 at large and the two-seat districts counted; `conventions.problems()` returns nothing. Every other State's figures match the Call (26–29) and Table H.

## The card and the book-check files

The card holds against the title page (file 7 of the ZIP): *Official Report of the Proceedings of the Twenty-seventh Republican National Convention*, held in Chicago, July 25–28, 1960, reported by Lloyd L. Harkins, published by the Republican National Committee; no date printed (the catalog gives "[1960?]" and 380 pages). In the Proceedings' book-check file I corrected the pages after 357 (arrangements and committees 358–362, the national committee 363–366, the index 367–380), withdrew the "misprint," and recorded the block's change for Mississippi and South Carolina. In the Senate report's file I corrected where it is cited.

## Tests

`python3 -m pytest -q tests/unit -k convention` selects no test (0 of 1,327). The whole unit suite passes (1,327 tests), and `conventions.problems()` is empty.

## What waits for a Sonnet reader

- The full texts of the speeches and of the platform; the permanent roll (95–165); the rules (166–177).
- The split of `cal.1960-07-27.elections-1960-chicago-2`: Shorey's seconding speech is its own act, third of Goldwater's seconders, after Alger and before Houck (285–288). After the split, Houck's entry should follow Shorey's.
- The nomination's line (`cal.1960-07-27.elections-1960-chicago-3`) still holds "Arizona moves to make it unanimous," which is now its own entry (`-32`); a reader should take it out of the line (R17).
- The pages after 357 (358–366): the convention's arrangements and committees, and the national committee as organized after the convention (its officers; Morton had called the meeting for 9:30 a.m., July 29).
- What the reader passed over on pages read: the first session's opening ceremonies (the pledge, the anthem, Bishop Hillinger's invocation, 7–9) and its benediction (44–45); Morton's recognition of Jo Good as the first woman to direct a national convention (48).
- Smith, 348, its footnote: Mrs. Rockefeller's remark on her husband's Nixon button, from Drew Pearson's diary of July 25, 1960.

## What I disregarded

Nothing in the brief narrowed what is an entry (R0). I made no first reading of any source: the items above wait for a reader.
