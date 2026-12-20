# Audit of run waiting-frus-7 (Opus, Dec. 10, 2026)

The patch audited: `inbox/2026-12-10-cuhk-waiting-frus-7.yaml`, a Sonnet reader's entries from FRUS 1961–63, XV, docs. 153, 154 and 156, the Cabinet minutes of the 62nd, 66th and 96th sittings, Granieri and Mayer. The held ops: `inbox/held/2026-12-10-cuhk-waiting-frus-7-held.yaml`. The reader's note: `notes/leftovers/cuhk-waiting-frus-7.md`. Both files are corrected in place. The patch now holds 86 new entries and 2 other ops (a `cite` and a `primary`). The held file holds 23 new entries and 6 other ops. Sittings follow ruling 114 as amended on Dec. 10: a sitting is one parent entry, and each speech or item of business is a part.

## What was read again

- FRUS 1961–63, XV, docs. 153 (pp. 427–33), 154 (pp. 433–43) and 156 (pp. 444–45), with their source notes and footnotes, on history.state.gov.
- The Bundestag's Plenarprotokoll 4/45 (Nov. 7, 1962), pp. 1957–1990 and 2010, from the Bundestag's PDF.
- The Cabinet minutes, from the Bundesarchiv's edition: the 62nd sitting (Jan. 30, 1963), n.9; the 66th (Feb. 28, 1963), whole, with its notes; the 96th (Oct. 23, 1963), TOPs A, 1 and 2, with nn.3–5.
- Granieri, *The Ambivalent Alliance*, pp. 168–83, and the chapter's notes 52–97 (pp. 187–90).
- Mayer, *Adenauer and Kennedy*, pp. 90–94, and the chapter's notes 84–99.
- The Bundestag's register of members (MdB-Stammdaten), for the first names of the members of the 4th Bundestag.

## The dates the reader inferred

- Mayer's letter: "By Jan. 12" is kept. Mayer writes that Kennedy "had written" two days before the veto of Jan. 14 (91). The coordinator's list gave Jan. 10. The entry keeps a Check on the day.
- Adenauer's speech to the DGAP: Granieri's note gives June 21 (176, n.74). His text puts it on the eve of Kennedy's arrival, which was June 23. The entry stays June 21, with a Check that names both.
- Schröder's Düsseldorf speech: the reader had "June, after the 24th". Granieri's n.78 dates it June 28. It is now a June 28 entry with a new id.
- Adenauer's report to the Cabinet on Rambouillet: Carstens's memorandum on it is dated Sept. 25 (n.97). So the report falls between Sept. 23 and 25. The entry is "Sept.", `at: after 1963-09-22`, with a Check.
- De Gaulle's visit to Bonn ran July 4–5 (n.82). The parent entry's `when` is now "July 4–5", and the Check on the visit's start is settled.
- The visit of Nov. 14–15 was "subsequently scheduled" after Oct. 25 (doc. 153, source note). That is a new entry: "Oct., after the 25th", with a Check that it may fall in November.

## Other tests

- **Places.** The audit removed every `place` the record does not give. These are the letters, the talks in Washington, and the Fraktion meeting, among others. It kept Bonn for the Bundestag (the record's page heading), for the 66th sitting ("Haus des Bundeskanzlers") and for de Gaulle's banquet (Granieri 178). It kept Rambouillet and Brussels. The VVN order of Dec. 5 is set in Berlin (66th, TOP 4).
- **Footnote pages.** In doc. 154, n.2 is on p. 436, n.3 on 438 and n.4 on 439. The reader had "442" for all three. Doc. 156's n.2 is on p. 445.
- **The held add-words on doc. 153** cite pp. 429–33, not 430–33. "A real criminal" begins on p. 429.
- **The Nov. 14 plenary in the Cabinet Room** is the morning meeting (doc. 154, 434). It is distinct from frus-5's 4:30 p.m. session. It now has a morning time band.
- **The dinner of Nov. 14** is now an evening entry: "McNamara to be Adenauer's companion, by Kennedy's word at the afternoon session." It keeps the Check that the dinner was held.
- **The Nov. 13 telegrams 1264–65.** Footnote 4 is attached to the report Roberts gave his fellow ambassadors. That settles their subject.
- **Mayer's cite on the Jan. 14 Ball entry** was on the wrong claim. It said Adenauer gave de Gaulle the protocol of the Ball talk. That is a later act. The `cite` now stands on "Ball with Adenauer on the multilateral force" (Mayer 92), and the hand-over is a new entry, "Jan., before the signing of the 22nd".
- **The `primary` op** for doc. 153's source note is on `cal.1962-10-12.berlin-and-vienna`, on the words "Dowling brings Adenauer an invitation to Washington for Nov. 7–8; accepted."

## Changes, with their pages

**FRUS**

- Oct. 25: "on the Cuban situation" added; Dowling tagged (427).
- Nov. 12, Carstens: he "had preceded Adenauer to the United States"; "for the talks" is not on the page (436 n.2).
- Nov. 12, Hillenbrand: his paper discusses Carstens's. `follows` the Carstens entry (436 n.2).
- Nov. 13, Hood: he "had sent" the report, so "sends", not "gives". Roberts tagged (438 n.3).
- Nov. 17: the circular went to Paris (427).
- Dropped: the Nov. 15 Rusk talk, a duplicate of frus-5's `cal.1962-11-15.europe-and-the-alliance-2`. Its ledger claim is released.

**The 62nd sitting**

- Jan. 31: the report was signed by the Justice Ministry ("vom BMJ unterzeichnete", n.9). That settles the Check on its author.

**The 66th sitting**

- The parent: the Haus des Bundeskanzlers, 10 a.m. to 1:40 p.m.; Dollinger and Krone tagged. The Granieri Check is dropped: frus-6's Erhard entry carries it.
- Every part is rewritten from the minutes. The thin TOPs 1, 5, 7 and G now give what was argued and decided. TOP 3 gives each minister's position. TOP H is corrected: the Cabinet took note of DM 39.4 million against 58 million; it reduced nothing.
- TOPs 1 and 2 are two parts. TOP 1 is Barth and Praß (n.16); TOP 2 is Dublin (n.17).
- TOP E is re-threaded to `european-community`, as is the Council meeting of Feb. 25–26. Their old ids are released.
- From the notes: Dec. 5 (the court's question on the ban motion); Feb. 15 (the Länder's objections, n.8; "a four-year fixing" is not on the page); Feb. 26 (n.10, not n.6: the Ministry's DM 2.3 billion against Goldmann's 3.6); Feb. 27 (Goldmann's offices, n.6); Bauer's office (n.2); Mar. 14 (the parties and terms, n.26); May 25 (the terms and the *Bundesanzeiger*, n.35).
- Krueger's rejection of Bauer's remarks (n.3): "with indignation as an insinuation"; it `follows` TOP B.

**The 96th sitting**

- TOP 1 (held): the fourth post is in the Expellees Ministry (BMVt), not the Treasury. Kopf and Eymann are tagged.
- Erhard's letter of Oct. 23 is the letter TOP A decided on. It now gives the decision. A held `follows` puts it after the sitting.
- Oct. 29: the Chancellor is Erhard.

**Bundestag 4/45 (held)**

- Question II/4 (1957–59) and II/5 (1959–60) are two parts. "Hände weg von der Justiz" is Höcherl's in II/5 (1959), not in his later speech.
- Wittrock's question: the warrant went by telex ("fernschriftlich"). Höcherl read the warrant, not Ritzel. Lohmar and Schäfer also asked.
- Starke is Finance Minister, not acting. The capital-yields item is the 25 percent tax on dividends to foreign parent companies.
- Bringolf's welcome is on p. 1979, during Starke's speech. Gerstenmaier's setting of the budget debate (1980) is a part.
- Adenauer's first speech (1981–82) says nothing of Oct. 18. That date is in a later speech (1993–94). "Abgrund von Landesverrat" is in his third intervention (1983–84).
- The order of the debate, from the page: Gerstenmaier opens it under §48(3) (1982–83); Erler; Adenauer; Ritzel; Adenauer again; Barzel; Erler again; Höcherl; Mende; the closure; the adjournment; Jaksch. Each is a part.
- The division on adjourning is on p. 1989: 169 for, 196 against, 3 abstentions. The reader had it as unread.
- "Beweise auf den Tisch" is not in Barzel's first speech. The part gives his words in English.
- The catch-all part of the speeches after p. 1990 is now the adjournment part. The pages from 1990 A wait for a reader.

**Granieri**

- Feb. 5: the minutes' citation was given as Krone's summary; Krone's notes are n.57. Adenauer's "only consultation" came in answer to Birrenbach, not in his opening. The reader's last part held four speakers; it is now four parts (Majonica and von Hassel together, as Granieri gives them; Blumenfeld; Birrenbach; Brentano's close). `follows` links that the page does not support are removed; those it supports ("followed by", "Later", "closed") are kept.
- Feb. 7: Birrenbach wrote to Brentano and Krone, not to Adenauer. Brentano's answer is its own entry (R17).
- June 24: Adenauer's case for de Gaulle, and Kennedy's "ingratitude", added.
- July 4: the private talk, the larger talks (July 4–5) and Erhard's own talk with de Gaulle (n.83) are three parts. The Youth Organization part loses the name tags the page does not support.
- July 8: Adenauer's letter is on the BBC and the *New York Times* (n.83). July 10: Blankenhorn on de Gaulle's reactions (n.83).
- Aug. 8 and 12: "in Cabinet" is not borne out for either day. Both lines now say "by Osterheld's diary", with a Check on what was said each day.
- Aug. 19: a duplicate of frus-6's `cal.1963-08-19.testing-2`. Dropped; Granieri 181 goes on as a held `cite`.
- Sept. 20 and Sept. 24: each held two talks. Each is now two entries. Schröder's teasing of Bundy is in the Sept. 20 Bundy talk (n.89).
- Sept. 21–22: the substance from p. 183. Sept. 28: Strauss's words are on p. 182. That settles the Check.
- Schröder's margin note is its own entry, `at: after 1963-09-25`. It carries no `follows`: patch-check refuses `follows` between month-dated entries (day-order), so `at:` alone orders it after the Cabinet report.
- Oct. 23, Erhard's letter: the line said the Cabinet decided "that morning". The minutes give no hour, and patch-check asks for a time with any part of the day. It now reads "at the sitting of that day".
- Nov. 17, circular telegram 929: `polity:us` stands (the State Department sends it), tagged `ok:polity-tag`. Oct. 1962, the visit set for Nov. 14–15: `polity:us` removed; the line names no American act.

## patch-check

- The patch: 0 errors, 103 warnings. The warnings are "one event?" and same-day notices among a sitting's parts, and 17 `fields-place` notices. Each `fields-place` notice is a place the line names but the record does not give as where the act was done; the audit took those places off and left them off.
- The held file: 23 errors, 42 warnings. Every error is a `part_of` that names a parent in frus-5 (the 45th sitting, Nov. 7, 1962, and the 96th Cabinet sitting, Oct. 23, 1963), not yet in the tree. They clear when frus-5 is merged.
- Every id is claimed in the ledger: the patch's under `2026-12-10-cuhk-waiting-frus-7`, the held file's under `2026-12-10-cuhk-waiting-frus-7-held`. The five ids dropped from the patch were released with `./bib ledger drop`.

## After the frus-5 and frus-6 merges

The held file waits for both merges. After `git log` shows "Merge 2026-12-10-cuhk-waiting-frus-5" and "Merge 2026-12-10-cuhk-waiting-frus-6", the merger:

1. Moves every op in the held file into a new patch (for example `inbox/2026-12-11-cuhk-waiting-frus-7-after.yaml`). The held file's adds are claimed in the ledger under the patch name `2026-12-10-cuhk-waiting-frus-7-held`. Either keep that name or move the claims with `./bib ledger drop` and `./bib ledger add`.
2. Places these two edits before the add-words, each with a base from `./bib show`:
   - `cal.1962-11-14.europe-and-the-alliance-2`: an `edit` with `kind: correct` that removes the sentence "To check: doc. 153, 430–33, and the letters of Oct. 10–25 its source note names." and lists it in `settles:`. The add-words cover pp. 429–33, and this patch enters the letters. (Done Dec. 17.)
   - `cal.1962-11-14.europe-and-the-alliance-4`: the same for "To check: doc. 154, 442–43." The add-words cover pp. 441–43. (Done Dec. 17.)
3. Runs `./bib patch-check` on the new patch until it shows 0 errors.

The held ops, in short:

- `follows` on `cal.1962-11-14.europe-and-the-alliance-federal-republic` (the morning meeting), after frus-5's private talk.
- `follows` on the dinner entry, after frus-5's afternoon session.
- add-words on frus-5's two Nov. 14 entries.
- The 96th's TOPs 1 and 2, as parts of frus-5's sitting entry; `follows` on Erhard's letter, after that entry.
- The 21 parts of the 4/45 sitting, under frus-5's parent.
- A `cite` of Granieri 181 on frus-6's `cal.1963-08-19.testing-2`.

## For the merger

- Run waiting-frus-5 and waiting-frus-6 first. This patch's main file needs neither, except that its 66th parent and frus-6's Erhard entry share a day.
- The duplicate flags. Every flagged entry was compared with frus-5, frus-6 and the tree. Two were duplicates and are gone (Nov. 15, Rusk; Aug. 19, the signing). The rest are distinct acts or parts and take `--take keep`:
  - Feb. 28, 1963: frus-6's two Erhard entries and this patch's 66th sitting.
  - Feb. 4: frus-6's Carstens to Washington, and this patch's publication of the *Spiegel* report.
  - June 24: the tree's Peace Corps signing and press conference, and this patch's talks.
  - Aug. 8: frus-6's East German signature and this patch's Osterheld entry.
  - Oct. 23: frus-5's sitting and frus-6's parts; this patch's -7, -8 and `berlin-and-vienna`.
- Three register rows of frus-6 name men this patch names in full: `abgeordneter-wittrock` is Karl Wittrock (`karl-wittrock`); `abgeordneter-rehs` is Reinhold Rehs; `dr-schafer` is Friedrich Schäfer (all by the Bundestag's register of members). This patch uses `karl-wittrock`, `abgeordneter-rehs` and `dr-schafer`. The session can join the first pair after both merges.

## The people rows (ruling 172)

The reader's 12 rows were checked:

- Six named men who already have name entries from FRUS's lists of persons. Their rows are removed, and every tag in both files now uses the FRUS key: `arndt-adolf`, `krone-heinrich`, `goldmann-nahum`, `rasner-will`, `birrenbach-kurt`, `jacquin-de-margerie-roland`.
- One was wrong. The SPD member Ritzel is Heinrich Georg Ritzel, not Heinz (the Bundestag's register of members). The row is now `heinrich-georg-ritzel`.
- Five hold: Heinz Starke, Wenzel Jaksch and Karl Wittrock (the register of members); Walther Bringolf (4/45, 1979); Fritz Bauer (the 66th, n.2).
- The reader's tag `erler-fritz` is replaced by the FRUS key `erler-fritz-k-g`.

26 rows are added at the end of `sources/people.yaml`:

- From the Bundestag's register of members: Ewald Bucher, Wolfgang Mischnick, Alois Niederalt, Richard Stücklen, Rolf Dahlgrün, Knut von Kühlmann-Stumm, Adolf Müller-Emmert, Fritz Sänger, Ulrich Lohmar, Walter Seuffert, Harri Bading, Josef Bauer (Wasserburg), Erwin Schoettle, Heinrich Georg Ritzel.
- From the 66th's notes: Werner Krueger (n.3), Karl Marx (n.4), Heinrich Gutermuth and Heinz Kegel (n.5), Heinrich Barth and Johannes Praß (n.16; key `johannes-pra`, as the register check asks), Heinz Trützschler von Falkenstein (n.17); Staatssekretär Grund, as the minutes name him.
- From the 96th: Herbert Eymann (n.4).
- From 4/45: Otto Wels (1989); Dickopf and Saevecke, by surname (1963).
- Dr. Wilhelm Kopf (96th, n.4) is tagged with the register's `wilhelm-kopf`, the ambassador of July 1960, with a Check whether he is the same man.

## Persons named who have no name key

- Lenz, in the 66th's TOP 3. The minutes give the surname alone, and the Bundestag had three members of the name. The line names him without a tag, with a Check.

## Works with no card

- *Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1963* (cited through Granieri).
- Osterheld's diary (*Osterheld I*).
- Krone's diary (*Aufzeichnungen*).
- Adenauer's memoirs, vol. IV (Mayer, n.98).
- The *Bulletin des Presse- und Informationsamtes der Bundesregierung*.
- *Die Welt*; the *Bonner Rundschau*.
- Lacouture, *Leader*, as Granieri cites it (n.79).

## Defaults for the session to record in `notes/minor-rulings.md`

The audit does not write that file. These defaults settle only this run:

1. A Bundestag procedural motion with the speeches on it and its vote is one part (the closure; the adjournment). This follows frus-6's default that a question with its answers is one part.
2. The Cabinet's personnel items are kept as parts, under R6 ("nominations and appointments"). This differs from the frus-6 audit's default, which left routine personnel items out as housekeeping. The session should choose one rule for both runs.
3. Where Granieri gives two speakers in one sentence (Majonica and von Hassel), they stay one part, with a Check.
4. The Cabinet minutes' printed order of items is taken as the order of the parts, as the reader set it.

## Waiting: for a Sonnet reader, then an Opus audit

The audit made no first reading. These pages and dated acts are not in the patch.

**The Bundestag, 4/45**

- From p. 1990 A to the close: Wacher; Erler's third speech (1990 D); Adenauer (1993 A, 1998 A; his words on Oct. 18 at 1993–94); Döring (1995 C); Arndt (1996 B); Güde (1999 A); Schäfer (2002 B, 2004); Memmel (2004 C); Wittrock; Barzel's second (2005 C); Sänger (2006 A); Höcherl; the chairs (Schmid, then Dehler at 2009–10); the close at 3:18 p.m. and the next sitting, Thursday, Nov. 8, at 9 a.m. (2010); the leave list (2011).
- Gerstenmaier's call to order of Hermsdorf (1984) and his warning under §44 (1986).

**The test ban**

- The announcement of July 25 (Granieri 180), against the testing entries of that week.
- Granieri's notes 86–92 give these dated acts: Kennedy's letter of July 23 and Adenauer's answer of July 24; Krone's diary of July 27, 29 and 31, Aug. 5, 6, 13, 18 and 27; Carstens to Washington, July 26; Lilienfeld to Schröder, July 27; Brentano to Adenauer, July 28, and to Schröder, July 30; Schröder to Rusk, July 29 and Aug. 17; Osterheld's diary of July 31 and his notes of Aug. 6 and 15; Brentano's DUD article, Aug. 6; Haniel-Niethammer to Strauss, Aug. 8; Carstens's memorandum of Aug. 12 and his letter to Schröder of Aug. 14; Schröder to Brentano, Sept. 10; the Junge Union of Lower Franconia, Sept. 21.
- Brentano's urging the Cabinet to reject the treaty (181, undated).

**Granieri's other dated acts on the pages read**

- n.57: Berger's report from Copenhagen (Feb. 4) and its circulation (Feb. 5); Krone's notes of Feb. 5; Carstens to all missions (Feb. 9); the memorandum for Blankenhorn and Blankenhorn to Lahr (Feb. 12).
- n.74: Strauss to Adenauer (June 14); Carstens's memorandum (June 15); Carstens to Washington (June 22).
- n.76: Carstens to Washington (June 24).
- n.77: Brentano in the Fraktion (June 26).
- n.83: Schröder to Rusk (July 8); Schröder's interview on West German Radio (July 7).
- n.94: Wagner's article (Sept. 3); Guttenberg's interview (Sept. 13).
- n.95: Schröder's interviews (Sept. 25 and 26); Adenauer to Schröder (Sept. 30); Schröder as grand marshal of the Steuben parade (undated).
- Granieri's nn.58–73 (pp. 170–75) are on the frus-6 audit's waiting list, which run waiting-frus-8 is reading.

**Mayer**

- The Jansen–Lucet talks (Jan. 11–12, p. 90); the telegrams of Acheson and McCloy; Clay; von Hassel with Kennedy (March); Kennedy and Rusk with Brentano (Mar. 22, n.94). Check these against frus-6 and the tree first.

**The Cabinet minutes**

- 66th: the miners' union's letter of Feb. 19 (n.5); the EEC farm ministers, Feb. 19–20 (n.14); the Soviet note of Nov. 29, 1962 (n.23); the ministries' meeting of Mar. 2 (n.31); the Bonn talks of May 14–21 (n.35); the Japanese embassy's proposal of Feb. 19 (n.37); the meeting of Mar. 21 (n.39); Globke's talk with Dahlgrün, Feb. 27 (n.10); Blank's reception of the Moroccan Labor Minister (undated, TOP 7).
- 96th: the Chancellor's afternoon talk with the CDU/CSU and FDP caucuses, Oct. 23 (TOP A).

***Peking Review*, no. 36**

- Given to run waiting-frus-8, which reads it whole. Copies are online at massline.org and marxists.org (`notes/guide/reading-a-copy.md`, §7). It does not lack a copy.

## Rules followed, by number

R0, R6, R8a, R15a, R17, R19b, R20, R22, R25a, R25c, R33b, R35a; rulings 114 (as amended), 130 and 172. Nothing narrowed the reading under R0. The audit wrote nothing to `notes/owner-rulings.md` or `notes/minor-rulings.md`. No Drive id, file name or size is written in any note.
