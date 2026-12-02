# Audit of FRUS, Mar. 27–31, 1960, list 8 (patch inbox/2026-12-02-frus-1960-03-8.yaml)

Opus audit of the Sonnet reader's patch, Dec. 2, 2026. I read all 26 documents of `notes/frus-reading/1960-03-8.tsv` again, whole, with their notes, from `sources/frus-text/1960-03.json.xz`, and doc. 370 of FRUS 1958–60, VII, pt. 2, which the reader also used. I also read FRUS 1958–60, VII, pt. 1, doc. 111 for the place of the Trade Committee meeting, and II, doc. 403 to test the day of Canada's proposal. I checked each line against its document, and each add against the tree, the ledger and patches 6 and 7. Patches 5 and 6 were merged into the tree while I worked, so I tested against them as tree.

## Counts

- Ops read in: 104 (100 adds, a place-key, an add-words, a names op, a primary).
- Adds held as written: 68.
- Adds corrected: 32. One of them, the De Gaulle–Khrushchev talk on Germany, is re-dated from "By Mar. 28" to Mar. 24 under a new id, cal.1960-03-24.europe-and-the-alliance-france; the old claim, cal.1960-03-28.europe-and-the-alliance-france-3, is released in the ledger.
- Ops struck: 1, the `primary` on cal.1960-04-01.africa. Doc. XIV/349 n.5 names Lodge's statement of Apr. 1 but says nothing of Resolution 134 or the vote, so it cannot stand for that line. It is replaced by an add-words, "Lodge speaks for the United States.", with the record as its text, and a names op for Lodge.
- Added: 12 new entries, an `edit` on cal.1960-04-04.soviet-union, and a `primary` on cal.1960-02-24.vietnam-4. The patch now holds 119 ops: 112 adds and 7 other ops.
- `./bib patch-check`: 0 errors, 100 warnings. All 100 are duplicate or "one event?" flags between acts that are really separate (below).

## The main corrections

- Skybolt and Polaris (VII, pt. 2, 369–372). Doc. 370 shows a separate act the reader left out. At the end of the morning meeting at the British Embassy on Mar. 28, Herter told Macmillan that the President would discuss the assurances at Camp David. It is now its own entry, cal.1960-03-28.europe-and-the-alliance-britain-3, and the private talk at Gettysburg follows it. The President's memorandum of Mar. 29 lacked a place; it now has Camp David, as the document heads it. Kohler's remark that Macmillan's statement for Parliament must change is now in the line. Macmillan's memorandum now records the understanding that Washington will confirm the statement publicly. The Blue Streak entry cited "n.2" for a note that is n.1. Its Check on the day is replaced by a Check on who spoke, since doc. 372 says either Macmillan or the Minister of Defence would make the statement. Doc. 369's note pointed forward to cal.1960-03-28.testing; that link is taken out.
- The Six and the Seven (VII, pt. 1, 113). The trade meeting of Mar. 29 now has Paris for its place, from doc. 111, and its Check on the place is gone. The Amory letter's note pointed forward; that link is taken out. The Mar. 28 line is cut to about 100 words.
- Seismic research (III supp., 553, 554, 556). The paper's clause on 5 kilotons said more than the page does, and is corrected. One part of the Mar. 30 conference had "See" after "Names:"; the order is fixed.
- The OCB, Mar. 30 (II, 405; X, pt. 2, 99). The parent line said the Board concurred on Poland but cited only doc. 405, which does not say so. Doc. 99, n.0, is now cited for it. Merchant, named in the note, is now in the line.
- Vietnam (I, 125). The tree already holds the commando directive of Feb. 24 (cal.1960-02-24.vietnam-4). The reader's "Feb. 18–24" entry is now the Feb. 18 instruction alone. Doc. 125 is added to the Feb. 24 entry as a `primary`, its parenthetical limiting it to the directive. The Feb. 18 entry's link to Feb. 20 pointed forward and is gone. ARVN's refusal of MAAG's Mar. 1 recommendation is a separate, later act, so it is now its own entry, "By Mar. 29". "General Ty" is the only name the record gives, so that entry now carries "Check: General Ty's full name."
- Indonesia (XVII, 246). Hatta's remark of Mar. 26 had a forward link to Apr. 1; it is taken out.
- Trombay (XV, 255). The record dates three acts the reader left out, and each is now an entry: the Department's telegrams to New Delhi of Mar. 18 and 22; the request from the Office of South Asian Affairs, through Martin, that Dillon approach the DLF ("By Mar. 30"); and the bids due Apr. 8. Adams's line no longer carries the request, and it follows that entry.
- Africa (XIV, 24, 347, 349). Two paper entries, Mar. 18 and Mar. 22, named and tagged Satterthwaite, who is not in their lines; the name and tag are removed. Wilcox's address had a broken note ("text in"); the Bulletin now stands behind "To check:". The record dates three acts the reader left out, now entries: Wilcox's tour of Africa, Jan. 21–Feb. 19; Thayer's work with the foundations; and the arms-policy group ("By Mar. 30"). Satterthwaite's and Crowe's lines are cut to about 100 words.
- Argentina and Panama (V, 215; V supp., PM–37). The Mar. 14 line described the document instead of the act; it now gives the act. The Panama memorandum had a forward link to Apr. 6. It now points back to the two patch-5 entries that are in the tree: cal.1960-03-21.latin-america-panama (the White House meeting) and cal.1960-03-11.latin-america-panama (the Policy Planning study). Its Check on the study's date now cites both of the dates the records give. Two acts the reader left out are now entries: the Joint Chiefs' study, begun at Merchant's request; and the Canal Company's study of a sea-level canal, due before the Cabinet in May (both "By Mar. 29").
- Financial aid to Latin America (V supp., ETA–31). Upton's letter is an act of its own and is now an entry ("By Mar. 31"); the Mar. 31 conversation follows it. Rosenson's memorandum was folded into Rubottom's memorandum of May 5; it is now its own entry ("By May 5"), and Rubottom's follows it.
- France and Germany (IX, 106, 107). Couve said the talk on Germany came on "the second day", and the tree has Khrushchev in France from Mar. 23, so the talk is now dated Mar. 24, with a Check. The two reports of Mar. 28 now point back to it. Couve's account to Houghton is now "By Mar. 29", since the telegram does not date the talk. The line no longer says that four paragraphs are not printed; the note says it.
- Herter's speech of Apr. 4 (cal.1960-04-04.soviet-union). Doc. 107, n.2, places the speech at Chicago, before the National Association of Broadcasters. An `edit` (base 24470e4c) sets `place: chicago` and drops "Check: the place." (`settles`). The reader's add-words now records what the speech said, not how its text was revised; the revision is its own entry, of Mar. 31.

## Duplicates

No add duplicates an entry in the tree, the ledger, or patches 6 and 7. The nearest cases:
- The commando directive of Feb. 24, already in the tree, is handled above.
- Patch 7's cal.1960-03-17.european-community-2 (London's talks on the Trade Committee) is a different act from Amory's letter.
- Patch 6's cal.1960-03-29.vietnam-2 (the Joint Chiefs approve Lemnitzer's memorandum) is a different act from ARVN's refusal.
- Patch 6's Mar. 22 Law of the Sea line counts the Canadian proposal as tabled, which would conflict with doc. 406's "introduced on March 24". I read doc. 403: it only "presumably" assumes the proposal tabled, so there is no conflict, and the Mar. 24 entry stands.

At the merge, take `keep` on every one of the 100 flags. Each pairs this patch's own separate acts, or this patch with a tree entry of the same thread and day that is a different act: the Rumanian claims (Mar. 30), the Pentagon conference (Mar. 18), the special-forces exchanges of Feb. 18, the Cairo secretariat (Mar. 19), and patch 6's Castiella entry (Mar. 23).

## Ops on another patch's entries

None. The reader left out links to two of patch 6's entries, which are now in the tree, and I wrote them: cal.1960-03-11.foreign-aid (the Development Assistance Group), linked from Satterthwaite's memorandum; and cal.1960-03-23.united-nations-2 (the U.S. proposal at Geneva), linked from the Mar. 24 and Mar. 31 Law of the Sea entries. Patch 5's cal.1960-03-23.transition-and-staff-nsc is not in the tree or the ledger, so the OCB entry gets no link to it.

## The day's order

I read the days of the patch together. These links rest on the records' own words:
- the morning remark at the British Embassy, then the afternoon talk at Gettysburg, then the 10 p.m. draft;
- the three exchanges of Mar. 29;
- the state of emergency, then Crowe's telegram;
- Nicaragua's note, then the instruction to reply, then the call;
- Upton's letter, then the conversation of Mar. 31;
- the request from South Asian Affairs, then Adams's memorandum;
- Rosenson's memorandum, then Rubottom's of May 5;
- Dowling's telegram, then the revision of the speech.

The nine parts of the Mar. 30 conference keep the minutes' order, which the minutes mark ("next", "then", "concluded"). I left no pair open on any source I could read.

## What I did not enter

- The final texts sent to Paris on Mar. 29 (VII, pt. 2, 370), and Herter's statement sent to Managua on Mar. 24 (NI–20, n.2): both are transmittals (R18).
- The trip of the Nicaraguan opposition leaders to Costa Rica "a few months ago" (NI–20). The report allows a date before Jan. 6, 1960, outside the span. This is the one case where I applied R18 on an unsettled date; the owner may want it entered with a Check.
- Quintana's return home on "Sunday", and his car accident (NI–20): personal matters of a minister the calendar does not follow (R18, private).
- The Greek talks with the EEC (XIV, 24), which are reported as going on, with no act or day.
- The acts of 1958 and 1959 in PM–37 and XIV, 24, which fall outside the span.

## What waits

- The telegrams FRUS names but does not print stand behind "To check:" in each entry. The Indonesian ones are in the volume's microfiche supplement, which is not in `sources/frus-text/`.
- Doc. X, pt. 1, 350 (Nicosia) is a heading only: its text is not declassified.

## What I disregarded under R0

Nothing in my brief narrowed what is an entry.
