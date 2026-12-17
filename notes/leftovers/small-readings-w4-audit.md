# Small readings, part w4: the audit (Dec. 10, 2026; Opus)

Patch `inbox/2026-12-10-small-readings-w4.yaml` and its held patch `inbox/held/2026-12-10-small-readings-w4-after-w3.yaml`, both corrected in place. `./bib patch-check` gives 0 errors on the patch in this tree, and 0 errors on the held patch in a scratch copy with W3 merged. The warnings left are the "one event?" notes on busy days and the merge's duplicate flags on new entries. I checked each flagged pair: all are distinct, so the merger takes `keep`.

## R0

I worked under R0 whole. Nothing was disregarded. One rule of the owner's limited what I wrote myself: an audit makes no first reading (CLAUDE.md, the owner, Nov. 28, 2026). So the dated items on these pages that the reader did not enter are listed at the end as waiting for a Sonnet reader.

## What I read again

- *Keesing's*, 17979–80, the Stanford copy, as page images and text.
- The Senate staff report, the CIA's copy on the Internet Archive (CIA-RDP91-00965R000300100003-4), 18 pages: the routing slip is page 17; page 18 is the release sheet.
- Jackson, vol. 4, 78, 84 and 85, and the notes to ch. 4 (n.50 is printed on 156). Vol. 3, 123–24 and n.76 (153). From the Internet Archive's scans and text.
- *Waging Peace*, 529, 530 and 533, the Drive copy.
- Hansard, HL Deb 21 Dec 1960, vol. 227, cols. 1021–22, whole; HC Deb 21 Dec 1960, vol. 632, written answers, cols. 164–65W, whole; the day's index of both Houses (12 Lords items, 60 Commons items, 114 written answers).
- Public Papers: Eisenhower, 1960–61, 264–76 (the trip items of Mar. 2–3, 1960) and 1048–49 (the news conference of Jan. 18, 1961) and the other items of Jan. 18; Kennedy, 1961, 16 (question 29) and 352 (the note on the Board).
- FRUS 1961–63, X, doc. 108, whole.

## The points the brief named

1. **The new entries against their pages.** All are borne out, with the changes listed below. The times: the Lords question at 2:50 p.m. London (14:50Z); the address at Montevideo at 6:05 p.m. (20:05Z; Montevideo was two hours behind UTC that March); the obelisk "at approximately 3 p.m." (17:00Z, approximate); the dinner, evening, no hour; the Embassy staff at 8:15 a.m. Mar. 3 (10:15Z). The Santiago departure, the Raffo medal and the Declaration have no hour on the page.
2. **The split of `cal.1960-03-02.latin-america-trip`.** The line is now the Montevideo address alone, with its three parts. Six new entries, each one event the Papers date: the Santiago departure (264–65), the obelisk medal (266), the Raffo medal (272), the dinner toast (272–73), the Embassy staff remarks (273–74, Mar. 3), the Declaration of Montevideo (275, Mar. 3). Each is its own item in the Papers, so each is its own entry (R17).
3. **The Lords question as a parent with four parts** (ruling 114 as amended). The parent is the sitting's item, with the time; the parts are Alexander's question, Home's answer, Henderson's question, Home's answer, in the printed order, each `follows` the one before. Right as the reader wrote it. I moved all six Hansard entries to the held patch, because they now point back to W3's Dec. 19 Lords entry (`cal.1960-12-19.laos-7`), which W3 adds.
4. **Jackson names Taylor chairman where the tree has Killian.** Jackson (84) does say "under the chairmanship of General Maxwell Taylor". The Papers' note to the letter (352) names Killian Chairman and Taylor a member. The tree is right by the primary record. The Check stays, reworded to give both pages. The cite's parenthetical no longer repeats Jackson's chairman.
5. **The Check on Eisenhower's Jan. 18 answer and *Keesing's*.** Borne out. *Keesing's* (17979) has Soviet recognition of the Boun Oum Government; the Papers (1049) have recognition of "the government of Phoumi," approved by the Parliament, and name no Soviet recognition. The Check stands as written.
6. **The two cleanups.** Both written as `edit` ops in the held patch, with the bases they have once W3 is merged (read in the scratch copy):
   - `cal.1960-12-12.transition-and-staff-nsc` (`base: 50fb8688`): the reader's added Check is replaced by an edit of the note that folds W3's older Check and the routing slip into one Check sentence; `settles` names W3's older Check.
   - `cal.1961-01-25.laos-2` (`base: 317432b5`): the note now leads with the Papers (16), then *Keesing's*; the stale To check (the Papers not yet read) is dropped. The reader's `primary` op is dropped, since the edit puts the record first. The `add-words` follows the edit.

## Every change, and why

In the patch:

- **Bradshaw** (`cal.1961-03-09.transportation`): "publishers of *Bradshaw*, the railway guide"; the page does not print the title the reader gave. "Over 20,000 hours", as the page has it.
- **Spain's credit** (`cal.1961-01-05.europe-and-the-alliance-2`): the note gives the *New York Times* as *Keesing's* source and the report's day, and the To check names the report without a date the page does not give. Filed under `europe-and-the-alliance`; the series has no Spain thread.
- **Soviet supply flights** (`cal.1961-03.laos-11`): the second sentence now says plainly it is *Keesing's* reading that the refusals at Hanoi bear the reports out (R19b would take a longer comment to a gloss; this one is short and attributed).
- **The decision to replace Dulles**: the id is now `cal.1961.intelligence` (claimed in the ledger; `cal.1961-06.intelligence-2` dropped). Jackson gives only "during the summer", so the entry is `when: 1961, summer`, `date: '1961'`, `at: before 1961-06-21`, the house form for a season. The line is the decision alone. Jackson's "probably" by July 1 is his reading, so it went to a Commentary gloss. The pointer forward to a July entry went; the note points back to `cal.1961-06.intelligence`.
- **McCone's announcement** (`cal.1961-11.intelligence`): Jackson does not put it after Nov. 29; he has it before McCone's request, which came "shortly after" Nov. 29. So `when: Nov.`, no `at:`, and the Check says so. The pointer forward to a December entry went; the note points back to `cal.1961-11-28.transition-and-staff`.
- **McCone's request** (`cal.1961-11.intelligence-2`): `follows` dropped, since the two are no longer on the same day; Schuyler's name in full, "General Cortlandt V. R. Schuyler", as the page has it.
- **Cabell's memorandum** (`cal.1961-05-09.cuba-bay-of-pigs-2`): the memorandum also gives the 4:30 a.m. call on Apr. 17, when Rusk, after a call to the President, refused air cover for the shipping. That sentence is added, with Kennedy in Names and tags. Jackson's pinpoint is 124 and n.76 (153), not 123–24, and the parenthetical says what Jackson reads in it.
- **The houses at Las Barrancas** (`cal.1960-03-01.latin-america-trip-5`, the second `add-words`): the reader had the wrong people with the autograph books. On the page a dozen others follow with blocks, which Eisenhower calls their "autograph books"; the children crowd round cheering.
- **The gloss on -6**: trimmed to what Eisenhower says he thought that night. His resolve on his return is an act, not a thought, so it is now its own entry (next).
- **New entry `cal.1960-03.latin-america-trip-2`** ("Mar., after the 7th"): *Waging Peace* 530, "upon my return home" he determined to begin planning social reforms for Latin America. A dated act of the President's, by his account; the day is a Check. Claimed in the ledger.
- **The Jan. 18 news conference** (`add-words` on `cal.1961-01-18.transition-and-staff-3`): reworded to the page. The question came with the report that the United States had turned down Cambodia's call for a 14-nation conference; the answer is that a conference serves only if everyone thinks it a good idea; the trouble is the Communist bloc's will to back "wars of liberation", as Khrushchev said "yesterday". Cited to the Papers, 1049, linked.
- Kept unchanged: the seized aircraft (Nov. 1960), the Board's resignations (Jan. 20), Kirkpatrick's memorandum (by June 30, with n.50 as read), the cite, Coyne and names on `cal.1961-05-04.intelligence`, the `src` row on `cal.1961-04-16.cuba`, the first `add-words` on -5, the Khrushchev names op, the Check on Jan. 18.

In the held patch:

- **Dec. 12 and Jan. 25**: the two cleanups above.
- **Dec. 19** (the routing slip): the note gives the copy's page, 17, not "the second-last page".
- **The six Hansard entries** (moved here): the parent and the written answer point back to Dec. 19 (`See [[cal.1960-12-19.laos-7]]`); the written answer's link is the address Hansard now serves (`written-answers`, not `written_answers`, which redirects).
- **The address** (`cal.1960-03-02.latin-america-trip`, `base: 1110b77a`, `kind: expand`): his opening words to Raffo Fravega are now in the line, since Names listed him and Names lists the people in the line. The note gives the note's page, 271.
- **Santiago departure** (`-10`): del Rio into the line, for the same reason; the pinpoint is 264–65, since the note naming him is on 265.
- **The obelisk medal** (`-11`): the line now says what he said, that the medal, if earned at all, was earned by the people of the United States, with the people of Uruguay champions of freedom.
- **The Raffo medal** (`-12`): reworded to the page.
- **The dinner** (`-13`): `follows` the Raffo medal, by the printed order alone (R25c), and the note says so.
- **The Declaration** (`cal.1960-03-03.latin-america-trip-4`): `follows` the Embassy remarks, and the departure (`cal.1960-03-03.latin-america-trip-2`) now `follows` the Declaration, both by the printed order alone, said in the note and the basis.
- Kept: the Dec. 19 entry otherwise, the `follows` op putting the Santiago departure after -6, the Embassy remarks, the cite of *Waging Peace* 533 on the Mar. 7 entry.

## What the merger must do

1. Merge W3 first.
2. The patch (`inbox/2026-12-10-small-readings-w4.yaml`) does not depend on W3 and can merge before or after it.
3. Then the held patch. Before merging it, retake the three edit bases with `./bib show`: `cal.1960-03-02.latin-america-trip` (1110b77a), `cal.1960-12-12.transition-and-staff-nsc` (50fb8688), `cal.1961-01-25.laos-2` (317432b5). These are the revs in a scratch copy with W3 merged; if W3 changes before it merges, they will differ.
4. Duplicate flags: take `keep` on every new entry of this part. All are distinct events. W3's `cal.1961-01-25.laos-2` also carries a flag against `cal.1961-01-25.laos` (Souvanna's claim); it is distinct, so `keep`.
5. No `combine` is needed. No other open patch (W3, X5–X7, Y9–Y19) holds any of these events.

## The ledger and the people file

Ledger: claimed `cal.1961.intelligence` and `cal.1960-03.latin-america-trip-2`; dropped `cal.1961-06.intelligence-2`. People: the reader's seven rows stand (ruling 172); the audit added none.

## Left, waiting for a Sonnet reader

These are dated items on the pages of this part that no entry holds yet. Under R0 and R18 each is an entry; an audit makes no first reading.

- **Public Papers, Jan. 18, 1961 (Eisenhower)**: the statement on the report on Cuban refugees; Executive Orders 10912 and 10913; the statement on the petroleum import proclamation; the message with the report on aeronautics and space; the Medal of Freedom citations to Douglas, Gates, Gray, Herter, Kistiakowsky and Goodpaster; the letter to Flemming on the Advisory Committee on Government Organization; the letter to Gates directing action on the balance of payments; Proclamation 3391 (the Chesapeake and Ohio Canal National Monument); Proclamation 3390 (the trade agreement with Honduras). The Economic Report is already in the tree.
- **The Jan. 18 news conference itself** (Public Papers, 1960–61, ending 1049; 10 to 10:29 a.m.): under ruling 114 as amended it could be a parent with each answer a part. That needs the whole conference read.
- **Hansard, Dec. 21, 1960** (dropped: the owner, Dec. 16, 2026; not to be read): the other 11 Lords items (among them the Weights and Measures Bill, assistance for emigrants, the cost of the United Nations Congo operations, British trade advertisements in Russia, the Bechuanaland Bushmen, messages from the Queen, the Betting Levy Bill, the consolidation bills, local government in Greater London); the 60 Commons items; the 113 other written answers.
- ***Waging Peace* 532–33**: the order of Mar. 17, 1960 to the CIA on Cuba, to check against the tree's Mar. 17 entry, and the rest of those pages.
- ***Keesing's* 17980**: the history of *Bradshaw* before the span, which by ruling 121 is named in the Mar. 9 entry if anywhere; the reader did not take it up.
