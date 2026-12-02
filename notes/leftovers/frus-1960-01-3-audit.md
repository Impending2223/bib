# The audit of FRUS, Jan. 13–18, 1960, list 3 (patch inbox/2026-12-02-frus-1960-01-3.yaml)

Opus audit, Dec. 2, 2026, of the Sonnet reader's patch and its note (`notes/leftovers/frus-1960-01-3.md`). The reader's patch as handed in had 46 ops: 43 adds, 1 `follows`, 2 `primary`. The patch now has 77 ops: 69 adds, 4 `follows`, 2 `edit`s, 2 `primary`. `./bib patch-check` gives 0 errors and 50 warnings, all of them the merge's duplicate flags (below).

## What was read

All 26 documents on `notes/frus-reading/1960-01-3.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-01.json.xz`. Also read to settle points: FRUS 1958–60, VI, doc. 423 (the hour of the 432d meeting, 9 a.m., and its n.4); X, pt. 1, doc. 140 (item 2 of the same meeting); III, docs. 239 and 240 (their notes on the Jan. 8 meeting and on Lloyd's letter); XII, doc. 212 (not declassified). The publication year of each FRUS volume cited was read from the volume's title page at history.state.gov. The tree's entries of every day the patch touches, the ledger, and the open patches of lists 1, 2 and 4 were read for duplicates.

## Corrections to the reader's 43 entries

None was struck. Every one was corrected in some part. The main corrections:

- Made public. The reader's year for FRUS X, pt. 1, 1993, taken from memory, is right: the title page reads "Washington 1993". The years of the other volumes cited were also checked; the microfiche supplement to volume III is of 1998, not 1996, as the reader had it (Keeny's memorandum of Jan. 15; Herter with the ambassadors, Jan. 18). Lloyd's letter of Jan. 14 was first printed in summary in FRUS 1958–60, III, doc. 240 n.2 (1996). Kistiakowsky's meeting with Eisenhower of Jan. 14 was first printed in Kistiakowsky's diary, *A Scientist at the White House* (1976), which the FRUS note cites; that card is now its "Made public" and stands behind "To check". "Made public" was taken off the entries whose act was public at the time: the Thai press items, Sarit's press conference and the radio statement of his office.
- Two links were broken: the Dominican item (DR–10) and the Panama letter (PM–29) pointed at `ddr_d10` and `dpm_d29`; now `dr_d10` and `pm_d29`.
- Two name tags named the wrong man: `name:boland-edward-p` (a Massachusetts congressman) is now `name:boland-frederick-h`, Boland of Ireland; `name:hood-james-a` (a student at the University of Alabama in 1963) is now `name:hood-samuel`, the British Minister.
- Names in the series' spelling: Kunaev and Belyayev (not Kunayev, Belayev), now tagged; Qassim (not Kassem), tagged; Heathcoat Amory and Hoyer Millar without the hyphen. The "Names:" lines now hold the persons the line names and no others: Stans, Barbour, Beale, Herter, Hood and Merchant came out of lines that do not name them; Nhouy Abhay, Somsanith, Ross, Trujillo, Eric Johnston, Rockefeller, Moreira Salles, Unger, Kunaev and Belyayev went in. Keeny, Paarlberg, Rountree and Pillai have no name entry the Names linker finds and stay out of "Names:"; Pillai keeps his tag.
- Notes that pointed forward ("See" a later entry) now point back: four entries. The sugar entry of Jan. 15 pointed to the China–Cuba sugar contract (`cal.1960-01-11.cuba-2`), another event; taken out. The Merchant–Hood entry of Jan. 13 had no primary record and no "Made public"; both added.
- The Cyprus entry of Jan. 13 misread its notes: Nicosia's telegram 296 is doc. 340 (n.1), and n.2 is London's telegram 3434 of Jan. 11. Makarios's signing of the letter is now an entry of its own (By Jan. 12).
- The notes' form, by ruling 111: classification markings out; the archive files and the telegrams a FRUS note names, unread, behind "To check: … (cited by FRUS …, doc. N n.M)".
- The fields (R25a). An hour is set from the record on each entry that is the telegram itself: Smith's of Jan. 13 (8 p.m., Vientiane), the Cyprus airgram (7:33 p.m.), the Jordan waters telegram (7:34 p.m.), Dillon's message (11 a.m., Paris), the South Asia telegram (3:40 p.m.), the UN telegram (2:14 p.m.), Unger's of Jan. 17 (1 p.m., Bangkok), and the 432d meeting (9 a.m.). A band where the record gives the part of the day: the Nhouy talk "last night" (night), the World's editorial (morning), the radio statement "previous evening" (evening), the dinner (evening). A letter or cable now takes both ends in `place`.
- Unger is named as the Chargé who saw Thanat on Jan. 14; Berrigan as the World's editor. Bunker's talk with Pillai is now "By Jan. 19", the day of his report.
- R17. Beam's Warsaw meeting of Jan. 7 is out of Kohler's memorandum into an entry of its own; Kohler's points back to it. The talk between Knight and Merchant that Knight's letter confirms is an entry; the letter follows it.
- The ten-nation meeting of Jan. 18 now names the four ambassadors in the line (Brosio and Alphand were in "Names:" only).
- Lines held to about 100 words (ruling 114). Fifteen lines ran 105 to 120 words; all were cut. Nineteen now run 101 to 112 words, six of them over 106: the Nhouy talk, Merchant to Hood, Brosio, Kistiakowsky, and the 432d items on Africa and the Dominican Republic. Each of these records gives several separate points that the line keeps.

## Meetings of several items (`part_of`)

- The NSC, 432d meeting, Jan. 14. A parent entry, `cal.1960-01-14.transition-and-staff-nsc` (9 a.m.; the six items), as ruling 110's amendment has it. The three items the reader entered (Africa, the Dominican Republic, Iraq) are its parts. The two items already in the tree (`cal.1960-01-14.soviet-union-2`, `cal.1960-01-14.cuba`) become parts by `edit`. Their `follows` link to Khrushchev's speech moves to the parent, because a part may follow only another part of the same meeting (patch-check's subentry rule). The items keep the agenda's order: Africa, then world developments, Cuba, the Dominican Republic, Iraq.
- The State–Joint Chiefs meeting, Jan. 15. A parent entry, `cal.1960-01-15.defense` (11:30 a.m.); the summit item and the Berlin item are its parts, Berlin after the summit.

## The 26 entries added

1. Jan. 10, Kou Abhay's radio address (doc. 324 n.5).
2. Jan. 4, Winckler proposes to Hillenbrand that Berlin planning be centered in Paris (doc. 66 n.3).
3. By Jan. 5, USUN's talks on the presidency of the General Assembly (doc. 123 n.6).
4. By Jan. 6, Beeley and Moore on Boland (doc. 123 n.4).
5. By Jan. 6, Britain's note to Greece and Turkey on aid to Cyprus (doc. 342 and n.2).
6. Jan. 7, the Bangkok Post's front-page story (doc. 541, n.2 and the Comment).
7. Jan. 7, Beam and the Poles (doc. 94).
8. By Jan. 12, Makarios signs the letter (doc. 341).
9. Jan. 13, Rubottom's talking papers for the NSC (DR–10 n.1; VI, doc. 423 n.4).
10. Jan. 14, the NSC parent.
11. Jan. 14, White's memorandum on the working groups (doc. 66 n.2).
12. By Jan. 14, Knight and Merchant talk (PM–29).
13. Jan. 15, the State–JCS parent.
14. Jan. 15, Green instructs Heeney (doc. 67).
15. Jan. 15, Green telephones Heeney (doc. 67).
16. Jan. 15, the same Canadian approach in London and Paris (doc. 67).
17. By Jan. 15, India and Pakistan settle four of five border disputes (doc. 90 n.2).
18. By Jan. 17, Sam Seri and Chao Thai on Communist aid to Cambodia (doc. 541).
19. By Jan. 17, the Thai press alarm over U.S. rice for Singapore (doc. 541).
20. Jan. 1960, Belyayev to Stavropol (doc. 141 n.3).
21. Feb. 4, the Export-Import Bank's credit to VARIG (doc. 280 n.6; a new card, `w.washington-report-to-the-congress`, for the Bank's report the note cites).
22. By Feb. 5, Burden opens talks with the Belgians on the Congo (doc. 21 n.15).
23. Feb. 6–11, Gronchi in the Soviet Union (doc. 68 n.2).
24. Dec. 9, 1960, the U.S.–Brazil surplus commodities agreement extended (doc. 280 n.10).
25. Dec. 29, 1960, the same agreement extended again (doc. 280 n.10).
26. Jan. 15, State's telegram to Nicosia, not declassified (doc. 343). The reader passed it over. List 2's audit enters doc. 340, the Nicosia telegram of Jan. 12 that is likewise not declassified, as an entry of its own, and this entry follows that practice.

All 26 are claimed in the ledger.

## Ops on entries only another open patch adds

- `primary` on `cal.1960-01-12.testing` and on `cal.1960-01-08.testing`, both in list 2's patch (`inbox/2026-12-02-frus-1960-01-2.yaml`), citing doc. 516's attachments. Their `on:` words match list 2's lines as they stand tonight. List 2's audit may change those lines. The merger should reset the `on:` words to whatever that audit leaves, and merge list 2 first. The parentheticals say what each attachment does not bear out: the words on the first presentation (Jan. 12), and the name of the test series (Jan. 8).
- No `[[…]]` link in this patch names an entry of another open patch. Back-links the merger may add once all have landed:
  - from `cal.1960-01-14.testing` (Lloyd) to list 1's `cal.1960-01-06.testing-5` (the Dillon letter it answers);
  - from `cal.1960-01-14.middle-east-2` to list 2's `cal.1960-01-12.middle-east` (the Oueini démarche it answers);
  - from `cal.1960-01-13.laos-2` to list 2's `cal.1960-01-11.laos-2` (Embassy telegram 1980, its reference);
  - from `cal.1960-02-05.congo` to list 2's `cal.1960-01-08.congo` (the instruction to Burden).

## Duplicates and other patches

- Duplicates across patches: none. Related entries that are separate events:
  - list 4's `cal.1960-01-16.middle-east` (McClintock carries out the Jan. 14 instruction);
  - list 4's `cal.1960-01-19.africa` (NSC 6001 sent out, after the Jan. 14 adoption);
  - list 4's `cal.1960-01-15.trade` (Japan briefed at Paris);
  - list 4's `cal.1960-01-19.testing` (Lloyd's letter to be answered);
  - list 2's `cal.1960-01-11.european-community` (Dillon and Heathcoat Amory on Jan. 11, another meeting than the dinner).
- The 50 warnings are the merge's duplicate flags (`one event?`, `a duplicate of`). Each pair was read, and every one is a distinct act: resolve each with `--take keep`. The pairs are:
  - entries of this patch on one day and thread: Laos, Cyprus, the United Nations, Canada, Europe and the Alliance, Panama, the Middle East, the European Community, Thailand, South Asia;
  - entries of this patch against tree entries of the same day and thread, each of another matter: `cal.1960-01-06.cyprus`, `cal.1960-01-07.comecon` and `-2`, `cal.1960-01-10.laos`, `cal.1960-01-12.laos`, `cal.1960-01-13.laos`, `cal.1960-01-15.cuba-2` (list 4);
  - entries of this patch against list 4's UN entries of Jan. 18, 19 and 20 (`-2`, on Cameroon, the Law of the Sea and Cameroon, Korea and Vietnam), list 4's `cal.1960-01-15.testing-2` (the British delegate at Geneva), and list 1's `cal.1960-01-06.united-nations` (Mestiri on Cameroun);
  - `cal.1960-01-12.cyprus-2` (Makarios signs the letter) against list 2's `cal.1960-01-12.cyprus` (Nicosia's telegram 296, not declassified). They are two acts: the signing, and the report of it. Doc. 341 cites Nicosia's 296 at its head, which suggests that the telegram reported the signing. Once both have merged, the merger may point the signing entry to the telegram.
- For list 2's audit: list 2's patch dates FRUS III's microfiche supplement 1996 (it is 1998). Its Jan. 8 Principals' meeting was first printed in Kistiakowsky's diary (1976, pp. 222–23, cited by III, doc. 239 n.1), then in III (1996).

## What waits, and on what

- `cal.1960-01-01.cuba` is dated Jan. 1, before the span's Jan. 6 (R1). Ruling 108 opened January at Jan. 1 for the Chinese press batch only. The FRUS survey for January takes in Jan. 1–5, and list 1 enters FRUS events of those days, so the entry is kept. Whether ruling 108 covers FRUS is the owner's question; the session should record the default.
- Doc. 343 (State to Nicosia, Jan. 15, 6:47 p.m.) is entered from its heading alone, as list 2's audit entered doc. 340. If the owner rules that a document with no declassified text is no entry (R8a), both entries go.
- Not read, behind "To check": the telegrams and memoranda the notes cite (Rountree's 1680, Bunker's 2421, USUN's 559, 566 and 614, London's 3372, 3434 and 3570, Rome's 2612, Warsaw's 1091, Vientiane's 1978, 2002 and 2004, Polto 1315, Unsec 8, Bangkok's 1834 and despatch 402); Kistiakowsky's diary, pp. 227–28; the Export-Import Bank's report, p. 118; 11 U.S.T. 2532 and 2559.
- The year of the Brazil agreement "of December 9" (doc. 280 n.10) is taken from the U.S.T. volume, and the entry carries a Check on it.
- Rubottom's talking papers of Jan. 13: FRUS VI addresses the covering memorandum to "Acting Secretary Dillon", but Dillon was in Paris that day and Merchant was acting. The entry names no addressee and carries a Check.

Nothing in the audit brief narrowed what is an entry, so nothing was disregarded under R0.
