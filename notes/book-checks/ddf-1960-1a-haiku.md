# DDF 1960 I, nos. 1–42 (the order-1 set, 21 documents), Haiku reader, 2026-12-22

**Copy.** *Documents diplomatiques français, 1960, tome I* (1er janvier–30 juin), Drive file `1p5I428VSzEwsmc_Kv7OIMO2u14YSen2e`, fetched with curl as `notes/guide/reading-a-copy.md` says, into the run's own directory. The scan is read as a PDF; the text is the run's extracted text (`runs/ddf-1960-1a/text.txt`, PDF pages 71–181 for these documents). Offset: printed page = PDF page − 70 (checked on doc 20, PDF 108 = printed 38–46, and on every document below).

**Pages read.** Documents and their printed pages: no. 1, 1–4; no. 3, 5–7; no. 5, 9–11; no. 11, 22–24; no. 17, 33–34; no. 18, 35–37; no. 19, 37–38; no. 20, 38–46 (all); no. 24, 52–54; no. 25, 54–55; no. 27, 57–58; no. 30, 62–67; no. 31, 68; no. 33, 70–71; no. 34, 71–72; no. 36, 96–97; no. 37, 97–98; no. 39, 101–103; no. 40, 104–107; no. 41, 108–109; no. 42, 109–111. Neighbouring documents were read only as boundaries and are not the reader's.

**Cites held up.** Every cite in the patch was checked against the printed page it gives. Corrections made on the way: the Berlin note (no. 20) is a Department note, not a Political Direction note, and its file reference "Europe. Berlin 6-35-1" is printed in the text; the locust and Tunis papers of Jan. 27 (nos. 36, 37) are printed pp. 96–98, not 66–68 as the first working notes had them. The Massu interview is in note 3 of no. 25 (Süddeutsche Zeitung, Jan. 18; Massu dismissed Jan. 22). The Tunisian note of Jan. 28 dates the French reply to Jan. 21; Boegner's telegram of Jan. 22 places it at that sitting (flagged "Check: the day" in its entry).

**Entries.** Patch `inbox/2026-12-22-ddf-1960-1a-haiku.yaml`: 29 new calendar entries (parent and parts for the Jan. 22 and Jan. 28 sittings: `cal.1960-01-22.africa-4` with parts 5 and 6; `cal.1960-01-28.africa-7` with parts 8 and 9) and add-words on `cal.1960-01-01.berlin-and-vienna` and `cal.1960-01-04.laos-6`. Ids claimed in the ledger first; `./bib dupes` run on each. Check: 0 errors, 35 warnings, which are the duplicate-review and one-event kinds, each judged distinct (the existing entries named in the warnings are other events).

**Witnesses.** `inbox/witnesses/2026-12-22-ddf-1960-1a-haiku.yaml`: seven rows, for outside documents named in the notes (the Massu interview, the June 17, 1958 letters, the 1910 convention, Moch's Nov. 4, 1959 speech, Khrushchev's Jan. 14, 1960 speech, Adenauer's Jan. 11 statement, the July 28, 1959 Western proposal). The volume's own printed documents have no rows. All rows are open or not held, `read: false`.

**People.** Rows added to `sources/people.yaml`: Tréca, Probst, Quaye, Bouabid, Basri, Ahmed Bouda, Hans Ulrich Kempski, the General de La Chenelière, Admiral Antoine, Lamine Debaghine. Identifications to check: "Boegner, French ambassador at Tunis" is tagged to the register's `boegner-jean-marc`; "Guiringaud, ambassador at Accra" to `guiringaud-louis-de`; "Genevey, controller general" to `genevey-pierre`. These are the register's own names, matched by surname; the title and post are in the entries, not verified against a second source.

## Passed over

None. Acts known only from footnotes are entered: the defence staff note of Jan. 12 (`cal.1960-01-12.testing-2`), Bouabid's call of Jan. 21 (`cal.1960-01-21.testing-3`), the Tunisian protest note of Jan. 23 (`cal.1960-01-23.testing-4`), Parodi's démarche of Jan. 26 (`cal.1960-01-26.testing-3`), and Mokaddem's call on Nador of Jan. 27 (`cal.1960-01-27.africa-7`).

## Leads

- A `tunisia` thread (C4): Bizerte, the land question and the southern frontier are filed under `africa`, where the tree's existing Bizerte entries sit. A Tunisia thread would hold Jan.–Feb. 1960 well; for the owner's decision.
- No `czechoslovakia` thread exists in the tree. None of these documents needs it; `soviet-union-czechoslovakia` was not used.
- The Jan. 1 Kremlin talk: Dejean's telegram is dated Jan. 2 and reports the talk; the FRUS entry is dated Jan. 1. The date of the DDF talk is not confirmed (the add-words on `cal.1960-01-01.berlin-and-vienna` give the cite and say so).
- Massu's interview: the month-only entry `cal.1960-01.africa-algeria-morocco` and `cal.1960-01-19.africa-algeria-morocco-5` could carry `[[w.ddf-1960]], I, no. 25, 54–55`; not done.
- The Feb. 8 Bizerte entries from FRUS (`cal.1960-01-25.africa`, `-2`) could take a cite to no. 34 (done through the new `cal.1960-01-25.africa-3`); not done.
- The volume spells the Tunisian minister Mokkadem; the tree's key is `mokaddem-sadok`.
