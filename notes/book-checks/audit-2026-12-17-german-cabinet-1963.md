# Audit: `inbox/2026-12-17-german-cabinet-1963.yaml` (Claude, Opus, Dec. 18, 2026)

The reader's book-check: `notes/book-checks/granieri-ambivalent-alliance.md`. Witnesses: `inbox/witnesses/2026-12-17-german-cabinet-1963.yaml` (40 rows added by the audit).

## Pages opened

- Granieri, *The Ambivalent Alliance* (Drive copy, 273 pp.; printed page = PDF page - 23, held at 161, 170, 183): printed pp. 161-190 (text and the chapter's notes 50-97), from the publisher's text layer.
- Mayer, *Adenauer and Kennedy* (Drive copy, 184 pp.; printed = PDF - 22): pp. 88-94 from the text layer, p. 91 as an image (it prints "the afternoon of 2 January 1963").
- *Kabinettsprotokolle*: the edition's PDFs of the 54th, 57th, 66th (whole, with all 44 notes), 93rd and 96th sittings (heads, TOP 1, TOP A and their notes). The edition's API still answers 400.
- Bundestag, Plenarprotokoll 4/45: pp. 1989-2011 from the text layer; spot-checks of the figures and words in six of the 13 parts (Wacher, Adenauer, Döring, Memmel, Höcherl, the close); p. 2011 (the annex) as an image.
- *Peking Review* no. 36: not opened; no copy read by the reader beyond p. 11, and it waits for a Sonnet reader.

Copies deleted after reading.

## Ops checked

All 50 `add`, the `cite` and the `check` of the reader. The patch now holds 123 `add`, three `edit` and one `to-check`.

## Faults, by kind

**C29, C6 (a misprinted date made an entry): 1.** `cal.1963-01-02.france`: Mayer 91's "2 January 1963" for Adenauer's arrival in Paris was entered on Jan. 2. The visit was Jan. 20-22 (Monnet at the embassy on the evening of Jan. 20, Mayer 91; the signing of Jan. 22). Struck; re-entered as `cal.1963-01-20.west-germany` (the arrival, afternoon, with the Check on Mayer's date) and `cal.1963-01-21.west-germany` (de Gaulle first says "treaty" the next day, which the reader had folded into the arrival).

**C8, C2 (the record's substance wrong): 1.** `cal.1963-10-31.west-germany`: the 96th's n.2 says the minutes print the BMG's corrected wording, in which its minister would not invoke Art. 113 for war victims; the draft had him not ruling it out. The reader's line had it the other way. Rewritten, with the draft's dropped closing sentence.

**C25 (a source made to stand for more than it says): 4.**
- `cal.1963-07-28.west-germany`: Granieri 181 gives Brentano's arguments from the letters of July 28 and 30 together (n.91); the line gave them all to the 28th. Both lines now say so, with "Check: which letter carries which argument".
- `cal.1963-08-05.west-germany`: Granieri ties "activate" and "cannot be avoided" to none of the notes n.92 gives (July 31, Aug. 5, 6, 18, 27) in particular. The line keeps the dated "victims" quotation; the rest is a Check.
- `cal.1963-09-21.west-germany`: the line gave the resolutions' subject; the page says only that they endorsed "activating" relations with France. Rewritten.
- The `cite` on `cal.1963-02-28.europe-and-the-alliance-federal-republic` set `on: Bonn, the Cabinet.`; the minutes also show the absence (Erhard not among those present; TOP 9, "the absent Minister for Economics"). The `cite` and the `check`, which put a link inside a Check, are now one `edit` (base ad45758b): the minutes read, with what they show; "See" to the sitting `-3` (the assignment's "link or fold": linked, since an act of a named person is its own entry, C7); "Check: 'ostentatiously'", which rests on Granieri 173 alone.

**C7 (two or more acts in one entry): 2.** `cal.1963-07-23.west-germany` also held Adenauer's reply of July 24, which has its own entry: struck from the line. `cal.1963-08-06.west-germany` held Krone's diary, Strauss's comparison to Versailles and Brentano's article in the *Deutschland-Union-Dienst*: split (`cal.1963-08-06.west-germany-3`, Brentano; `cal.1963-07.west-germany-2`, Strauss, dated "July, after the 25th" with a Check, as Granieri does not date it).

**C5, C18 (a planned act's form): 1.** `cal.1963-10-23.west-germany`: "Erhard meets" the caucuses is not on the record, which has only his announcement that a talk "will take place" that afternoon; and "To check: that it took place as announced" was written where C5 asks "Check:". Rewritten.

**C14 (fields and order): 7.**
- `cal.1963-02-28.west-germany` (Blank's reception, by Feb. 28) `follows` the submission of Jan. 25: nothing shows the order, and the submission reports negotiations already under way. Link struck.
- Parts of the day left behind `ok:fields-time`: `cal.1963-10-23.west-germany` now has `time_range` (afternoon, Europe/Berlin); the Jan. 20 arrival likewise.
- `cal.1962-11-08.west-germany`: "Karlsruhe" in the line, from memory (C2); the record names no place. Struck; "Check: the place" kept.
- Places the record gives, unset: `cal.1962-05-16.west-germany` (the Bundestag, Bonn), `cal.1963-01.europe-and-the-alliance` (Washington), `cal.1962-11-29.berlin-and-vienna` (a Soviet government note, Moscow, with "Check: the place").

**C22 (pinpoint): 1.** `cal.1962-11-07.west-germany-14` (the close at 3:18 p.m.) cited 2011; the close is on 2010 D, the annex on 2011.

**C11 (house prose): 1.** `cal.1962-11-29.berlin-and-vienna` described the edition's citation ("which the Cabinet's minutes cite beside ...") instead of the act. Rewritten.

**C12, C19 (Names and tags): 5 entries, 5 people rows.** Bundestag parts `-2`, `-3`, `-10`, `-12`, `-13` tagged and named people not in the line (Wehner, Schäfer, Erler, Strauss, Dehler, Rasner, Höcherl) and missed people who are (Ulbricht, Khrushchev, Ahlers, Ritzel, Augstein). Corrected. People rows: the reader's `abgeordneter-wacher`, `abgeordneter-memmel`, `dr-gude`, `dr-dehler` wrote a title as the name ("Abgeordneter Wacher", "Dr. Güde"); `./bib check` refuses such keys once the names are corrected. Now `wacher`, `memmel`, `gude` (apart from `gude-gilbert`, the American congressman); Vice-President Dehler is `dehler-thomas`, already held, and the extra row is gone. `lilienfeld-georg-von` (FRUS: "German Minister to the United States") is used for Granieri's "Lilienfeld (Washington)", not a new row. One pre-existing row of the same form, `abgeordneter-doring`, was not made by this patch; it belongs to the names lane.

**C24 (a "To check" left after reading): 2.** The tree's `cal.1962-11-07.europe-and-the-alliance-federal-republic-14` ("To check: the sitting from 1990 A, Wacher on") and `-10` ("To check: his second speech, 2005 C"): the reader read both and entered them. Two `edit`s (bases 3a8e742f, 0748d777) take the lines out; `-10` now points to the second speech.

**C32 (a lead that was an op): 1.** The reader's lead "Feb. 15 to-check for the Chancellery notes of Feb. 20 and 22" is now a `to-check` on `cal.1963-02-15.europe-and-the-alliance-federal-republic`.

**C31, C9 (passed over without a ground): 71 items, entered by the audit.**
- The 66th sitting's notes (the reader: "left for the lane that reads Kabinettsprotokolle 1963", no ground under C9): 39 entries. Goldmann's contacts of 1962 and the Claims Conference's disappointment (n.6); his talks with Dahlgrün and with Globke from January (n.6); the BMF's letter of Jan. 19 (n.7); the Foreign Office's Dublin proposal of Jan. 23 and the Chancellery's letter of Feb. 21 (n.17); the cutoff-date papers (n.18: BMWi Jan. 1 and 10, the Chefbesprechungen of Feb. 1 and 6, BMG Feb. 8, the BMVt plan, Krone's submission of Feb. 15); the BMF overview of Mar. 12 (n.20); the three laws of 1964 (n.21); the BMI's VVN submission (n.22) and the Associations Act of Aug. 5, 1964 (n.24); the Minimum Leave Act and the BMI's leave paper (n.25); the BMJ's bill of Feb. 8 (n.27) and the BMI's §97 letter of Jan. 9 (n.28); the Chancellery's corrections of Mar. 12 and May 2 (nn.9, 13, 29); EEC Regulation No. 15 (n.34); the NATO compensation papers and the end of the payments on Mar. 31, 1960 (n.36); the wage movements (n.40: the unions' notice, the farm workers' 28 percent, the construction agreement, the Chancellery's note for Adenauer); the Budget Act 1963 (n.41); the postal newspaper ordinances (n.44). The other lane (`2026-12-17-kabinett-1963`) has no claim in the ledger yet; these ids are claimed, so its `dupes` run will find them.
- Granieri's test ban, pp. 180-83, nn.86-95 (the reader: "note gives a source and no content", not a ground; or not rowed at all): 30 entries. Krone's diary of July 27 ("Ulbricht gets a place at the table"), July 29/31 ("Schröder has already said yes"), July 31, Aug. 18, Aug. 27, and his summer paper; Bonn's surprise and hesitation after July 25; Bundy's "unthinkable"; Carstens's telegram of July 26, memorandum of Aug. 12 and letter of Aug. 14; Lilienfeld's report of July 27; Schröder to Rusk, July 29 and Aug. 17; Adenauer on French help (July 31); Osterheld's papers of Aug. 6 and 15; Haniel-Niethammer's letters of Aug. 8 and 17; the *WAZ* of Aug. 20; Schröder's draft (August) and letter (Sept. 10) to Brentano; Leo Wagner (Sept. 3); Guttenberg (Sept. 13); Schröder's interviews of Sept. 25 and 26; the *Bulletin* of Sept. 26; the correspondent's "Hold on as tightly as possible to Kennedy" and Adenauer's letter of Sept. 30; the farewell-visit planning (Sept.). A 31st, the Rambouillet planning, was struck by the audit itself: the tree's `cal.1963-09-21.europe-and-the-alliance-federal-republic` already says it.
- Bundestag 4/45, the annex of deputies on leave, p. 2011 (the reader: "waits for a Sonnet reader", though p. 2011 was read): one part, `cal.1962-11-07.west-germany-16`. Its 41 surnames are untagged: the list gives no first names, and 41 register rows from surnames alone would be guesses (C13). "Check: the names" stands; the names lane can tag them.
- Mayer 88-94: the reader's book-check has no Mayer rows. Every dated item on those pages is in the tree except de Gaulle's first "treaty" (entered, above).

**C30 (witnesses): 40 rows added** for the new entries' papers. The reader's own new entries point to further papers without rows (the 66th's submissions of Jan. 25, Feb. 19, Feb. 22; the BMF letter of Feb. 18; the notes of Mar. 4; the BMI letter of Mar. 26; Globke's memorandum of Feb. 27; the BMG letter of Oct. 31 and Chancellery note of Dec. 13; the *Süddeutsche Zeitung* of Sept. 23; the Junge Union's resolutions; Mayer's Nitze interview and Ball's memoirs): about 14. These rows wait for a Sonnet reader of the patch's witnesses.

Counts by kind: C29/C6 1; C8 1; C25 4; C7 2; C5/C18 1; C14 7; C22 1; C11 1; C12/C19 10 (5 entries, 5 rows); C24 2; C32 1; C31/C9 71 items entered; C30 about 14 rows still missing.

## Checked and held

The TOP 7 papers (Dec. 21, Jan. 25, May 14-21), the miners' letter and its May 16, 1962 and Mar. 28 sequels, the EEC agriculture ministers, the Constitutional Court bill papers (Feb. 18, Mar. 2), the Japanese anti-dumping papers (Feb. 19, 19, 22), the broadcasting meeting and letter (Mar. 21, 26), Globke's memorandum (Feb. 27), the Chancellery's note of Dec. 13, the four TOP 1 personnel parts (54th n.7, 54th TOP 2 n.8, 57th n.3, 93rd n.4), the 13 Bundestag parts (spot-checked as above), Ball's "shock" and Nitze, Adenauer's reply of July 24, Brentano to Schröder of July 30, Krone of Aug. 6, Schröder at the Steuben parade. C17: no cite's parenthetical holds more of its entry's act than the line gives, except where the line was rewritten above.

## Duplicates (`./bib dupes` on the patch)

The pairs ranked high were checked one by one: Blank's reception (by Feb. 28) against the sitting's TOP 7 part `-13` (the report against the act it reports: distinct); the Feb. 27 Globke-Dahlgrün talk against the Feb. 26 Goldmann-Dahlgrün meeting (distinct); the Oct. 23 talk against the 96th's TOP A part (announcement and talk: distinct); the Bundestag parts against the tree's parts of 1949-89 (different speeches and pages); the Jan. 20 arrival and Jan. 21 "treaty" against the tree's Jan. 20 (Monnet) and Jan. 21 (the Ball record) entries (distinct); the Rambouillet planning against the tree's Sept. 21 entry (a duplicate: struck). None else.

## The day's order (C14)

`follows` set where the words or the record show the order: Haniel-Niethammer's Aug. 17 after Aug. 8; Schröder's Sept. 10 letter after his August draft; Adenauer's Sept. 30 letter after the correspondent's summary; the Dublin letter of Feb. 21 after the proposal of Jan. 23; BMWi Jan. 10 after Jan. 1; the second Chefbesprechung after the first; Krone's submission after both and after the BMVt plan; the BMF and BMI papers of Nov. 12 and 14 after the Defense submission they answer, the BMI's of Feb. 12 after that of Feb. 2; de Gaulle's "treaty" after the arrival. The reader's Blank link was struck (above). On the other days touched (Feb. 19, Feb. 28, July 27, July 29, July 31, Aug. 6, Aug. 12, Sept. 26), the records give no hour or sequence between the entries, so no further link is written.

## For the next batch (each waits for a Sonnet reader)

- Granieri, printed pp. 161-168 with notes 29-49 (pp. 185-187): the reader read the text but not the notes, which date and source the items (Birrenbach's report, Dortmund, the Cadenabbia memorandum and Bundy's visit, the November visit, the January items, Liebes, Blankenhorn's diary, Krone on Kennedy's letter). The tree holds Granieri 163 and 167-169 for some of them. To be read with the notes and entered.
- *Peking Review* no. 36 (1963), all but p. 11 and the cover.
- The witness rows listed under C30.
- The 41 surnames of the Bundestag annex, to be tagged once identified.

## Disregarded under C1

Two grounds the reader gave for setting items aside: that another lane reads the Cabinet minutes of 1963, and that a note gives a source and no content. Neither is a ground under C9 or C10; the items are entered above.

## Tokens

About 230,000 tokens (input and output, estimated).
