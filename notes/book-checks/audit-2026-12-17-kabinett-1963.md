# Audit of `inbox/2026-12-17-kabinett-1963.yaml` (*Kabinettsprotokolle* 1963: the 62nd, 93rd, 94th and 95th sittings)

Auditor: Claude (Opus), Dec. 18, 2026. Reader's file: `notes/book-checks/kabinettsprotokolle-1963.md`. Witnesses: `inbox/witnesses/2026-12-17-kabinett-1963.yaml`.

Tokens: about 250,000 (estimate; the session's log has the exact count).

## Pages opened

The edition's own PDF of each sitting, `https://kabinettsprotokolle.bundesarchiv.de/resources/pdf/<sitting id>.pdf`, each read whole on its text layer, minutes and every note: 62nd (9 pp.), 93rd (7), 94th (8), 95th (5). The TEI of each from the reader's API (`kapro-api.bundesarchiv.de`, which answered), for the header only: the print volume (R. Oldenbourg, München, 2006, ISBN 978-3-486-57918-5) and the minutes' shelfmarks (B 136/36128 for the 62nd, 36130 for the 93rd and 94th, 36131 for the 95th). Copies kept in a scratchpad directory and deleted after reading. No printed pages: cites go by sitting, TOP and note.

## Ops checked

The reader's 129 ops: 83 `add`, 35 `follows`, 7 `add-words`, 4 `to-check`. All checked against the minutes and notes. Tags, places and threads: two faults in the first five sampled (polity codes), so all were checked.

The mended patch: 162 ops: 102 `add` (80 of the reader's, 22 the audit's), 42 `follows`, 8 `add-words`, 5 `to-check`, 2 `check`, 1 `cite`, 2 `edit` (bases 46f7b3ab and 0517272e, read just before writing). Three of the reader's ids released (`ledger drop`); the audit's 22 claimed. `./bib patch-check`: 0 errors. Its warnings are the "duplicate of?" pairs (each read: parts of one sitting against one another, separate papers, or other threads such as China), the `polity:de` tag lines, and the 62nd's edit that "sets only n" (it takes out a spent "To check:", which no additive op can do).

`./bib dupes` on the patch: the high-ranked pairs outside the patch were read. One true duplicate (C7, below). The rest are distinct: the letters of Jan. 16 and 17 against Brandt's cancellation; the state secretaries' meeting of Oct. 1 against the bill of Oct. 3; the Economics Ministry's papers of Oct. 16 and 17 against the Cabinet's decision and the appointments of Oct. 18; the SPD caucus of Mar. 8 against Jahn's admission of Mar. 7; Erhard to Krone against the Oct. 23 sitting.

## Faults, by kind (op, page)

**C7, a duplicate: 1.** `cal.1962-12-13.west-germany-5` (62nd, TOP D, n.10) is the 1962 patch's `cal.1962-12-13.west-germany-3`, the same interpellation. Struck; a `cite` op adds the 62nd's n.10 there.

**C7, two or more acts in one entry: 3.**
- `cal.1963-09.west-germany-2` (94th, n.2): four contracts and a Soviet intention in one line, filed under West Germany. Now `cal.1963-09.trade` to `-4` (Australia, Romania, the Federal Republic, the 3 million tons meant from the United States), under `trade`. The Canadian 6.8 million tons go to the tree's `cal.1963-09-16.trade` by `add-words`, with a Check that it is that sale.
- `cal.1963-10-04.west-germany` (94th, n.15): the Family Ministry's submission carried the French government's proposal. The French acts are now entries of their own (below).
- `cal.1963-10-09.west-germany-3` (94th, TOP 5, n.4): the Treasury Minister's part carried Adenauer's figure from Seebohm's notes. Moved to Adenauer's part, `-2`.

**C6 and C25, a date the page does not give: 2.**
- `cal.1963-01-31.west-germany` (62nd, n.5): the note gives the *Bulletin*'s printing of Jan. 31, not the day the communiqué was issued. Now "By Jan. 31", with "Check: the day it was issued".
- `cal.1961-09-20.west-germany` (62nd, n.11): the note dates the transfer of military building "1961" and points to the 160th sitting only as a place to look. Now `cal.1961.west-germany`, dated 1961, with the Check.

**C25, the line or a parenthetical says what the page does not: 6.**
- `cal.1963-01-28.west-germany` (n.18): "rejected it by its submissions of Dec. 4, 1962 and Jan. 28, 1963". The note names only Jan. 28 for the rejection.
- `cal.1963-02-12.west-germany-2`, `cal.1963-08-12.west-germany-2` (n.21): "A submission widens" the credit. The note says only that the authorization was widened twice and cites the two submissions.
- `cal.1963-10-16.west-germany` (95th, n.5): the transfer to the Chancellery is Erhard's word in the minutes, not the submission's. Moved into the Check.
- `cal.1963-03-08.west-germany` (95th, n.7): the caucus's subject asserted. The note cites the minutes only "on this" (vgl. hierzu). Reworded.
- `cal.1963-10-05.west-germany` (94th, n.12): the Ministry's pressing given as the paper's content. Now "by the editors' account", with "Check: that the paper carries these points"; the reason (disputes in Hertel's tenure) added.

**C8, the line: 3.** `cal.1962-12-04.west-germany-3` spoke of the agenda, not the paper; it now gives the agenda's subject. `cal.1965-05-22.west-germany` held BR-Drs. 441/63 and BT-Drs. IV/1994 in the line, and `cal.1963-10-05.west-germany` the *Ministerialblatt* cite; both moved to `n`.

**C11, the prose: 6.** `cal.1968-08-13.west-germany` told what the Interior Minister had said in 1963, which is a comment, not the act. `-17` (94th) put the editors' spelling correction in the line. `-11` put "n.8:" inside the line. Clock times in three `add-words` were written "13:25" for the house's "1:25 p.m."

**C12 and C19, tags and names: 18.**
- `a:polity:gb` on six entries: no such polity; the tree's code is `uk`.
- No polity tags for the missions on the letters of Jan. 23 and 25 and on TOP 2 (3 entries); none for the USSR on the four Khrushchev entries; none for the contracts' countries.
- A register row with a title as its name, `ministerialdirektor-sattler`: now `sattler` (the edition gives no first name).
- "Names:" listing Scholl and Lilienfeld, who were not in the line (`cal.1963-10-07.west-germany`, `cal.1963-10-09.west-germany-8`); both now in the line, which also gets `also: [trade]`.
- Pre-existing rows of the same form, not this patch's: `staatssekretar-grund`, `ministerialdirektor-langer` (for the names lane).

**C14, the day's order: 3.**
- 93rd: the reader put the Posts Minister after Erhard's question; the minutes have the Posts Minister first. The link is reversed.
- 93rd: the potato debate (`-5`) had no link to the tree's decision (`-5` of the parent); a link is added.
- Five more links tie the audit's new entries to the papers and parts they come before (Grewe's report after the American move; the French proposals before the Family Ministry's submission and the Family Minister's part; the two June acts; TOP 5's last two parts). Two links the audit wrote, from the tree's parts of Oct. 2 (Grewe) and Oct. 17 (Langer) to West Germany entries, failed patch-check: a subentry follows only parts of its own sitting. Struck; the days' order rests on the dates there.

**C17, the entry's own act missing from `c`: 4.**
- The tree's `cal.1963-10-02.europe-and-the-alliance-federal-republic-3` lacked the Interior Minister's words (no breach of the law; subversion counts too). An `edit` (kind `expand`) adds them, folds in the reader's `add-words` on the charges, and takes out the Posts Minister's words, which the reader's part `-3` now carries whole.
- 94th `-3`: the Treasury Minister's question on the Soviet grain reserves.
- 94th `-5` and `-12`: the lists of those in each debate.

**C19, the order of `n`: 1.** `cal.1962-12-10.west-germany-2` had a second "To check:" after its Check.

**C21, a card for another work: 1.** `cal.1966-12.west-germany` put [[w.schoenbaum-waging-war-and-peace]] (Schoenbaum on Rusk) behind "To check:" for the note's "Schoenbaum: Landesverrat". Taken out; the note's words stay in the parenthetical. A card for *Landesverrat* is a lead.

**C24, a spent "To check:": 1.** The 62nd's parent kept "To check: the rest of the minutes (B, E, G, 1–9)". All are now read. Taken out by `edit`.

**C28, Made public: 87.**
- 78 notes said "the print volume's year not read". The edition's TEI header gives it (Oldenbourg, 2006). Now "Made public: [[w.kabinettsprotokolle-1963]] (the print volume, Oldenbourg, 2006; the Bundesarchiv's online edition)". The card's note is corrected the same way.
- 3 public acts were given a "Made public:": the Act of May 22, 1965, the signing of July 24, 1964 (announced in the *Bulletin*), and the SPD motion printed as a Drucksache. Struck.
- 6 papers that AAPD 1963, DzD IV 9/1 or the SPD caucus volume print lacked the Check naming the earlier printing (reading.md, "Made public").

**C29, a disagreement with a line already in: 1.** The tree's `cal.1963-07-04.europe-and-the-alliance-federal-republic-5` dates the Youth Office "July 4" (Granieri). The 94th's TOP A heading and n.15 give the agreement as of July 5, 1963. A `check` op adds this, and an `add-words` op adds the agreement's terms for appointing staff.

**C30, witnesses: 8 rows.** The four minutes' rows said "the edition's notes give no file number"; the TEI gives the shelfmarks, now in `where`. Four rows added for the audit's entries: the Dec. 6 letter, the NATO papers (PA AA B 130, vol. 5065), and Regulations No. 19 and 91.

**C1, C5 and C31, dated acts neither entered nor rowed: 17, now entries of the audit.**
- 62nd: Schröder's circular of Jan. 30 (n.4); the Economics Ministry's support for the flour subsidy, by Jan. 30 (n.18); Regulation No. 19 of Apr. 4, 1962, Regulation No. 91 of July 25, 1962, and its taking effect on Dec. 1, 1962 (n.18); the Dutch and Belgian ministers' withdrawal, by Jan. 30, and the conference of Mar. 25–26 (n.6). The last two had been in the tree part's line only; each is entered now.
- 93rd: the Posts Minister's Augsburg case (TOP 2, a part); Grewe's report and request, by Oct. 2, and the American move at NATO, by Oct. 2 (TOP 4, n.17); Josef Augstein's word to his brother and Rudolf Augstein's judgment, June 1963 (n.6). The June acts had been in the Oct. 2 *Spiegel* entry's line only; each is entered now.
- 94th: the BND's report of Sept. 24 (n.4); the Finance Ministry's speaking note of Oct. 7 (n.7); the Washington embassy's letter to Carstens of Dec. 6 (n.1); the French government's ten board members, by Oct. 4, and its proposals of Altmeyer and Clément, by Oct. 9 (TOP A, n.15).
- C20: the Foreign Office's record of the Brussels Council (n.4) is the meeting's record, not an act. It goes behind "To check:" on `cal.1963-01-29.europe-and-the-alliance`.

Counts by kind: C7 4; C6/C25 2; C25 6; C8 3; C11 6; C12/C19 18; C14 3; C17 4; C19 1; C21 1; C24 1; C28 87; C29 1; C30 8 rows; C1/C5/C31 17 entries (and 1 C20 `to-check`).

## The reader's "Passed over", against C9 and C10

- The sittings the notes name by "Siehe" or "Fortgang": pages not reached, not an exclusion. Listed below for the next batch.
- 62nd n.24 (PA-DBT 3111) and 95th n.2 (the farewell receptions' files): the notes name files only, with neither an act nor a day. Leads, as the reader has them.
- "Held by existing entries": checked. All hold except the 93rd's n.6 (the June acts, told only in another entry's line) and the 62nd's n.6 (not rowed). Both are now entered.
- 94th n.10 "1955": n.10 has no 1955; the row is garbled. 94th n.11: the draft act that "failed in the third legislative period" (1957–61) may fall before the span. It waits on the 1961 volume's 141st sitting.

Rows the reader did not write, outside the span (C3): the IDA founded 1959 (62nd n.16); the Weimar constitution of Aug. 11, 1919 (93rd n.2); the treaty on Germany of May 26, 1952, as of Oct. 23, 1954 (93rd n.7); the security office set up in 1956 and the MAD of 1984 (93rd n.9; 1984 after the span); the Cabinet decision of July 11, 1955, the BND set up Apr. 1, 1956 and the Chancellor's letter of Mar. 28, 1955 (93rd n.11); the NATO report and Council approval of Dec. 14, 1956 (94th n.3); the Cabinet decision of May 22, 1957 (94th n.12).

## Pages not read; for the next batch

- The sittings the four sittings' notes cite, by volume:
  - 1963: the 59th (Jan. 9, TOPs 3, I, K); the 60th (Jan. 16, TOPs 1, 3); the special sitting of Jan. 25 (TOP 1); the special sitting of Feb. 4 (TOP 1); the 63rd (Feb. 6, TOPs A, 1, 2, 6); the 64th (Feb. 13, B); the 68th (Mar. 15, C); the 71st (Apr. 3, C); the 73rd (Apr. 24, A, 3); the 74th (May 2, D); the 77th (May 22, 4); the 80th (June 19, C); the 82nd (July 3, 2); the 90th (Sept. 11, F); the 92nd (Sept. 25, A); the 96th (Oct. 23, B, 3); the 99th (Nov. 13, B); the 101st (Nov. 27, D); the Cabinet Committee for Economics, 9th (Dec. 10, 1962, TOP 6) and 12th (Mar. 12, 1963, TOP 5).
  - 1964: the 111th (Feb. 19, 3); the 112th (Feb. 26, 1, 3, D); the 113th (Mar. 4, G); the 141st (Oct. 28, 11).
  - 1962: the 29th (May 23, 10); the 39th (Aug. 1, G); the 53rd (Nov. 15, 3).
  - 1961: the 141st (Mar. 3, B); the 143rd (Mar. 22, D); the 160th (Sept. 20, 2).
- The papers the notes cite (AAPD 1963, DzD IV 9/1, *SPD-Fraktion 1961–1963*, the *Bulletin*, the *Amtsblatt*, the Bundesarchiv and PA AA files, Seebohm's Nachlass): registered unread.
- Follow-ups for the merger lane, not touched: the tree holds doubled entries on the 93rd's notes: `cal.1963-07-25.europe-and-the-alliance-federal-republic` and `-2` (Selbach), `cal.1963-07-30...` and `-2` (the Justice Ministry), `cal.1963-08-23...` and `-2` (the Interior Ministry), `cal.1963-09-17...` and `-2` (Augsburg). Each pair is one act; `combine`.

## Leads (C32)

- The reader's, kept: BGBl. 1968 I 709 and 949 and the Bundestag's votes; PA-DBT 3111; Seebohm's notes, N 1178/10e; the farewell receptions' files.
- Add: a card for Schoenbaum, *Landesverrat*, 229 (the 95th's n.8), before it is cited by card. The *Amtsblatt der Europäischen Gemeinschaften* 1962, 933 and 1904. The year of AAPD 1963 (its card says "Check"), which would move "Made public:" on six entries.

## Disregarded under C1

The reader's ground for the Fortgang rows, "not in the assignment", was treated as pages not reached, not as an exclusion. The assignment's "every sitting the calendar cites" limits which pages are read, not what is an entry on a page read. On those pages every dated act is entered above.
