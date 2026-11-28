# The Republican convention of 1960: the audit of the follow-up reading, Nov. 28, 2026

This is the Opus audit of the Sonnet reader's patch `inbox/2026-11-28-conventions-1960-rep-followup.yaml` and note `notes/conventions/1960-rep-followup-2026-11-28.md`. The brief is `notes/briefs/conventions-1960-rep-followup-audit.md`. I corrected the patch in place. It now holds 57 ops: 15 new entries, 4 edits, 14 additions of words, 7 Checks, 4 cites, 10 day-order links and 3 name ops. `./bib patch-check` ends with 0 errors and 25 warnings (the notice that a day holds several entries of one thread, the duplicate flag on entries that are distinct acts, and the note that one edit sets only a note). I merged the patch in a scratch copy of the tree, settled the duplicate flags there as distinct, and ran `./bib check`: 0 errors. I read the day order of July 25 and 27 in that copy. The copy is deleted. Nothing was merged in the repository, built, committed or pushed.

## What I checked, and against what

- The Proceedings, from the owner's ZIP of the text layer. The book-check file's offsets hold (file number less 6 to p. 320, less 26 after). I read every page the patch cites: 7–9, 20, 43–48, 52–62, 67, 70–72, 76, 81, 95, 135, 166–173, 184–185, 188–189, 221–226, 230–231, 236–238, 253–258, 261, 282–292, 300–301, 312–313, 357–366. For the permanent roll I checked the four chairmen the patch names.
- Kallina, *Kennedy v. Nixon*, 90–95, from the owner's Drive copy, with the page images of 92 and 95.
- Smith, *On His Own Terms*, 346–348 with the footnote of 348, 53, and the index page 832. Perlstein, 85. Goldberg, 144–146. Kabaservice, 28–29. Young, 27–28. White, *Suite 3505*, 21–24. Gifford, 135–136 and 154–156. White, *Making of the President 1960*, 206. Each folio was read on the page, and each offset given in the reader's note held.
- I did not check Gifford's other pages (49–53, 75–76, 116–17, 160, 164), Novak, 22–23, or *RN*, 215–216. No op of the patch changes a cite to them.

## Kallina's pinpoints

The reader was right, and the tree is right. In this copy the folio is at the foot of each page, and the printed page is the PDF page less 15. The images show it. Page 91 has the call to Brownell and the flight to New York. Page 92 has Eisenhower's anger at "no price ceiling" and Nixon's "Nelson can be with us and not against us," with note 28. Page 93 has Goldwater's assurance and his withdrawal. Page 94 has the conference of July 23 and, at its foot, the meeting of "twenty party leaders." Page 95 has Lodge chosen (note 36) and Nixon's answer to Stratton (note 37). So the pinpoints 92 on `cal.1960-07-24.elections-1960-2` and 94–95 on `cal.1960-07-27.elections-1960` stand, and so does the anchor of note 37 at 95. I made no witness edit. The one fix, the Check's "Kallina, 93" to 94 for the twenty leaders, is the reader's and stays.

## What I changed

- The opening ceremonies (7–9). The first entry said the session "opens as the delegates gather," but the call to order comes after the invocation. It now reads "As the delegates gather for the first session." The pledge, the anthem, the invocation and the benediction hold as written.
- Del Sesto (61–62). The reader's entry held two acts: Del Sesto's announcement, and an Iowa delegate's request with Morton's answer. I split them (R17). The new entry is `cal.1960-07-25.elections-1960-chicago-54`. Mrs. Williams's address now follows the Iowa exchange. Archambault does have a name entry, as the reader said; the town now takes its State, "West Warwick, R.I."
- Shorey (286–287) holds. Gifford's parenthetical on that entry now says only what p. 156 bears, the speech quoted. On `-2`, Gifford's 156 went to Shorey's entry, and 135–36 on `-2` is now cited for Fannin's address and the demonstration.
- The nomination (`-3`). White's parenthetical no longer names "Arizona's motion." White, 206, has that motion after the roll, so it is Kleindienst's. I cited White there, on `cal.1960-07-27.elections-1960-chicago-32`. White also puts "11:13" after that motion, while `-3` takes 11:13 as the hour of the roll's result. I added a Check on the hour. I also removed a stale cut number left in `-3`'s `cut_from`.
- The national committee of July 29. Morton's words on p. 312 are "the meeting tomorrow will be at nine-thirty," in the Conrad Hilton; the reader had quoted words not on the page. The cite is now 312 alone, and the bare link to Rule 28 now carries its card.
- Young's "marijuana" remark. Young places it "at the convention" and gives no day. R15a's "By July 28" is for the day of a report, so the entry is now July 25–28 under R15, with "Check: the day." The new id is `cal.1960-07-25.goldwater`; the old claim is released.
- Suite 3505's minimum of 300 votes. This is the act `cal.1960-07-24.goldwater-2` already holds from Perlstein, 89 ("Get me three hundred names"). So I dropped the new entry and added White's words to that entry instead, with White named and a Check: White has 27 votes and Tuesday night, Perlstein has 61 and the eve of the convention.
- The Rockefeller entry. The reader changed "Rockefeller's wife" to "Tod, of the Rockefeller family." Smith himself names her: "Mary Todhunter Clark, Tod to her friends" (53), and his index enters the note of 348 under Rockefeller, Mary Todhunter Clark "Tod" (832). So I struck the edit and cited Smith, 53 and 832, for who Tod is.
- Hoover: the crimes "in most" of the fourteen years, as printed. Miller: the Landrum-Griffin bill is one the House Republicans "fought for," not one he credits to them; the cite is now p. 188. Percy: the films show Clarence Randall, and everyone named who has a name entry is now tagged and named (Radford, Randall, Rockefeller, Eisenhower, Nixon, Khrushchev, von Braun).
- The platform's text. I took the page numbers out of the line. The civil rights plank is 253–56. I struck "it does not mention the sit-ins": the plank affirms "the constitutional right to peaceable assembly to protest discrimination by private business establishments" (256), and the line now says so. The Kallina Check now holds only to the defense plank.
- The rules. Rule 19's third member is the State chairman where the State cast its electoral votes for the Republican, has a Republican majority among its members of Congress, or has a Republican Governor. Rule 28's fifteen days count from the convention's opening. Rule 30's six additional delegates also go to a State that has since elected a Republican Senator or Governor, and the second district delegate is for a district "casting" 10,000 votes.
- Smith, 348, on Rockefeller and the civil rights plank, and the aide's "every political IOU." This is Smith's later account. Smith's "for what it was" is his own judgment, and the aide's remark has no date. So it went out of the line and into a *Commentary* gloss on `cal.1960-07-26.republican-party` (R19b), with Goldberg's version of the remark (145) first. That entry's Smith parenthetical now reads "(the plank Nixon wanted)."
- Goldberg, 145. "Nixon had broken his promise" is a separate act that Goldberg dates only as before the statement of July 23, not words for the diary entry. It is now its own entry, `cal.1960-07.goldwater-4`. Goldberg is cited on the diary entry, and its Check gives both his words ("The man ... four square," written "at the time," no diary named) and Perlstein's. "That could wait" stays on the press conference entry, with a Check that Goldberg does not say where it was said.
- I struck the reader's Check on Suite 3505's dating of Nixon's visit: the tree already has it on `cal.1960-07-22.elections-1960`. Kabaservice's Check now says what differs: the 260,000 pieces of mail "to the opening of the convention," not within twenty-four hours.

## Entered by the audit from pages the reader read

These are dated events on pages the reader read whole and passed over (R0, R5). Each was claimed in the ledger.

- `cal.1960-07.china-2`: the ninety-ninth American negotiation with Communist China's representatives, "just last week," by Judd's keynote (81). It is dated to the week before July 25, with "Check: the day and the place."
- `cal.1960-07-18.republican-party-2`: Roger Milliken's free-enterprise wording in the business and labor planks, by F. Clifton White's account (*Suite 3505*, 21). It is dated to the committee's week, July 18–22, with "Check: the day."
- `cal.1960-07.goldwater-4`: Nixon's broken promise of a right-to-work plank (Goldberg, 145), above.
- On `cal.1960-07-24.republican-party-4`, White's *Suite 3505*, 21, comes out of "To check:" for Mrs. Barnes and the book of Nixon's. A Check says that White puts her plank in the week before July 23 and has her win the point.

## What holds as the reader wrote it

The benediction, Jo Good, Fannin's vote and motion at Arizona's call with Halleck's ruling, the split of `-2`, the words taken out of `-3`, the national committee's officers and executive committee (363), the additions to Goldwater's, Underwood's, Judd's, Halleck's and Dewey's speeches, the permanent roll's chairmen, and Coerver's toning down of the statement (Perlstein, 85). The day-order links hold. With the Iowa exchange, the order of July 25's second session is: Mundt's gavel, Jo Good, the photograph; then Goldwater's Senate candidates, Del Sesto, the Iowa delegate, Mrs. Williams. On July 27 the order is: Alger, Shorey, Houck, Rhodes, the withdrawal, Fannin at the roll, the nomination.

F. Clifton White has a name entry (`white-f-clifton`), although the reader's note says he has none. He is tagged where the line names him.

## What waits for a Sonnet reader

These were skimmed or left by the reader, and an audit makes no first reading of them:

- Eisenhower's address as the Proceedings print it (202–214).
- The seconding speeches for Nixon (273–281).
- Judd's nomination of Lodge (313–316).
- The seconding speeches for Lodge (317–322).
- Lodge's and Nixon's addresses (338–356).
- The platform's other planks (231–236, 238–253).
- The members of the national committee State by State (364–366). The committee lists at 358–362 date only acts before the calendar's span.

Also waiting: Tillett, Bain and Parris, and CQ, of which no copy was found; and a sound recording or film of any session.
