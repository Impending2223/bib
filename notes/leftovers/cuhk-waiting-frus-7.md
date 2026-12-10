# CUHK history, run waiting-frus-7 (Sonnet reader), Dec. 10, 2026

Files: the patch `inbox/2026-12-10-cuhk-waiting-frus-7.yaml` (checked) and `inbox/held/2026-12-10-cuhk-waiting-frus-7-held.yaml` (held: not read by a merge; it needs the merges of waiting-frus-5 and -6, which had not happened when I finished). The held file holds the Bundestag 4/45 subentries (`part_of` the sitting entry of frus-5), the 96th Cabinet sitting's TOPs 1–2 (`part_of` frus-5's entry), the `follows` link of the Nov. 14 plenary after frus-5's private talk, and two `add-words` (docs. 153 and 154) on frus-5's entries. After both merges: move the held ops into a patch, run `patch-check`, and take the stale "To check: doc. 153, 430–33" and "doc. 154, 442–43" sentences off those two entries by an `edit` with a fresh base.

R0 and what I disregarded: no brief, scope or earlier note narrowed my reading. I entered every dated event the sources report, including the ones only a footnote dates (Dec. 5, 1962; Feb. 15, 25–26, 26, 27; Mar. 14 and May 25, 1963). I disregarded nothing under R0. Sittings are a parent with a subentry for each speech or item (ruling 114 as amended Dec. 10).

## Item 1, FRUS 1961–63, XV

Docs. 153 (pp. 430–33) and 154 (pp. 442–43) read in full and added as words, with the events their source note and footnotes date: Kennedy's letters of Oct. 10 and 22, Adenauer's of Oct. 25 and Dec. 12 (doc. 156 n.2), Carstens's paper of Nov. 12, Hillenbrand's, Rusk's covering note of Nov. 13, Hood's report of Nov. 13, Moscow telegrams 1264–65, Hood with Hillenbrand at 5 p.m. Nov. 14, the plenary in the Cabinet Room, the dinner (expected only), circular telegram 929 of Nov. 17. The letters' and the memoranda's texts were not read. The Rusk talk of Nov. 15 (memorandum Central Files 611.62A/11–1562) is entered, with a Check that frus-5's morning Rusk entry may be the same talk; the merger should take `--take keep` or `combine` after reading both. The `cite` of doc. 153's source note on `cal.1962-10-12.berlin-and-vienna` (Adenauer accepts Oct. 12) was refused by patch-check (FRUS has no card); the Oct. 10 entry carries the source note.

## Item 2, Bundestag 4/45

Read from the text: question time after p. 1959, the budget speech, the §36 declaration, the referral dispute, Adenauer's answer, and the first speeches of Erler, Barzel, Höcherl, Mende, Rasner and Jaksch. The sitting ended at 3:18 p.m. Not read in full, and entered in one closing entry as a list: Wacher (1990 A), Erler's second (1990 D), Adenauer's second (1993 A) and third (1998 A), Döring (1995 C), Arndt (1996 B), Güde (1999 A), Schäfer (2002 B, 2004), Memmel (2004 C), Wittrock, Barzel's second (2005 C), Sänger (2006 A), the rest of Höcherl and of Barzel, the Hammelsprung result, the leave list (2011). The next reader starts at p. 1990 A.

## Item 3, Cabinet minutes

The 62nd sitting's remaining items: TOP 9 (VVN, not treated, carried to the 66th, TOP 4); n.9, the Justice Ministry's *Spiegel* report, to the Chancellor Jan. 31 and published Feb. 4 (two entries). The 66th sitting (Feb. 28, 1963) is entered whole: the parent, its items A–H and 1–9 as subentries, and the dated events its notes give. The 96th's TOPs 1–2 and notes 3 and 5 are in the held file and the main patch (Erhard's letter of Oct. 23, the meeting of Oct. 29). TOP 1, 5, 7, G of the 66th are thin: the minutes are short or I summarized them by title. A reader of the Bundesarchiv text can fill them.

## Item 4, Granieri and Mayer

Entered: Feb. 5 (the Fraktion, five speech subentries; Feb. 7 apology), June 11, June 21, June 24 (two subentries), June (Düsseldorf), July 2, July 4 (four subentries and the Youth Organization), July 8, July 10, Aug. 8, 12 (two), 16, 19, Sept. 20, 21–22, 24, 28; Mayer's Jan. 12 letter and Jan. 23 address, and a `cite` of Mayer 92 on the Jan. 14 Ball entry. The coordinator's list gave Mayer's letter as Jan. 10; Mayer says two days before de Gaulle's veto, so Jan. 12, and the entry says "By Jan. 12" with a Check. The July 25 announcement of the test-ban agreement (Granieri 180) I did not enter: the calendar's testing entries of that week were not checked against it. Adenauer's report to the Cabinet on the "embarrassing half-hour" has no day and is entered as Sept. 1963, after Sept. 24. The AAPD 1963 documents are cited by Granieri's pages and stay under "To check".

## Item 5, Peking Review 1963 no. 36

Not reached. No copy turned up on the Drive. The next reader starts at the beginning of the issue after p. 3 and pp. 26–30, and reads the scan page by page as images.

## Item 6, copies

Searched the Drive by title and in the inventory files, twice. None of these is there: *Bulletin* nos. 231 and 232 (1962), Schwarz's *Ära Adenauer*, Adenauer's *Erinnerungen*, *Free China Weekly* of Aug. 27, 1963, *Peking Review*. The Drive file named "Adenauer Bd. 2: Der Staatsmann 1952–1967 (Schwarz)" is in fact vol. 1, *Der Aufstieg 1876–1952* (its text layer opens with that title; no "Rambouillet" in it). Vol. 2 is not on the Drive. *Free China Weekly* is said to be on microfilm at the Center for Research Libraries; no copy was found online.

## Register rows added to `sources/people.yaml`

Adolf Arndt, Heinz Starke, Heinrich Krone, Nahum Goldmann, Fritz Bauer, Will Rasner, Wenzel Jaksch, Heinz Ritzel, Kurt Birrenbach, Karl Wittrock, Walther Bringolf, Roland de Margerie. First names from memory of the period, not from the sources read; the next reader should check them. I did not tag the "Dr. Wilhelm Kopf" of the 96th, whom I could not tell from the register's Wilhelm Kopf.
