# Audit of patch 2026-12-03-frus-1960-09-4 (FRUS, Sept. 9–13, 1960: the 26 documents no entry cited)

The audit was done on Opus on Dec. 3, 2026. It covers the reader's patch `inbox/2026-12-03-frus-1960-09-4.yaml` and the reader's note `notes/leftovers/frus-1960-09-4.md`. I corrected the patch in place. It now holds 123 adds and 10 other ops. `./bib patch-check` shows 0 errors and 200 warnings.

## What was read

- All 26 documents on `notes/frus-reading/1960-09-4.tsv`, read again whole with their source notes and footnotes, from `sources/frus-text/1960-09.json.xz`.
- The records those documents' notes name that I could read: XIV/203 (the State–JCS meeting of Sept. 9), XI/409 and XI/410 (Jordan), XIV/221 (Eisenhower and Home), V supp. PM–55, and the Department of State Bulletin of Oct. 10, 1960, 561–62, which the reader had already read.
- I also opened the Bulletin of Oct. 3, 1960, 515–20 (the White House announcement and Herter's press conference of Sept. 14) and of Oct. 17, 1960, 607–17 (the Bank and Fund meetings). The reader had not read them. Under the owner's rule of Nov. 28, 2026, an audit never makes the first reading of a record, so I entered nothing from them. The entries those pages bear on carry them as "To check:", and they wait for a Sonnet reader (below).
- The tree's entries for every day the patch touches, the ledger, and the open patches 1, 3 and 5. Patch 2 is not in `inbox/`; only its ledger claims are there. I read the ednotes patches for the same days.
- The people's keys, as patch-check builds them, and `sources/frus-names` for roles.

## Ops checked

All 80 of the reader's adds were checked, along with the reader's `add-words` on cal.1960-07-08.cuba and `primary` on cal.1960-09-08.latin-america. Each was checked word by word against its page.

## Ops struck

- cal.1960-02-14.latin-america. ES–19 n.5 is a despatch: the text says "Embdes 363 March 14". The reader called it "telegram 304, Feb. 14", but 304 is ES–13, the telegram of Apr. 8, which is already in the tree. The despatch's event is already in the tree as cal.1960-03-14.latin-america-2, so it now goes there instead: an `add-words` with ES–19 n.5 as its text, a `check` on the numbering (ES–19 gives 363 and file 2–1460; ES–13 gives 368 and file 3–1460), and a `names` op for Rubio Melhado. I released the ledger claim.
- cal.1960-09-09.congo-12 (Kasavubu assures Harriman and Timberlake). This is the same talk as patch 3's cal.1960-09-09.congo-14 (XIV/204), so patch 3's entry is kept. In its place this patch has a `primary` of XIV/212 on that entry. I released the ledger claim.

## Ops changed

### R8a and ruling 114

I cut each rich line to about 100 words, dropping asides and repetition. These were the longest: laos-3, indonesia, congo-10, korea, the main El Salvador line of Sept. 10, middle-east-4, congo-11, congo-4, china-moscow, laos-4, soviet-union-un, the Mallory letter, the Ydígoras letter, Bogotá, Norstad–Bowie, both Department telegrams to USUN of Sept. 12, japan-6, the communiqué, the telegram to Beirut, the circular of Sept. 13, Merchant–Alphand, the synopsis, Harriman's fifth message, and Galbreath's notes. Some lines still run 110 to 119 words. The record in each of those (the State–JCS Laos exchange, Harriman and Lumumba, Bogotá, the Kosaka talk) has many separate points, and each point is a position someone took.

### The State–JCS meeting of Sept. 9

I added a parent entry, cal.1960-09-09.defense: 11:30 a.m., at the Department of Defense (XIV/203 n.1), 31 present. It is in the ledger. laos-3 now carries `part_of: cal.1960-09-09.defense` and `place: washington`. I took off its `ok:fields-place` tag and its Check about the Congo part.

### Corrections, line by line

- **Congo, the Council and its days**
  - congo-11 (Wadsworth reads the papers to Hammarskjöld): dated Sept. 9, before the Council met (XIV/206 n.1). The day Check is gone.
  - congo-3 (the Council meeting of Sept. 9–10): now has the evening band, basis XIV/203 n.2 ("the evening of September 9"). The hours Check is gone, and "To check: S/PV.896" is added.
  - congo-2 (Herter and Wadsworth, Sept. 10): the hour is now based on XIV/208 n.1 ("10 minutes earlier"), and the cite now reads Herter Papers. The hour Check is gone.
  - cal.1960-09-12.congo-3 (the Council adjourns): now has the afternoon band, from USUN 662 ("this afternoon").
- **Congo, what the reader merged or mislabeled**
  - cal.1960-09-10.congo-8: the reader had made one entry of two acts. It is split: Kasavubu's cable, Ileo's cabinet (XIV/209 n.3, now cal.1960-09-10.congo-6), and the Soviet change of tactics (now cal.1960-09-12.congo-11).
  - "Made public:" is removed from acts that were public at the time (R27): the UN's arms collection, the cease-fire announcement, Tshombe's and Lumumba's answers, Lumumba's arrest, the reports of his plans, Kasavubu's cable, and Koirala's announcement.
  - cal.1960-09-10.congo-4: "apparently" is added; the synopsis says it.
  - The synopsis entry (cal.1960-09-13.congo-3) now gives only what no other entry gives: the UN command's aim, the Russians' intended demands, the U.S. aims, and Youlou.
- **Congo, Sept. 13**
  - Merchant–Alphand: Appling, McBride and Lebel are now in the line and tagged. The Check about the hour and the others present is gone.
- **Jordan**
  - middle-east-4: the Check on the afternoon is gone, because the telegram says "afternoon of tenth".
  - middle-east-2: "place: washington" is removed, because the record does not say where the President was.
  - Majali: the reader's key al-majali-hazza-pasha is right. Hazza al-Majali was the Prime Minister killed on Aug. 29. Two tree entries tag him as majali-habis (Habis al-Majali, the army chief): cal.1960-08-29.middle-east-2 and cal.1960-08-30.middle-east. Each now has an `edit` (kind: correct, fresh base) that sets the right tag.
- **El Salvador**
  - Aug. 16: the forward "See" is gone.
  - Sept. 2: now says "purposely planted false rumors", and adds the Ambassador's evidence that the Army spurred Lemus.
  - Sept. 9 meeting: Parker (Minister of Public Works) is added and the cite is now "text and n.4".
  - The Archbishop's message: now "By Sept. 9". "Meet that day" is gone; that meeting is the Sept. 9 meeting itself, which now follows the message (the telegram: the message led to the meeting).
  - The night talk with the Assembly: its `follows` and its hour Check are gone.
- **Korea**
  - Foreign Minister Chung (Chung Il-hyung) is named and tagged with the existing key yil-hyung-chyung.
- **Guatemala**
  - The reader's Aug. 23 entry held two acts: Ydígoras's letter, and Alejos's delivering it. The delivery is now its own entry.
  - The $9.6 million line held the August highway credits; those are now their own entries.
  - The `primary` on cal.1960-09-08.latin-america had a malformed text ("nn.5 (...) (...)"). It is rewritten.
- **The Mallory letter**
  - May 19: now "Knight, of Defense, writes Rubottom", cited as text and n.3. Knight is Robert H. Knight, Deputy Assistant Secretary of Defense for ISA, per FRUS 1958–60, I's list of persons. He is tagged knight-robert-h, and the June 16 entry carries the same tag.
  - Aug. 29: Rice and Newman, State's members (n.6), are added.
  - The `add-words` on July 8: its words are clipped.
- **Hong Kong and Moscow**
  - Sept. 2 (Hong Kong): Thompson's agreement is gone from the line. The line now gives Hong Kong's view by Thompson's account.
- **Thompson's telegram of Sept. 12**
  - Sept. 20: the reader had one entry. It is split in two: Eisenhower reads Thompson's telegram that morning (new cal.1960-09-20.soviet-union-un-3, morning band), and John Eisenhower's memorandum to Herter, which follows it.
- **The President's UN address**
  - cal.1960-09-13.united-nations: the President's decision is now its own entry, "By Sept. 13". The circular follows it. The Sept. 14 announcement and press conference are now their own entries (below).
- **Lebanon, Ceylon, Nasser**
  - The telegram to Beirut now says that the President called Khrushchev's tactic a debasing of the UN. That remark is in the tree at cal.1960-09-07.press-and-broadcasting.
  - Ceylon: the Prime Minister is named, Mrs. Bandaranaike, tagged bandaranaike-srimavo.
  - Takla is named and tagged.
- **Japan**
  - japan-6 (Herter and Kosaka): now has the afternoon band, at the State Department, from the communiqué ("this afternoon"). The order Check and the place-and-hour Check are gone.
  - japan-4 (the communiqué): its own afternoon band is removed; it keeps `follows` japan-6. A Check is added: the press release is dated Sept. 12, but the Bulletin's headnote says the communiqué was released Sept. 13.
  - japan-3: a Check is added on the day Ikeda's letter was handed over, because Kosaka was in Washington Sept. 11–13.
  - cal.1960-09-14.japan: the Sept. 16 release is taken out of the line, and the Public Papers item is added as its primary record.
- **Japan, the caller's points**
  - The stale "To check: FRUS XVIII doc. 198" on cal.1960-09-12.japan is corrected by `edit` (kind: correct, base 7e5f2de3). The note now points to cal.1960-09-12.japan-6.
  - cal.1960-09-16.japan-and-korea is corrected by `edit` (base 18ae9cc0). It is the White House release of the exchange; Eisenhower's letter is dated Sept. 14.
- **Other entries**
  - cal.1960-09-19.united-nations: "Home" in the Names line is now "Douglas-Home". The place-and-hour Check is now "Check: where". The note says that its talk is the same conversation as cal.1960-09-19.congo.
  - cal.1960-09-13.trade: Corse is named and tagged.
  - cal.1960-09-09.europe-and-the-alliance: "a summary goes to Washington the next day" moves from the line to the note.

## Ops added

44 adds, all claimed in the ledger.

- **The State–JCS meeting:** cal.1960-09-09.defense, the parent.
- **Japan:**
  - cal.1960-09-11.japan (Kosaka in Washington, Sept. 11–13; the Bulletin's headnote)
  - japan-5 (Ikeda calls in the three Chiefs of Staff)
  - japan-7 (Kosaka and Admiral Felt on the Fuji–McNair area)
  - japan-8 (Kosaka explains the treaty to the Diet)
  - japan-9 (Adachi's proposal to the U.S. Chamber)
  - All are from XVIII/198, and all but the first are dated "By Sept. 12".
- **El Salvador:**
  - cal.1960-09-10.latin-america-3 (Lemus lets charges against Osorio's officers be aired)
  - -4 (the leaflets return to the anti-U.S. theme)
  - -5 (Osorio's forces reported active)
  - cal.1960-09-08.latin-america-8 (despatch 64 on the press)
- **Korea:** cal.1960-09-10.korea-2 (Tokyo telegram 845: Chung means to meet the Japanese Foreign Minister in New York).
- **The Congo, Sept. 8–10:**
  - cal.1960-09-10.congo-6 (Ileo's cabinet)
  - cal.1960-09-08.congo-15 (USUN's talk with Wieschhoff)
  - cal.1960-09-08.congo-16 (Hammarskjöld's draft resolution given to Slim)
- **The Congo, Sept. 12:**
  - cal.1960-09-12.congo-5 (telegram 361, the draft statement)
  - congo-7 (Kasavubu names Bomboko his representative)
  - congo-8 (Lumumba designates Kanza)
  - congo-9 (USUN telephones a short resolution that morning)
  - congo-10 (USUN's telephoned reports)
  - congo-11 (the Soviet change of tactics)
  - congo-13 (the Africans' weaker resolution)
  - congo-14 (the three-nation committee)
  - congo-15 (the good-offices committee)
- **The Congo, Sept. 13:**
  - cal.1960-09-13.congo-9 (Herter tells Alphand the Secretary-General could call on the five permanent members)
  - congo-10 (Hammarskjöld's call for $100 million)
  - congo-13 (State's view on announcing $40 million)
  - congo-14 (Kanza tells Harriman of deputies urging a round table)
- **Guatemala:**
  - cal.1960-09-12.latin-america-10 (Alejos delivers the letter)
  - cal.1960-08.latin-america-4 (Eximbank, $2.6 million)
  - cal.1960-08.latin-america-5 (DLF, $2.1 million)
  - cal.1960-10-28.latin-america-2 (Barall to Dillon)
- **Bogotá:**
  - cal.1960-09-12.latin-america-7 (Herrera tells Dillon of his interest)
  - cal.1960-09-12.latin-america-9 (Herrera offers a secretariat)
  - cal.1960-09-26.economy and -2 to -5 (the Bank, Fund and IFC meetings of Sept. 26–30; Eisenhower's message; the statements by Anderson, Dillon and Upton). These come from ETA–51 n.3, with the Bulletin of Oct. 17 under "To check".
  - cal.1960-09-30.latin-america (the meeting on the Central American bank, from ETA–51 n.4)
- **Thompson's telegram:** cal.1960-09-20.soviet-union-un-3.
- **The President's UN address:**
  - cal.1960-09-13.united-nations-8 (the President's decision; "To check: *Waging Peace*, 577–78", which has no works card, and I cannot add one because cards live in `lists/`)
  - cal.1960-09-14.united-nations-9 (the White House announcement, set for just before 11 a.m.)
  - cal.1960-09-14.united-nations-10 (Herter's press conference, 11 a.m.)
  - II/160 sets both Sept. 14 acts as scheduled acts. Their transcripts are under "To check".
- **Lebanon:** cal.1960-09-13.united-nations-9 (the Lebanese Embassy expects Salaam to lead his delegation).
- **Khrushchev:** cal.1960-09-13.soviet-union-un-7 (his letters pressing heads of state and government to attend).

Ruling 130 tags were added to the existing lines. Every person a line names or whose act it records is now tagged and in its Names line. These were added: Esquivel, Torres Valencia and Palomo, Johnston and Hussein, Mills, Kanza, Youlou, Wieschhoff, Delgado, Bueso Arias, Lugo, Rochac, McKinnon, Parker Montgomery, Adachi with MacArthur, Hammarskjöld where a line names "the Secretary-General", Savang Vatthana (the King), Akihito and Michiko (the Crown Prince and Princess), and Rubio Melhado.

## Rows added to sources/people.yaml (ruling 130)

Each person below has no name entry under any form; I checked with `grep` on `sources/people.yaml`, the people's keys and `sources/frus-names`. Each row gives the name as the record writes it.

- kanza: {name: Kanza} (XIV/209, XIV/213; Thomas Kanza)
- youlou: {name: Youlou} (XIV/212; Fulbert Youlou)
- wieschhoff: {name: Wieschhoff} (XIV/210)
- rochac: {name: Rochac} (ETA–51)
- jorge-bueso-arias: {name: Jorge Bueso Arias} (ETA–51)
- juan-jose-lugo-morenco: {name: Juan Jose Lugo Morenco} (ETA–51; the usual spelling is Marenco)
- pedro-abelardo-delgado: {name: Pedro Abelardo Delgado} (ETA–51)
- esquivel: {name: Esquivel} (ES–19, President of the Salvadoran Assembly)
- torres-valencia: {name: Torres Valencia} (ES–19, a case named for him)
- palomo: {name: Palomo} (ES–19, a case named for him)
- mckinnon: {name: McKinnon} (IV/133, of Canada)
- parker-montgomery: {name: Parker Montgomery} (IV/133)
- rubio-melhado: {name: Rubio Melhado} (ES–19 n.5)
- adachi: {name: Adachi} (XVIII/198)
- michiko: {name: Michiko} (the Crown Princess, Bulletin Oct. 10, 1960, 561)

## For the merge: ops and links that rest on other open patches

- **The State–JCS meeting (patch 3).** Patch 3's cal.1960-09-09.congo-7 is the Congo item of this patch's parent, cal.1960-09-09.defense, and it should take `part_of: cal.1960-09-09.defense`. Its present `follows` (africa-3, congo-8, congo-9) points to entries that are not its siblings, so it should drop them. laos-3 should take `follows: cal.1960-09-09.congo-7`, because XIV/203 numbers the Congo item II and the other items III–VI. Patch 3's later entries from the meeting (Alphand on Soudan, the JCS paper of Sept. 2, and the others) are Merchant's reports to it. They are not parts.
- **Jordan (patch 3).** My cal.1960-09-10.middle-east-4 recalls patch 3's cal.1960-09-09.middle-east-4 (Kocher and Hussein, XI/410). Once patch 3 lands, the merge should add "See [[cal.1960-09-09.middle-east-4]]" to it. The two entries are on different days, so the link cannot be a `follows` (R25c). The instruction that Kocher received, "Deptel 302", is patch 3's cal.1960-09-09.middle-east-2 (XI/409).
- **Kasavubu's assurance (patch 3).** The `primary` on cal.1960-09-09.congo-14 is an op on an entry only patch 3 adds. It waits in `inbox/deferred.yaml` until patch 3 is merged.
- **Talk of Sept. 6 (patch 3).** Harriman and Lumumba (cal.1960-09-09.congo-4) carries a Check on whether it is the talk of Sept. 6, which patch 3 adds as cal.1960-09-06.congo-6 (XIV/200).
- **The synopsis (patch 5).** John Eisenhower's synopsis of Sept. 13 is one paper. Its Congo section is my cal.1960-09-13.congo-3, and its Laos section is patch 5's cal.1960-09-13.laos-2. Both should stand.
- **The circular (patch 1).** The circular of Sept. 13 answers "Depcirtel 341", which is patch 1's cal.1960-09-02.soviet-union-un-2. Once patch 1 lands, the merge may add "See [[cal.1960-09-02.soviet-union-un-2]]" to cal.1960-09-13.united-nations.
- **The Latin American aid act (patch 1).** Patch 1 also adds a `primary` and an `add-words` to cal.1960-09-08.latin-america. Both patches' ops are additive and can be merged in either order.
- **Herter and Alphand (patch 3).** Patch 3's cal.1960-09-08.berlin-and-vienna-8 is a Herter–Alphand talk of Sept. 8. My cal.1960-09-13.congo-9 carries a Check on whether Herter's remark on the five permanent members was made there.
- **The good-offices committee (patch 5).** Patch 5's Sept. 14 Council entry (Tunisia suggests a good-offices committee) follows from my cal.1960-09-12.congo-15. The two are different days and stand apart.
- **Dillon at Bogotá (patch 5).** Patch 5's cal.1960-09-12.latin-america-2 (Herter reports on Dillon at Bogotá, PM–55) is a different act from the 5:30 p.m. meeting. Both stand. Patch 5 holds that id without a ledger claim: `./bib new-id` offered it to me, so I took cal.1960-09-12.latin-america-10 instead.

## Duplicate flags for the merge

- **Settle as distinct (`--take keep`).**
  - The 200 warnings are "one event?" and "a duplicate of" flags between entries of the same day and thread. I checked every pair that has a tree entry on one side, and each is a different act. For example: cal.1960-09-08.korea (the Korean cabinet) against korea-3; cal.1960-09-12.latin-america (Goodwin's draft) against the Guatemala and Bogotá entries; cal.1960-09-10.middle-east (OPEC) against the Jordan entries; cal.1960-09-09.congo (Parliament annuls the decree) and congo-2 (Satterthwaite's memorandum) against this patch's Congo entries.
  - The flags among this patch's own adds are also distinct acts. These include the five Bank and Fund entries, the El Salvador entries, and the Sept. 13 United Nations entries.
- **Possibly the same event (`--take keep`, with a Check).** cal.1960-09-13.united-nations-3 (Nasser announces he is coming) may be the same event as the tree's cal.1960-09-08.middle-east (Cairo sources say Nasser will lead the delegation, NYT Sept. 9). I kept it as distinct, with a Check: II/161 says "announced", while the Times reports a sources' report. If the merger finds the two are one event, fold the entry into the tree's with `./bib combine`.
- **True duplicates.** None remain in this patch. The two found (Kasavubu's assurance, and the despatch of Mar. 14) were struck above.

## What waits, and on what

- **A Sonnet reader, then an Opus audit (the owner's rule of Nov. 28, 2026).** These records are named under "To check" and were not read by the reader:
  - The Bulletin of Oct. 3, 1960, 515–20: the White House announcement and Herter's press conference of Sept. 14. The press conference covers the President's trip, the restrictions on Castro, the OAS censure, Berlin, NATO, Japan, the Congo and other questions.
  - The Bulletin of Oct. 17, 1960, 607–17: the Bank and Fund meetings, Eisenhower's message, and the statements by Anderson, Dillon and Upton.
  - The Bulletin of Sept. 19, 1960, 453–56: Randall's statement at Geneva.
  - ETA–53 (the Sept. 30 meeting).
  - The two memoranda in the Supplement for Sept. 12 (Bane's and Sneider's).
  - Hong Kong telegram 465 in the Supplement.
  - Randall's memorandum of Sept. 27.
  - *Waging Peace*, 577–78. It has no works card. A card cannot be added from here, because cards live in `lists/`.
- **No copy.** These are "not found" or "not printed" in FRUS: the letter of May 19, the reply of June 16, the Tokyo, Seoul and Beirut telegrams, and despatches 363/368 and 64. Each act is entered from its note.
- **The tree's cal.1960-09-19.congo.** It joins Eisenhower's crocodile remark to Lord Home with Tweedy's cable to Devlin, which is another act. It is also the same conversation as my cal.1960-09-19.united-nations. A parent entry for the conversation, and a split of the Tweedy cable, are edits to the tree that I did not make, so they wait for the merge or a later audit.
