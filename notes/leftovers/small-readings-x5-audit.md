# Small readings, part x5: the audit (Dec. 10, 2026; Opus)

Patch `inbox/2026-12-10-small-readings-x5.yaml`, corrected in place. `./bib patch-check` gives 0 errors. The reader's note is `notes/leftovers/small-readings-x5.md`.

R0 of the reader's brief was followed whole: only the reader's brief and the owner's dated words limit what is an entry. One thing in the task was disregarded, under R0: the request to put resolution 793 "in the `follows` chain of its siblings". The six resolutions carry only their serial numbers as an order, and R25c says the number alone is no order. So the patch has no `follows` among the resolutions; the reader's five such ops were removed for the same reason.

## What was read again

- ECOSOC resolutions 792 and 794–798 (XXX), pp. 17–20 of the 30th session's resolutions, as page images from documents.un.org. Every one is dated "1132nd plenary meeting, 3 August 1960".
- The *Department of State Bulletin*, Nov. 14, 1960, pp. 739–768, as page images (Internet Archive). The text layer was not trusted for figures or dates.
- The 1960–61 Public Papers, item 332, pp. 784–791, and item 338, p. 807 (govinfo PDF).
- FRUS 1958–60, IX, doc. 220, nn. 1 and 6, and FRUS 1958–60, I, doc. 208, nn. 1–2, for the old lines the Bulletin now settles.

## Changes, with the page

- ECOSOC 792 (p. 17): the line now names the Administrative Committee on Co-ordination's autumn 1960 session and its report to the Council's 32nd session, as the text says.
- ECOSOC 795 (p. 18): "improvements in their emoluments and conditions of service considered", the text's words.
- ECOSOC 796 (p. 19): "to review the public administration programmes", the text's words.
- The parent of Aug. 3 no longer says that resolution 793 is its own entry; 793 is a part of the same sitting (ruling 114 as amended).
- `cal.1960-10-10.trade` (p. 759): the act is the President's, so the line begins "Eisenhower concurs" and the entry has his name tag and "Names: Eisenhower."
- `cal.1960-10-19.testing`, the First Committee (pp. 760–768). The footnote on p. 760 reads Oct. 19 on the page image; the text layer's "Oct. 10" is a misprint of the scan. Wadsworth speaks of the Soviet statement "this morning" (pp. 762, 763, 768), so he spoke after it, and perhaps at a later sitting. The parent now says only that the Committee debates disarmament, the Soviet representative speaks, then Wadsworth. A new part, `cal.1960-10-19.testing-3`, records the Soviet speech by Wadsworth's account, in the morning band (Eastern time), cited to pp. 762–63 and 768. A `follows` op puts Wadsworth's part (`-2`) after it, on p. 762.
- `cal.1960-10-20.united-nations-3`, the Commonwealth Club (Papers 784–791; Bulletin 743–746). The time (9:10 p.m. Pacific, 05:10 UTC the next day) and the place (the Sheraton Palace Hotel) are right. The reader's note said the Papers print the as-delivered text; it is the Bulletin's footnote that says so. The parentheticals now say what each source says.
- The Diệm message (Bulletin 758). The tree already holds it as `cal.1960-10-26.vietnam`, from the Papers (807) and FRUS; the reader's new entry was a duplicate (R59, no. 8). The add of `cal.1960-10-22.vietnam-2` is gone and its ledger claim dropped. On the existing entry the patch now adds the Bulletin's cite, the message's figures (over 1,200,000 children in elementary school, three times as many as five years before) and its words on whose responsibility independence is, a `variant` on the date (the Bulletin's "October 22, 1960") and a Check on the day. A new entry, `cal.1960-10-25.vietnam`, records the White House release of Oct. 25, the act the Bulletin dates; it points back to Goodpaster's approval of Oct. 24.
- `cal.1960-10-24.africa-2`, Satterthwaite (pp. 752–757): "Amherst, Mass.", the State at first mention. The figures check (26 and 25, 20 embassies, $63 million in 1957 to some $225 million).
- `cal.1960-10-27.africa`, Proclamation 3376 (p. 757). The Federal Register was not read, so its cite moves behind "To check:" (the Bulletin's footnote 1 gives it) and the Bulletin stands first (R35a). The content holds.
- `cal.1960-10-28.cuba-13` (pp. 747–748): its Check now points back to Dulles's report of the first major Bloc arms shipment, Sept. 10 (`cal.1960-09-29.cuba`). Both "By Oct. 28" entries hold as the note's account (R15a); the calendar has neither under another day. The second sentence of `-13` repeats a clause of x4's line on the note (`cal.1960-10-28.united-nations-3`); it is kept, as the account of Cuba's act, not of the note.
- `cal.1960-10-26.europe-and-the-alliance`, Merchant (p. 751): he says "We gather this morning". The entry gets the morning band (Eastern time) by an `edit`, and the words go into the cite's parenthetical.
- `cal.1960-10-28.trade`, GATT (pp. 758–759): the delegation is part of the act (R33b). The added words now name Becker (vice chairman), Butler (assistant chairman), Overton and Corse (special advisers), with a `names` op and their tags.
- The Berlin notes (pp. 748–751).
  - Sept. 12 (`cal.1960-09-12.berlin-and-vienna-2`): the Bulletin's footnote 2 has the Embassy deliver the note at Moscow, so the place is Moscow. The note protests the travel decrees of Aug. 30 and Sept. 8, not a "closing of the Berlin border", which was FRUS's gloss. The reader's edit put the Bulletin first, so it is not `kind: expand` (R8a keeps the first record first); it is now `kind: correct`, with a sentence naming the settling record.
  - Sept. 26 (`cal.1960-09-26.berlin-and-vienna-3`): the Soviet note (pp. 750–751) does not deny responsibility, as FRUS's gloss had it; it says the question is the German Democratic Republic's, and that movement between the two German states can be decided only by those states. It blames the Western occupation authorities, not the garrisons, for misusing the air corridors. The line is rewritten to the text, `kind: correct`, with the settling sentence.
  - Oct. 26 (`cal.1960-10-26.berlin-and-vienna`): the old line stands. The Bulletin (pp. 749–750) goes in first by a `primary` op, and the U.S. note's substance by `add-words`. The reader's `expand` had moved FRUS from first place.
- Checked and left as they were: Herter (739–741), Wadsworth on U.N. Day (742), Amistad Dam (742–743), Brandt's Freedom Bell letter (751), the Tariff Commission reports of Aug. 18 and Aug. 30 (759), the ECOSOC parts 794, 797 and 798.

## For the merger

- Merge after x4. The duplicate warnings are for distinct acts: the ECOSOC parts of Aug. 3; `cal.1960-08-30.trade-2`; `cal.1960-10-18.berlin-and-vienna-2`; `cal.1960-10-19.testing-2` and `-3`; `cal.1960-10-20.united-nations-3`; `cal.1960-10-24.africa-2`; `cal.1960-10-28.cuba-12` and `-13`. Each takes `./bib resolve ID --take keep`.
- The ledger: `cal.1960-10-22.vietnam-2` dropped; `cal.1960-10-25.vietnam` and `cal.1960-10-19.testing-3` claimed for this patch.
- Resolution 793: after x4 merged (commit 6299bb6f), the patch's last op is an `edit` on `cal.1960-11-22.united-nations-4` (base 75ab3eb7) that sets `part_of: cal.1960-08-03.united-nations`. It adds no `follows` (R25c, above). With 793 now on Aug. 3, the parts 792 and 794–798 are also flagged as possible duplicates of it; each is a distinct resolution and takes `--take keep`.
- The ids `cal.1960-08-03.united-nations-8` to `-14` are x6's claims (resolutions 791 and 799–804), not duplicates of this patch.

## Waiting (for a Sonnet reader, then an audit)

Not reached by the reader, and on the x6 list now: the Bulletin's p. 770 treaty table; ECOSOC 791 and 799 onward; the acts of June 27, July 2 and Aug. 16, 1960 that Wadsworth recounts; tel-00492; A/C.1/SR.1157; the press of January–April 1961.

On the pages read, not entered, and not on the x6 list:

- Bulletin p. 769: Wadsworth's statement may run on to it.
- The Freedom Bell ceremonies of Oct. 20 at Berlin (751).
- The West German gatherings in West Berlin, Sept. 1–4, and the East German decree of Aug. 30, as the two notes report them (748–750).
- The Soviet bloc's procedural fight in the First Committee the day before Wadsworth spoke (Oct. 18), by his account.
- Satterthwaite's account (752–757) of the White House reception "ten days ago" (the tree has `cal.1960-10-12.africa`), of the posts at Abidjan and Brazzaville raised to embassies in August, and of Henderson's tour (the tree has `cal.1960-10-14.africa-2` and `cal.1960-10-17.africa-3`).
- Whether the Public Papers or the APP print the White House release of Oct. 10 on bicycles and figs.
- The Federal Register text of Proclamation 3376 (25 Fed. Reg. 10387).
- E/SR.1132, the record of the 1132nd meeting, for the order in which the resolutions were adopted.
