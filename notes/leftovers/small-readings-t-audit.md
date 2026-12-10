# Small readings, part t: the audit

Audited Dec. 9, 2026, by Claude (Opus), from `notes/briefs/small-readings-audit.md`.

## What was checked

The part is a first reading of Eisenhower, *Waging Peace, 1956–1961* (1965), `w.eisenhower-white-house-years`: 531 (last paragraph), 532–33, 612, 615–16 and 712–16 (Appendix BB).

The files are the patch `inbox/2026-12-09-small-readings-t.yaml` and the reader's note `notes/leftovers/small-readings-t.md`.

The copy is the Drive's PDF of the book, 826 pages. The printed page is the file's page less 70 at 531–33 and less 78 at 612–17 and 712–16. Each page was read in the text layer, and 713's figures on the page image.

Every op was held against its page. The tree's entries on each day were searched, by thread, by date and by words, with the ledger, part M's merged patch and part R's queued patch.

`./bib patch-check` on the patch: 0 errors, 28 warnings. Every warning is a "one event?" or "duplicate of?" flag. Each pair was read, and each is a distinct act.

`python3 tools/daybook/leaveouts.py` on this note prints seven lines. Each names an item that is entered, here or by part U ("no day" and "no entry in the tree" describe the item, not a ground for leaving it out).

## The trip, 531–33

- The four entries dated by the trip (`cal.1960-02-23.latin-america-trip-4` to `-7`) are each one act: the private talks with the four Presidents on Castro and investment; the pledge of non-intervention; the urging of social reforms; the refutation of the charge of imperialism. The page gives no day for any, so each is dated by the trip, Feb. 23–Mar. 2, with a Check (R15). The tree holds none of them.
- `-4`: "so similar as to appear coordinated in advance" is Eisenhower's later judgment. It is moved from the line to the entry's gloss (R19b). The Presidents' words stay in the line. The line now gives his point to them as the page has it (investment from abroad will dry up unless Castroism is repudiated), and the second refusal the page records (none would admit Cuba was holding back his country).
- `-5`: the page's second assurance, to all he met, of every people's right to follow its own destiny, is added to the line.
- `-6`: the sentence that he "realized" the United States would have to press for social change is his account of his thinking, not an act. It is moved to the gloss (R19b). The line keeps the urging.
- `-7`: the line adds the rest of n.18 (no acre annexed after the last three wars) and the body's sentence that he turned the charges against Castro and Communism. The second is cited to 532, the first to 532 n.18 (R35a). Castro is now named and tagged.
- `cal.1960-02-29.latin-america-trip-4` ("We repudiate dictatorship," Santiago): holds. Dated by the days in Chile.
- `cal.1960-03-01.latin-america-trip-3` (the address to Chile's Congress, Alessandri's arms plan): holds, and is kept. The tree's `cal.1960-02-29.latin-america-trip` names this address in a line that also holds the talks with Alessandri and the joint statement, three acts in one entry. The new entry is the address as its own act (R17). The Public Papers item stays under "To check" here, since this reader did not read it.
- Added by the audit, then withdrawn: Eisenhower's toast to the President of Argentina ("Give private capital the right conditions"), in the paragraph of 531 the reader read. The reader did not enter it. Part U, reading all of 531, claimed it as `cal.1960-02-26.latin-america-trip-3` minutes after this audit claimed it. This audit dropped its claim so that the item is entered once, by part U.

## 612

- By Sept. 30 (`cal.1960-09-30.cuba-5`, Nicaro and the tariff preference; `-6`, the evacuation): hold. Dated by the page's "by the end of September 1960" (R15a). The tree has no entry on either.
- `cal.1960-10.cuba-3`, the October letter: holds. Its note pointed forward ("See [[cal.1960-11-01.cuba]]"); a note points back only. The link now stands in the Check. The date is quoted.
- `cal.1960-10-19.cuba`: the add-words now say what Mueller and Dillon recommended as the page has it (all exports barred but medical supplies and non-subsidized food). The `cite` op is cut: it stood for the whole line, and 612 does not bear the ban of Oct. 19, Eisenhower's approval of Oct. 13 or Bonsal's recall. The add-words carry the cite for their own words.
- The vote of 41 to 0 with 11 abstentions: the reader put it into `cal.1960-12-16.laos` with a cite, add-words and a Check. The page dates it only "in the final weeks" of the administration and gives no day. Putting it on Dec. 16 stated a day the page does not give. The three ops are cut, and the vote is its own entry, `cal.1961-01-20.laos-4` (By Jan. 20), as the reader dated the other two acts of the same paragraph. Its Check says it may be the National Assembly's act of Dec. 16.
- Eisenhower's regret over Laos and his view that the policy was correct: the reader left them as "a judgment". R19b puts later judgment in the gloss. It is the gloss of `cal.1961-01-20.laos-4`.
- `cal.1961-01-20.laos-2` (the charge against the Soviet Union and North Vietnam): holds. `-3` (Boun Oum's announced drive): holds; "Plaine des Jarres" is now "Plain of Jars", the series' form (R19a).
- `cal.1961-03-11.laos` (n.15, the offensive): holds. The tree has no entry on it. The parenthetical "(Eisenhower's footnote of 1965)" is cut.
- n.15's last sentence: the Pathet Lao held most of Laos "as of this writing nearly four years later". The reader left it as no event; a condition is no ground (R18). It is entered as `cal.1965.laos`, dated by the book.
- `cal.1961-03-23.laos`: the `cite` op is cut (it stood for the whole line: the maps, the fleet, SEATO). The add-words keep the quotation, now "by Eisenhower's account". The Check stays. Eisenhower's reading of the statement (that it implied a change of policy) goes in the gloss, by an `edit` with base `6d92774c` that sets only the gloss.
- `cal.1962-06-23.laos`: the `cite` op is cut for the same reason; the add-words (the ministries) stay. The page dates the government "by June of 1962" only, so the entry's Check on the day stands.

## The farewell address and the news conference, 614–17

- `cal.1961-01-17.defense`: the entry's primary record is the Public Papers, Farewell Radio and Television Address, 1960–61 Pub. Papers 1035, and the entry's claim map ties it to both parts of the line, the "military-industrial complex" and the "scientific-technological elite". So the second quotation stands on the Public Papers, by the tree's note. Eisenhower prints only some paragraphs of the address, and that passage is not among them. That is no fault in the entry. The reader's `check` op is cut. The `cite` now names 616, the page of the first quotation, for that part alone, without the long parenthetical.
- The add-words (his unease at peacetime military spending, and his choice of the last address to warn of it) stay, as his account (614–16). "The most quoted section" is his 1965 remark; it goes in the gloss by an `edit` with base `242c4075` that sets only the gloss.
- The figures on 615 (military budgets under $12 billion, 1947–50; the decision of mid-1953) are Eisenhower's narrative, not the address's text, which the reader's note took them for. Both are before the span (R1), and are passed over on that ground.
- `cal.1961-01-18.transition-and-staff-3`, the final news conference: the tree has no entry for it. The daybook lists the Public Papers item ("The President's News Conference", Jan. 18, 1961), so it is named under "To check". The time range was wrong for the house's "morning" band (6 a.m. to noon): now 11:00 to 17:00 UTC.

## Appendix BB, 712–16, and the meeting of Dec. 6

- The memorandum bears part M's words on `cal.1960-12-06.transition-and-staff`: Kennedy's agenda had Berlin, the Far East and Cuba as its first three items, and he had been briefed by Allen Dulles "a number of times" (712). It also bears the line's "The White House staff, the NSC, NATO, the balance of payments" (712–15) and the advice against reorganizing (713). It does not name Herter, Persons or Clifford, nor bear the talk on carriers or Herter on Berlin.
- The note already prints "Eisenhower's account: [[w.eisenhower-white-house-years]], 712–716", with no row in the claim map. The reader's `cite` would have printed the card at 712–716 a second time, with a long parenthetical, for one clause. It is replaced by four `src` rows that tie that item to the parts it bears out.
- The add-words are rewritten to the page. Cut: that he "calls the Joint Committee on Atomic Energy unneeded" (that is the memorandum's own aside; what he told Kennedy was to deal with Congress through the Foreign Relations and Defense committees), and the advice against reorganizing (already in the line). Added: the Symington Committee's report, which Kennedy raised and Eisenhower let pass; the Defense figures ($42 billion a year, $6.5 billion on weapons research and testing, $23.5 billion on personnel and equipment, from the page image of 713); NATO and the ballistic missile proposal; the twenty minutes on the balance of payments and Anderson's forty-five. Kennedy's wish to keep Goodpaster is "a month or two", as the page has it.
- `cal.1960-12-06.transition-and-staff-3`, the call to General Decker that evening: holds, and follows the meeting. The time range was wrong for the house's "evening" band (7 to 10 p.m.): now 00:00 to 03:00 UTC, Dec. 7.
- No `follows` link is set between part R's `cal.1960-12-06.transition-and-staff-2` (the memorandum dictated "immediately after the meeting", 603) and the call (716, "that evening"). The memorandum itself records the call, so it was at least finished after it. Pages read: 603 and 716. They give no order.

## For the merger

- The order: part R before part T. Both add words at the end of the Dec. 6 line. Part R's words (603: Kennedy came alone, and what else they talked of) come first, and part T's ("By his memorandum ...") after them.
- When merging part R, drop two of its `check` ops. The first is on `cal.1960-12-06.transition-and-staff` ("Check: [[w.eisenhower-white-house-years]], 603 names Cuba among the subjects ..."): 712 now bears those words. The second is on `cal.1961-01-17.defense` ("Check: the words the line quotes, in the address as Eisenhower prints it (... 615 and after), not yet read."): 616 now bears the first quotation, and the second stands on the Public Papers. Keep every other op of part R.
- If part R has already been merged with those two Checks, take them out of the two notes by an `edit` that lists each in `settles:`.
- Settle the duplicate flags with `./bib resolve ID --take keep`. Each new entry is a distinct act.
- The two `edit` ops (bases `242c4075` and `6d92774c`) set only the gloss.

## What waits

- For a Sonnet reader: the Public Papers transcript of the news conference of Jan. 18, 1961, and the Public Papers text of the address to Chile's Congress, Mar. 1, 1960 (whether "We repudiate dictatorship" is in it). Neither was read by this reader; the audit did not read them.
- For a Sonnet reader: *Waging Peace*, 611, for the setting of the Laos paragraph on 612 (whether the vote of 41 to 0 is the investiture of Dec. 16 or a later vote).
- For part U, now reading 531, 617–18 and 717: the toast to the President of Argentina (its own claim, `cal.1960-02-26.latin-america-trip-3`).
- A later pass (the session's own suggestion, for the bottom of the queue): `cal.1960-02-29.latin-america-trip` holds three acts (the talks with Alessandri, the joint statement, the address to Congress). It could be split, the address's Public Papers cite moving to `cal.1960-03-01.latin-america-trip-3`.

## Disregarded under R0

Nothing in the audit brief narrowed the work. The reader's note left two items as "no event" and "a judgment" (n.15's state of Laos in 1965; Eisenhower's regret); R18 gives no such ground, and both are in, one as an entry and one as a gloss.
