# Audit of the FRUS reading of July 9–15, 1960 (patch `inbox/2026-11-29-frus-1960-07b.yaml`)

The owner's words, Nov. 29, 2026: "Do a reading run on uncited FRUS documents for the first half of July 1960." Audited Nov. 29–30, 2026 (Opus). The patch was corrected in place; `./bib patch-check` shows 0 errors. Nothing merged, built, committed or pushed.

## What was read

All 49 documents of `notes/frus-reading/1960-07b.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-07.json.xz`; and, to settle questions the patch raised, FRUS 1958–60, III, doc. 257 (its n.5 names the July 9 letter to Macmillan), X, pt. 1, docs. 159 and 161 (the documents either side of doc. 160), VII, pt. 2, docs. 379 and 381 (either side of doc. 380), and V, microfiche supp., docs. PE–44, PE–45 and PE–47 (either side of PE–46). The calendar's entries of every day the patch touches, and the ledger, were read for duplicates, and the first reader's patch of July 1–8 (`2026-11-29-frus-1960-07a.yaml`) for the events both patches add. The two new cards were held to Open Library's records (Alexander's) and to the FRUS citation (*Congo 1960*: no catalogue record was reachable from here).

## Counts

- The reader's ops: 95 adds, 17 additive ops on entries already in, 1 edit. All checked against their pages.
- Struck: 2 adds as duplicates (below; a third was struck and then restored), 1 add re-dated under a new id (the airport arrival, July 15 to July 14), 1 `primary` (doc. 123 on `cal.1960-07-13.congo`: it bears out the draft's withdrawal paragraph, not the resolution), 1 `follows` (the Congo item after the Cuba item of July 15: it rested on the agenda's numbers alone, which by owner-rulings 55–56 give no order, and doc. 126 shows the Congo discussion before Cuba's).
- Changed: 62 of the reader's adds corrected (who called whom, a caller's place first, tags and names, a wrong telegram number, the day of the Bunche cable, the time fields, a thread, words the page does not bear); the edit on `cal.1960-07-15.congo-lumumba` now sets `part_of` and the place, not the hour; the two add-words on it corrected (Twining and Douglas, not Dulles and Herter, gave the aircraft's arrival and numbers).
- Added: 81 new entries, besides the re-dated one (each claimed in the ledger), and 13 additive ops (cites, checks, to-checks, add-words) on entries in the tree or pending in the July 1–8 patch.
- Patch now: 175 adds, 1 edit (base f3dea632), 28 additive ops.

## The NSC meeting of July 15

The reader split the 451st meeting into five free-standing entries, each pointing back to the Congo item. R17 makes one meeting one entry, and the house form for one event with several matters is the subentry (`notes/guide/entries.md`, "Standing conditions and subentries"). The audit made a parent, `cal.1960-07-15.transition-and-staff-nsc` (the meeting, 9 a.m., Herter presiding, Eisenhower absent; the five memoranda as its record), and made the five items its subentries: the Congo (`cal.1960-07-15.congo-lumumba`, by the edit), Cuba, the RB–47, the Near East and antitrust. Only the parent carries the hour. No order is linked between the items. The parent is filed under the NSC system thread as the body's own thread, as the Presidium sessions are filed under the Soviet leadership; this is a default the session may want to record in `notes/owner-rulings.md`. Herter's word on the ninety-page Cuba paper moved from the paper's entry into the Cuba item. The President's approval of the actions on July 19 is now its own entry, apart from Gray's briefing at 5:30 p.m. Docs. PE–46 and 380 stay as records of unknown subject; PE–46 is now filed under Peru, the compilation it is printed in. Doc. 160 stays on the RB–47 item with its Check, which now names the RB–47 documents either side of it.

## Duplicates

- `cal.1960-07-08.congo-2` (the State–JCS meeting of July 8 on helicopters) is the meeting the July 1–8 patch enters as `cal.1960-07-08.cuba`. Struck; the helicopter request goes into that entry by `add-words`, with `also: congo` and a to-check, applied when it lands.
- `cal.1960-07-08.berlin-and-vienna-2` (Khrushchev's Vienna press conference) is the July 1–8 patch's `cal.1960-07-08.berlin-and-vienna`, which holds it with the same sources. Struck; links to it removed.
- `cal.1960-07-09.testing-2` (Eisenhower to Macmillan, telegram 219) is the letter the July 1–8 patch enters as `cal.1960-07-09.testing` from doc. 257 n.5. The audit first struck ours, then found that the other audit had released its claim to `cal.1960-07-09.testing` in the ledger while its patch file still holds the entry. Ours is kept, reclaimed, with doc. 257 n.5 and Goodpaster added. If the July 1–8 patch keeps its entry too, the merger should `./bib combine cal.1960-07-09.testing-2 cal.1960-07-09.testing`.
- Checked and not duplicates: Bunche's and Hammarskjöld's cables (no entry in the tree or the ledger); Macmillan's letters of July 2 and 22 (none); the OAS Council of July 16 and 18 and the Security Council of July 18 and 19 on Cuba (none); Herter's concurrence of July 21 (none); the carrier (none; its sending is now an entry, with the two arrival days as a Check). The first UN units' arrival is already in `cal.1960-07-15.congo`; the patch cites docs. 126 and 128 there rather than adding it.
- Dillon's tour: our entry is his departure on July 9 (and, new, his stop at Geneva on July 10); the July 1–8 patch has his days in Yugoslavia, July 18–19. Distinct.
- Every "a duplicate of ...?" warning `patch-check` prints is between distinct acts of one thread and day: the merge should settle each with `--take keep`. There is no true duplicate left in the patch.

## Corrections worth naming

- Doc. 325's "Embtel 81" is telegram 8 with its footnote figure run on (the same for "Deptel 11602", "Embtel 33"); the reader's to-check of a "telegram 81" is struck.
- Doc. 118: Hammarskjöld telephoned Herter. Docs. 120 and 121: the memoranda do not say who placed the calls; the lines no longer say Herter telephoned. Doc. 115 does not name Lodge; his name and tag are out of that entry.
- Docs. 552 and 452 were signed for Herter by others; his name is out of `Names:`.
- The reader's Check on the carrier had Burden give the 20th; Herter gave it.
- Several entries the reader filled with two or more acts are split (R17, R25b): the Roa sister-in-law's report of July 8 and Bonsal's telegram of July 9; Timberlake's two talks with Bunche and his talk with Yumbu; the Congolese decision of July 10, the three-way call, Bunche's transmission and Timberlake's telegram 38; Lodge's corridor talk with Loridan and his call to Herter on the *Sequoia*; Alexander's call on Timberlake and his telegram to Nkrumah; the paratroop commander's demand and the night's meeting; the Alphand call and telegram 203; Dillon's noon talk with Achilles and the memorandum; Willauer's despatch 14 and telegram 24; Merchant's memorandum and Herter's approval of July 27.
- The Kasavubu–Lumumba message of July 13 to Hammarskjöld lost the morning range and the Lodge and Herter tags: the morning was its receipt in New York, and Lodge's reading of it to Herter at 11:10 a.m. is now its own entry.
- Checks added to tree entries: `cal.1960-07-13.congo-2` (FRUS dates the message to Khrushchev July 14), `cal.1960-07-09.cuba-4` (FRUS also calls Khrushchev's letter to Castro of July 10), `cal.1960-07-13.congo` (its time range opens July 12; the session ended about 3:45 a.m. July 14).
- The card `w.gerard-libois-congo-1960`: its note said "a volume ... in two parts", which nothing read bears out (FRUS cites vols. I and II); now it names the publisher instead. `w.alexander-african-tightrope` matches its catalogue record.

## What waits, and on what

- The Turkish meeting with Gürsel stays on July 12 with a Check: the Foreign Office called July 12 for an 11 a.m. meeting, and the telegram is of July 13, 5 p.m.
- The unreleased texts of PE–46, 380 and 160; the Cuban ambassador at Bonn; the occasion of Castro's appearance of July 8; the place of the Metallurgical Congress speech of July 6; which call of July 13 held Hammarskjöld's Bandung remark (doc. 120 n.4 points to its n.1); the author of the antitrust briefing note (headed Johnson's, written in Gray's voice). Each carries a Check.
- The records the notes name (Central Files telegrams, the Herter Papers' telephone memoranda, UN documents S/4378, S/4382, S/4395, S/PV.873, *Current Documents, 1960*, *Congo 1960*, *African Tightrope*) are not on this machine; each stands behind "To check:".
- The `time` of the letter of July 9 (2:45 p.m., 18:45Z) is set on our entry; if the July 1–8 entry is kept and combined, its time goes with it.
- Italy, Yugoslavia, Thailand: no entry of this patch has Italy or Yugoslavia as its chief matter, and none is Thailand's; nothing to refile.

## Disregarded under R0

The brief's list of the duplicates to look for was taken as where to begin, not as a limit; every add was compared with its day's entries in the tree and the ledger. Nothing was passed over as minor: the events the documents report without a day of their own are entries dated by their report (R15a), each with "Check: the day".
