# Audit of hand pass h11: Mrs. Johnson's *A White House Diary* (Nov. 29, 2026)

For the owner. The reader's patch is `inbox/2026-11-29-sequence-h11.yaml`, its note `notes/sequence/hand/h11.md`, its list `notes/sequence/hand/h11.tsv` (196 pairs). The audit ran on Opus. It made no first reading: every pair below was read by the Sonnet reader first.

## How it was checked

- The Drive copy was fetched by the id in `notes/book-checks/johnson-white-house-diary.md` and split into pages by the folio printed on each (the offsets 14, 22, 30, 38, 46 and 54 through the book). The text layer is clean on every page read, so no page needed reading as an image.
- Every one of the reader's 68 links was read against its pages: the day's heading, the order the page shows, the entry directly before in the day's chain, the words and pages of the basis, and the entries' own lines and times (`./bib show`).
- One pair was checked against another record: Aug. 12, 1965, the notes to the two Rose Garden remarks of that day in the Public Papers, read on the American Presidency Project.
- The patch went from 68 ops to 61. `./bib patch-check`: 0 errors, 0 warnings. Nothing is merged.

## Links struck (7)

- Mar. 10, 1964, the New Hampshire primary after the talk with Truman on the plane. The page orders only Mrs. Johnson hearing the returns before she slept. The primary's own line is the voting, the polls closing at 7 and the returns through the night, which run on both sides of the flight that left at 5. The page does not order the primary against the flight.
- June 17, 1965, Dewey's talks on crime after the Rose Garden medals at 11:45 a.m. The entry holds talks "during the day" with no hour. The page first names Dewey at about 8 p.m., and then in the past perfect ("had been talking"). Nothing places the talks after 11:45. The reader left the same entry unlinked against the evening film for the same reason.
- Aug. 12, 1965, three links in Johnson's day as Mrs. Johnson heard it at Andrews: Fowler after Lodge, Ed Morgan after Fowler, Gilstrap after Morgan. The sentence is her summary of his day ("Lyndon's day had included everything"), retold to her that night. Ruling 97 names a retelling as one of the things that defeat the order within an item. The reader asked about this in the note; the audit took the ruling's words.
- Mar. 31, 1968, Mrs. Johnson's statement to the reporters after Johnson's meeting with them at about 11. The page puts her statement in the past perfect ("Liz' request ... had been"), after the meeting is told. That says it came earlier, not later. Ruling 97 names "earlier" as a defeat of the order within an item.
- June 5, 1968, the planes for the Kennedy family after Mansfield's call at about 7 a.m. The page tells the planes in the past perfect ("Lyndon had been able to do one thing"), after the appointments were cancelled. Johnson was on the telephone from 3:31 a.m. The page does not place the planes after 7.

## Link moved (1)

- June 8, 1968. The reader linked Cardinal Cushing's attack on the train after the arrest of Ray at London Airport. The order is right, but the basis was the diary's order, and the diary tells the arrest at Union Station as already past ("had happened"). The arrest is of the morning by the king entry's own line ("the same morning, during the Kennedy funeral"). So the link now runs from the arrest to the entry directly after it in the evening, the wait in the car at Union Station before 9 p.m. (`robert-kennedy-2`). The Cushing entry already follows that wait. The reader had listed this pair as left.

## Bases corrected in place (13)

- Nov. 26, 1963: "the 3 o'clock call" to "the 3 o'clock visit" (a tea at the White House, not a telephone call).
- Jan. 15, 1964: the luncheon's hour is on p. 48, not 49; now "48–49, the luncheon about 1:30".
- Feb. 28, 1964: "before 8:30 a.m." to the visit at Palm Beach and the return home "about 8:30 a.m.", as the page has it.
- Apr. 8, 1964: "the evening broadcast" to the broadcast she watched after two hours' work on her speech; the page gives no hour.
- June 20, 1964: "the morning calls" to the calls after she woke late; the page does not say morning.
- Jan. 4, 1965: the basis named "During the day", which the page says of Ford's election, not of Long's. Now: Long told in the chamber as having "just won", before the President comes in.
- Apr. 19, 1965: "its order on the page" to the talk with the pool "On the way up", then the arrival at Columbia a little before 5.
- May 5, 1965: Dobrynin and Rusk in the Red Room is an act during the reception that its own line names. The basis now cites R25c and ruling 56's first reading for that, with the page.
- June 17, 1965: Mrs. Krim's call. "The final act" on the page is of the day ("the whirring circus"), not of the dinner; the basis now says so.
- Aug. 12, 1965: Lodge's swearing-in after the Hoover site signing now rests on the hours in the notes to the two remarks (11:41 a.m. and 12:25 p.m.), not on the order of the retold sentence.
- Mar. 12, 1966: the two items are in the diary's entries of Mar. 11 and Mar. 13, not one day's order. The basis now names the parts of the day ("all-day briefings"; "the night before").
- Dec. 1, 1966: "the planning in the morning" to the planning after her 11 o'clock shuttle; she reached New York about noon.
- Mar. 31, 1968: the Moyers call now cites "Then Bill Moyers called", the page's own word for the order.

## Links kept (47)

Every other link was borne out by its page as the reader wrote it. Three notes on them:

- June 4, 1964 and June 11, 1964: the ops run the way their bases say (the Moyers supper after the urn; her thoughts on the drive home after the Philadelphia dinner).
- Nov. 6, 1968: Connally's answer on television after the call to the Humphreys rests on the diary's sentence order alone. The page opens it as "one of the good moments of the day", with no hour. Nothing on the page goes against it, and the tree already orders the same entry after the concession on the same ground. It is kept as the weakest presumption.
- Several links repeat what the entries' clock times already show (Jan. 4, 1965; Jan. 20, 1965; Jan. 5, 1967). They are kept because one entry of each pair has no time field.

## Pairs the reader left

The audit checked the reason on the page for each pair the reader left. Only the June 8, 1968 arrest showed an order the reader had missed, and that is written above. The pairs left on Aug. 6, 1964 ("Meanwhile"), Mar. 11, 1965 (the lunch during the sit-in) and Apr. 4, 1968 (the dinner in progress) do not come under ruling 56's first reading: neither entry's own line names the other event. They stay unlinked.

The pairs left by the seven links struck stay unlinked, for the reasons given above: Mar. 10, 1964 (the primary against both flight entries); June 17, 1965 (`crime-and-hijacking` against `space-2`); Aug. 12, 1965 (Fowler, Morgan and Gilstrap against each other and against Lodge and the Hoover signing); Mar. 31, 1968 (`johnson-14` against `johnson-13`); June 5, 1968 (`robert-kennedy-3` against the Mansfield call, the 3:31 a.m. word and the 10:07 p.m. address).

## Waiting

None. Every pair on the list was read by the reader, so no pair waits on a first reading.

## What the rules did not settle

- Whether a diarist's own summary of another person's day ("Lyndon's day had included everything") is "a retelling" in ruling 97's sense. The audit took it to be one and struck the three links. If the owner holds that such a list keeps the order within an item, the three links go back as the reader wrote them (Fowler after Lodge, Morgan after Fowler, Gilstrap after Morgan, basis "its order in the item").
- Whether the past perfect in a diary ("had been", "had happened") is enough to defeat the order of its sentences. The audit took it as the item saying "earlier" (Mar. 31 and June 5, 1968). If the owner disagrees, those two links go back.
