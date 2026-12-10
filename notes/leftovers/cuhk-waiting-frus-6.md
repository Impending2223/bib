# CUHK waiting-frus-6 (Sonnet reader)

Patch: `inbox/2026-12-10-cuhk-waiting-frus-6.yaml`. 44 new entries, ops on frus-4 and frus-5 entries. `./bib patch-check` ends with 4 errors, all four from links and `follows` to ids that frus-5 claims and has not yet merged (`cal.1962-11-08.europe-and-the-alliance-federal-republic`, `cal.1963-10-18.europe-and-the-alliance-federal-republic-3`); they clear when frus-5 merges. Warnings left: "one event?" on same-day entries that are distinct, `polity-tag` on GDR entries, an untagged name (Carlo Schmid).

## Read

- Cabinet sittings, Bundesarchiv PDFs: 54th (Nov. 20, 1962), 57th (Dec. 12, 1962), 62nd (Jan. 30, 1963) whole, 93rd (Oct. 2, 1963), 95th (Oct. 17, 1963), 96th (Oct. 23, 1963) with notes 8–16.
- Bundestag 4/47 (Nov. 9, 1962) whole, pp. 2071–91; 4/46 (Nov. 8, 1962) the Kohut questions, about 2024–26; 4/90 (Oct. 18, 1963) the declaration 4201–08 and the business after it.
- Granieri, *The Ambivalent Alliance*, printed 161–183. Mayer, *Adenauer and Kennedy*, printed 83–94. The KAS introduction to the CDU Bundesvorstand protocols 1961–65, printed XXII–XXIV. The *Deutschland Chronik* pages for the dates entered.

## Entered

- Item 1 (frus-4 merged): add-words and a to-check on the 54th, 57th and 93rd and 95th entries, the 54th's note 3 as a "To check" (the cite op would not take the Cabinet's note form), the 62nd's body and note 11 (Dollinger's letter of Jan. 11 and the talk of May 30, 1963), the 96th's notes 8–16 (on frus-5 ids, deferred until they land).
- Item 2: Nov. 8 Kohut; Nov. 9 five entries (the geese objection, telephone tapping, Höcherl, Strauss, Mende) and add-words on the question-time entry; Oct. 18, 1963 the rest of Erhard's declaration, and the reports taken after it.
- Granieri, Mayer, KAS: Nov. 22, Nov. 27, Dec. 3, Dec. 16, 1962; Jan. 3, 11–12, 20, Feb. 1, 4, February (Kennedy and Carstens), Feb. 28, Mar. 14, Mar. 20–21, Mar. 22, Apr. 4, 22, 26, 1963; cites on Apr. 23 and May 16.
- Chronik: 17 entries, Dec. 18, 1962 to Dec. 17, 1963, the FRG, GDR, Berlin and test-ban items the calendar lacked.

## Corrections and variants

- Mayer, 91, puts Adenauer's arrival in Paris on "2 January 1963": a slip. The treaty was signed Jan. 22 and Monnet saw him Jan. 20. Noted in the Jan. 20 entry.
- Granieri dates Erhard's absence from the Cabinet Feb. 28; the Bundesarchiv list shows a sitting that day, not yet read. The letters' dates are not given.
- The KAS introduction's protocols nos. 7 and 8 are taken as Nov. 22 and Dec. 3; the introduction does not pair them. A Check says so.
- Earlier variants carried from frus-5: Granieri "late November" against Nov. 14–15; Dec. 7 against Dec. 2; Dec. 13 against Dec. 14.
- The Bundestag is cited in the form the tree uses (a linked Plenarprotokoll, no card), as the coordinator directed; `w.bundestag-stenographische-berichte-4-wahlperiode` is not cited.

## Not reached, and where I looked

- *Bulletin* nos. 231 and 232 (Dec. 14 and 15, 1962): a web search and bundesregierung.de found no copy. Put in a "To check".
- Schwarz, *Ära Adenauer*: the Drive file named "Adenauer Bd. 2" is Schwarz vol. 1 per the frus-4 note; no copy of vol. 2 in the inventories (`notes/drive-inventory*.tsv`, `notes/drive-additions-2026-11.md`).
- Adenauer, *Erinnerungen*: no copy in those inventories.
- *Free China Weekly*, Aug. 27, 1963: no copy online; microfilm at the Center for Research Libraries.
- *Peking Review* 1963 no. 36 beyond p. 3, pp. 26–30: the file is a scan with no text layer, and tesseract did not finish a page here. Unread.
- Granieri: Feb. 5 caucus, the early-June talk with de Margerie, June 22–24, July 2–4, Aug. 16–19 and Sept. 1963 not entered; the passages were read in outline only. Mayer: the Jan. 10 Kennedy letter and Jan. 23 television address not entered.
- The 62nd's items past G, the 96th's TOPs 1–2, FRUS XV docs. 153 (430–33), 154, the Dec. 12 reply, 4/45 after p. 1959: the coordinator's list from the frus-5 audit; not taken up.

## Needing cards or register rows

- Works with no card: the *Deutschland Chronik* (bpb.de), the CDU Bundesvorstand protocols 1961–65 and their introduction (kas.de), *Bulletin des Presse- und Informationsamtes*, Schwarz, Seifert, Schoenbaum, Küsters.
- Persons named in `c` without a key: Kohut, Mommer, Strobel, Rasner, Wittrock, Schäfer, Carlo Schmid, Döring, Oster, Lücke, Guttenberg, Dufhues, Blank, Dahlgrün, Jansen, Lucet, Beaumarchais, Seydoux, Birrenbach, Majonica, Müller-Armack, Mittag, Grüneberg, Wendt, Korber, Daume, Langer, Clay, Heuss.
- `polity:su` is not in `sources/polities.yaml`; I used `polity:ussr`.

## R0 and R59

- R0: I disregarded nothing in the brief. Every dated event I read in the passages above is an entry or an op, except what is listed as not entered.
- R59: each new entry has `c`, `n` in the record-first order, name tags where a key exists, a place where the record gives one, times where the record gives the hour; the Chronik items give the day only and say so in a Check.
