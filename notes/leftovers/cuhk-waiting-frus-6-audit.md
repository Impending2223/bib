# Audit of run waiting-frus-6 (Opus, Dec. 10, 2026)

The patch audited: `inbox/2026-12-10-cuhk-waiting-frus-6.yaml`, a Sonnet reader's 44 new entries and 17 additive ops on the Federal Republic, Nov. 1962 to Dec. 1963. The reader's note: `notes/leftovers/cuhk-waiting-frus-6.md`. The patch is corrected in place and rebuilt under ruling 114 as amended on Dec. 10: a sitting is one parent entry, and each speech, statement or item of business at it is a part. The patch now holds 101 new entries, 49 of them parts, and 12 other ops. `./bib patch-check` shows 0 errors and 138 warnings, after the three edits written once waiting-frus-5 merged (commit a7ebe604; "After the frus-5 merge", below). The warnings are all same-day or possible-duplicate notices.

## What was read again

Every record the patch cites:

- The Bundestag's Plenarprotokolle 4/46 (Nov. 8, 1962), pp. 2013–26 and 2066; 4/47 (Nov. 9, 1962), pp. 2071–91, the whole sitting; 4/90 (Oct. 18, 1963), pp. 4201–09, the whole sitting.
- The Cabinet minutes, from the Bundesarchiv's edition: the 54th sitting (Nov. 20, 1962), the 57th (Dec. 12), the 62nd (Jan. 30, 1963), the 93rd (Oct. 2), the 95th (Oct. 17) and the 96th (Oct. 23), with their notes.
- Granieri, *The Ambivalent Alliance*, pp. 171–75.
- Mayer, *Adenauer and Kennedy*, pp. 89–93.
- The KAS introduction to the CDU Bundesvorstand protocols, 1961–65, pp. XXII–XXIV and notes 83–97.
- The Bundeszentrale's *Deutschland Chronik*, every day the patch cites, fetched again.

## The dates the reader inferred

- KAS protocols nos. 7 and 8 as Nov. 22 and Dec. 3, 1962. The reading is sound. The introduction's account takes the two sittings in the order of the protocols, and the dates fit the events it sets around them. But it implies the dates and does not state them. Each parent entry keeps a Check on it.
- Mayer's "2 January" for Monnet's talk with Adenauer is a slip. Mayer's own account places it in Paris, at the German embassy, on the evening of Jan. 20. The entry is dated Jan. 20, with a time range for the evening, and a Check sentence records Mayer's "2 January".
- Granieri's Feb. 28 holds for Erhard's absence from the Cabinet: the 66th sitting is that day, and Adenauer's words to Globke are dated by it. The two letters, Adenauer's to Erhard and Erhard's reply, are dated in Granieri's n.64, which the reader did not read. They are entered as "Feb., before the 28th", with `at: before 1963-02-28`, and n.64 goes to "To check".

## Other tests

- `polity:ussr` is the right code: `sources/polities.yaml`, `ussr: {name: Soviet Union}`.
- The Bundestag is cited as a linked Plenarprotokoll with no card, as the tree cites it elsewhere. The reader's `text:` on add-words is valid for a linked record.
- One act per entry (R17). Three entries held two acts:
  - Dec. 18, 1962 (Chronik): the embargo on large steel pipe, and the USSR's protest. The protest is a new entry, Apr. 6, 1963, the day the Chronik gives it.
  - Dec. 17, 1963 (Chronik): the pass agreement, and Erhard setting aside his doubts. Erhard's decision is a new entry, "By Dec. 17", with a Check on the day.
  - Nov. 27, 1962 (KAS): the small circle's decision, and Schwarz's account of it. Schwarz moved to "To check".

## Changes, with their pages

**The Bundestag, 4/46 (Nov. 8, 1962)**

- A new parent entry for the 46th sitting, 9:03 a.m. to 8:37 p.m. (2013, 2026, 2066), with a time range.
- Kohut's questions and Kohut's statement for the record are parts of it. The statement is cited at 4/47, 2089, where Mende reads it; the annex at 4/46, 2067, goes to "To check".
- The FDP caucus after the sitting stays a separate entry, since it is not part of the sitting.

**The Bundestag, 4/47 (Nov. 9, 1962)**

- A new parent entry for the 47th sitting, 9:01 to 10:54 a.m. (2071 A, 2091 D).
- New part: Rasner's objection to the report on the levy on slaughtered geese, at the opening (2071–74).
- The tree's entry on Strauss and Ahlers becomes a part, by an edit that sets only `part_of`. The add-words on it is corrected:
  - "Oct. 27" is not on the page; it is out.
  - Strauss did not decline to answer on Hopf's dismissal. Gerstenmaier disallowed Metzger's question on it (2079 D–2080 A). That is now a part of its own.
  - The words are now cited at 2075, with the range 2075–84.
- Höcherl on telephone tapping (2085–86): rewritten. Schäfer asked the questions; Carlo Schmid asked about his own line; the 1958 promise of a bill; Wittrock.
- New part: Adenauer on his line from Rhöndorf (2085 B–C).
- Höcherl's statement under Article 43 (2086 D–2087): the teacher arrested in Italy is "Studienrat Zind", named.
- Strauss's statement under Article 43 (2087–89): the rumor traced to "Sender 904"; the lieutenant colonel "no SS member".
- Mende's statement under § 36 (2089–90): the reader's sentence on Döring is out. Added: Gerstenmaier holds Mende to a statement when Wehner interjects; the complaint about television.
- Döring (2090): he asked to make a personal statement. He did not seek a debate that failed for want of 30 members. Gerstenmaier ruled that a statement admits no debate and that a motion would need 30 members; no motion was made.

**The Bundestag, 4/90 (Oct. 18, 1963)**

- A new parent entry for the 90th sitting, 10:01 a.m. to 12:05 p.m.
- The add-words on Erhard's declaration (frus-5's entry): "a quotation from Goethe" is not on the page; it is "lines of verse". Also corrected: "privatization of publicly assisted housing"; "the war-victims' bill and the expellees' integration". A `primary` op cites p. 4208 for "Debate set for Oct. 24."
- The end of the sitting is a part: the reports and the geese motion agreed without objection; Gerstenmaier's rebuke of the government's officials; the next sitting set for Oct. 23 at 9 a.m. (4208–09).

**The KAS introduction**

- Nov. 22, 1962: a parent entry for the Bundesvorstand's sitting, with parts for Dufhues (n.85), Adenauer (n.87), the members (n.86) and Brentano (n.88), in that order.
- Nov. 27: the small circle's decision alone (see above). Checks on who formed it, the place and the hour.
- Dec. 3: a parent entry, with parts for Dufhues (n.86), Adenauer (nn.83, 90), Lücke and Guttenberg (nn.84, 89; Wirz to "To check"), Blank (n.91), Gerstenmaier (n.93) and the board's assent. The caucus's decision is a separate entry, "By Dec. 3", with a Check on the day.
- Mar. 14, 1963: the pinpoint is XXIII–XXIV. Added: "a road it must never take".
- Apr. 26: a parent entry for the sitting, with parts for Adenauer's words and for the handshake (Granieri 175).

**Granieri**

- New: "Mar., early", the committee under Brentano to choose Adenauer's successor (175).
- Apr. 22: rewritten from p. 175. The reader's "See" pointed forward; it is out. The Erhard tag is dropped, since the page names the nominee only by the next day's vote.
- Apr. 23 (tree): "The vote: 159 to 47, 19 abstentions." (175). The KAS introduction's XXIV is added as a primary-style item, since the introduction has no card.
- May 16 (tree): "Four votes against, four abstentions." (174).
- The two letters of February: see above.
- Feb. 28: Erhard stays away from the Cabinet. The 66th sitting goes to "To check", linked. Adenauer to Globke is its own entry.
- Mar. 1: the Appeal's text, approved by Birrenbach, Dönhoff and Emmett.
- Mar. 20–21: the strike moved into the line; full names for the signers.
- Apr. 4: Mende among those present (Mayer 93); Majonica named; "then" removed.

**Mayer**

- Dec. 16, 1962: Schröder removed from Names; he is not in the line.
- Jan. 3, 1963: Jansen tagged; a Check on Seydoux, whom Mayer names by surname only.
- Jan. 11–12: the place removed, since Mayer does not give it. "Bonn gives way" added. Lucet and Beaumarchais tagged.
- Jan. 20: see above.
- Feb. 1: rewritten from the letter as Mayer quotes it. Mayer's reading of "hostility" moved to a gloss (R19b).
- February: "Feb., after the 4th". The sentence on the Soviet Union added.
- Mar. 22: the White House's judgment moved to a gloss. The place removed.

**The Deutschland Chronik**

- Jan. 15, 1963: adds the "Principles and Aims" of 1946 and "a new statute".
- Feb. 26: Mittag and Grüneberg tagged.
- Mar. 7: adds goods and shipping.
- Apr. 4: the sentence on the abolished administrative courts is out. The Chronik writes it in the pluperfect: an earlier act, on a day not given. It goes to "Waiting".
- Dec. 18, 1962 and Dec. 17, 1963: split, as above.
- The rest are as the reader wrote them; each was checked against its page.

**The Cabinet minutes**

Each item of business is a part of the sitting's entry, with `place: bonn`:

- 54th: the Netherlands (TOPs 5–6, nn.9–10); currency aid for Britain (TOP 7, nn.11–13); the pay bill, from 10:55 a.m., the ministers alone (TOP D, n.18); the *Spiegel* affair, after the pay bill. Bulletin no. 214 to "To check".
- 57th: coal (TOP 2, nn.4–9); the building bill (TOP 3, nn.10–12); Berlin (TOP B, nn.13–15); the war victims (TOP 5, n.17); the High Authority (TOP C, n.18). Bulletins nos. 231 and 232 to "To check".
- 93rd: the Verfassungsschutz and the Federal Intelligence Service (TOP 2, nn.4–12); the potato harvest (TOP 3, nn.13–15); foreign policy (TOP 4, nn.16–18).
- 95th: Westrick and Langer (TOP 2, nn.5–6); Erhard's declaration (TOP B, nn.2–4). The tree's Oct. 18 entry on Langer's appointment is tagged with his new name key. It is a different act from the Cabinet's decision of Oct. 17.
- 62nd (frus-5's entry is the parent): TOPs B, E, 5, 6, 7, 8 and G. Out of TOP B, sent to "Waiting": the postponement to Mar. 25–26 and the Dutch and Belgian withdrawal, which are later acts. Two separate entries from n.11: Dollinger's letter of Jan. 11, and the meeting of May 30 (von Hassel's letter of June 7 to "To check").
- 96th (frus-5's entry is the parent): TOPs 4, C, D and E. Schwarz's answer in question time is its own entry, Oct. 23, from n.10, with 4/91, 4222 f., linked, to "To check".
- Dropped: the reader's add-words that repeated frus-5's lines (the sugar beets; the Green Plan's DM 220 million), and the "Budget 1964" cite.

## After the frus-5 merge

Waiting-frus-5 merged in commit a7ebe604. Three edits were then written into the patch, each with its base from `./bib show`:

1. `cal.1962-11-08.europe-and-the-alliance-federal-republic` (base 6c5071c5): becomes a part of the 46th sitting, `-3`.
2. `cal.1963-10-18.europe-and-the-alliance-federal-republic-4`, Acheson welcomed (base 1544466d): becomes a part of the 90th sitting, `-6`.
3. `cal.1963-10-18.europe-and-the-alliance-federal-republic-3`, Erhard's declaration (base eba0cb77): becomes a part of `-6`. Its note loses its last sentence, "Check: the part of the speech after 4201, read in outline only, and the debate set for Oct. 24.", listed under `settles:`. The patch's add-words (4201–08) and its `primary` op (4208) answer that Check. The edit stands before the add-words on the same entry.

The new entries were checked against the merged entries for Nov. 8, Nov. 20 and Dec. 12, 1962 and Jan. 30, Oct. 2, Oct. 17, Oct. 18 and Oct. 23, 1963. None is a duplicate. Some parent lines still name items that are now parts: the Verfassungsschutz and Adenauer's proposals of Sept. 27 on Oct. 2; the sugar beets and the Green Plan's funds on Oct. 23. Cutting those from the parents belongs to the queued pass to split old entries.

## For the merger

- Waiting-frus-5 is merged. This patch makes parts of frus-5's entries and edits three of them.
- The patch-check warnings are same-day and possible-duplicate notices. Every flagged entry is a distinct act or a distinct part of a sitting, so the merger takes `--take keep` on each. There is nothing to combine. They are the new entries and parts on these days:
  - 1962: Nov. 8, Nov. 9, Nov. 20, Nov. 22, Nov. 27, Dec. 3, Dec. 12.
  - 1963: Jan. 11, Jan. 30, February ("before the 28th" and "after the 4th"), Feb. 28, Mar. 7, Mar. 14, Mar. 20, Apr. 26, Aug. 8 and Aug. 19 (the test-ban entries, East Germany's signature and the Federal Republic's accession, distinct from the tree's), Oct. 2, Oct. 17, Oct. 18, Oct. 23, Dec. 17.
- The 49 parts sit under parent entries some of which are the tree's (the 54th, 57th, 93rd, 95th) and frus-5's (the 62nd, 96th). Those parents' lines still summarize their items. Trimming each parent to who met, where and when is part of the queued pass to split old entries.
- ~~The tree's entry on Nov. 9 keeps a "To check" for the *Stenographische Berichte* at 2075–90. Those pages are now read. The queued pass can drop that part of the sentence.~~ Done Dec. 17.

## The people rows (ruling 172)

26 rows are added at the end of `sources/people.yaml`, each as `key: {name: Name As Written}` with its polity. Each form was checked on the page:

- From the Plenarprotokolle: Oswald Kohut (the signature on the annex to 4/46, "Dr. Oswald Kohut"); Dr. Mommer; Frau Strobel; Dr. Schäfer; Abgeordneter Döring; Abgeordneter Metzger; Abgeordneter Rehs; Abgeordneter Wittrock; Militärattaché Oster; Studienrat Zind.
- From the KAS introduction: Josef Hermann Dufhues (n.13); Paul Lücke.
- From Mayer: Josef Jansen (90).
- From Granieri: Alfred Müller-Armack; Ernst Majonica; Fritz Berg; Ludwig Rosenberg; Bernhard Tacke; Carl Friedrich von Weizsäcker; Marion Gräfin Dönhoff; Christopher Emmett.
- From the Chronik: Günter Mittag; Gerhard Grüneberg; Erich Wendt; Horst Korber.
- From the 95th sitting: Ministerialdirektor Langer ("Ministerialdirektor Dr. Langer").
- `apart:` is set where an older key holds another person of the same surname: Metzger (Stanley D.), Jansen (Ernest George), Carl Friedrich von Weizsäcker (Richard), Wendt (Waldemar F. A.) and Langer (William L.).
- The register's own check reports no problems with these rows.

## Persons named who have no name key

No row is added for these, since no line names them, or the record gives a surname alone:

- Daume, Dahlgrün, Seydoux and Spierenburg (in notes or Checks only).
- Schmitt-Vockenhausen (in the record, in no line).
- The Posts Minister on Nov. 9, whom the passage does not name: a Check asks for his name.

## Works with no card

- the Bundeszentrale's *Deutschland Chronik*;
- the KAS introduction to the CDU Bundesvorstand protocols, and the protocols;
- the *Bulletin des Presse- und Informationsamtes der Bundesregierung*;
- Schwarz, *Die Ära Adenauer*;
- Seifert and Schoenbaum on the *Spiegel* affair;
- Küsters;
- Wirz.

## Defaults for the session to record in `notes/minor-rulings.md`

The audit does not write that file. These defaults settle only this run:

1. The Cabinet minutes are split by item of business, not by minister. Where one minister speaks on two items, each item is a part.
2. A Bundestag sitting is split by speech or by exchange: a question with its answers and the follow-up questions is one part.
3. Under R8a, items of housekeeping are left out: routine personnel items, deferrals, and items listed but not taken up. Items put off to a dated later sitting are listed under "Waiting" with that date.

## Waiting: for a Sonnet reader, then an Opus audit

The audit made no first reading. These pages and dated acts are not in the patch.

**The Bundestag**

- 4/46, Anlage 2, p. 2067.
- 4/47: Gerstenmaier's welcome of the president of Brazil's IPU group (2074–75); the agenda after p. 2090.
- frus-5's lines on Nov. 8 (Strauss and Höcherl) and on Oct. 18 (the time range on Erhard's declaration, which is the sitting's), to be made parts. The `part_of` edits made after frus-5's merge cover only the structure.
- May 16, 1963: Adenauer's statement and the ovation, as parts. Apr. 23: Adenauer's last appeal.

**The Cabinet minutes**

- The tree's sitting entries for the 54th, 57th, 93rd and 95th, and frus-5's for the 62nd and 96th, to be split into a parent and parts. The 96th's sugar beets and the Green Plan detail (n.11).
- Dated acts in the notes: the 54th's n.18 (the bill of Oct. 23, 1962, and the law of Dec. 3, 1962); the 57th's nn.13–14 (the committee of Dec. 11, and the Leopold–Behrendt talks of Nov. 20 and Dec. 5); the 57th's TOP D (the Court of Justice, put off).
- The 62nd: n.6 (the Dutch and Belgian withdrawal, and the postponement to Mar. 25–26); the Daume notes of Jan. 7 and Jan. 23; the meeting of Feb. 5; the Green Report of Feb. 1; the IDA meeting of Sept. 5; TOPs 1–3; the items after G.
- The 96th: n.16 (the Bundesrat rejects the bill, Oct. 25, 1963); TOPs 1–2.
- The 66th sitting, Feb. 28, 1963.
- The Bulletins nos. 214, 231 and 232.

**Granieri**

- nn.58–73, n.64 above all.
- Erhard's interview; Krone and Globke turning Adenauer from his course; the FAZ's printing.
- The Atlantik-Brücke meeting of February 1963.
- Adenauer's definitions for the Foreign Office, and his criticisms.
- Brentano's visit to Washington in February.
- The missions' reports.
- Adenauer's letter to his son.
- Adenauer urging Krone and Schröder.
- De Margerie, early June.
- The reader's own list: Feb. 5; June 22–24; July 2–4; Aug. 16–19; September.

**Mayer**

- The letter of Jan. 10; the address of Jan. 23; Adenauer's arrival in Paris; de Gaulle's "treaty" the next day; von Hassel's meeting with Kennedy in March; Osterheld's advice.

**The Deutschland Chronik**

- The abolition of the East German administrative courts, before Apr. 4, 1963.

**The reader's other items not reached**

- Bulletins nos. 231 and 232; Schwarz; Adenauer's *Erinnerungen*; the *Free China Weekly*; *Peking Review*; FRUS 1961–63, XV, docs. 153–154; the reply of Dec. 12, 1962; 4/45 after p. 1959.

## Rules followed, by number

R0, R8a (as amended Dec. 10), R15a, R17, R18, R19b, R20, R22, R25, R25a, R25c, R33b, R44; rulings 114 (as amended) and 172. The audit wrote nothing to `notes/owner-rulings.md` or `notes/minor-rulings.md`. No Drive id, file name or size is written in any note.
