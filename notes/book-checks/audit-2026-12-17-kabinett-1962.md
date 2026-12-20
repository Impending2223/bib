# Audit of `inbox/2026-12-17-kabinett-1962.yaml` (*Kabinettsprotokolle* 1962: the 54th, 55th, special, 56th, 57th and 58th sittings, Nov. 20 to Dec. 19, 1962)

Auditor: Claude (Opus), Dec. 18, 2026. Reader's file: `notes/book-checks/kabinettsprotokolle-1962.md`. Witnesses: `inbox/witnesses/2026-12-17-kabinett-1962.yaml`.

Tokens: about 260,000 (estimate; the session's log has the exact count).

## Pages opened

The edition's own PDF of each sitting, `https://kabinettsprotokolle.bundesarchiv.de/resources/pdf/<sitting id>.pdf` (the API listing the reader used answered 400 to this host; the PDFs answered), each read whole on its text layer, minutes and every note: 54th (6 pp.), 55th (5), special sitting (7), 56th (9), 57th (7), 58th (5). The copies were kept in a directory of the scratchpad and deleted after reading. The edition has no printed pages; cites go by sitting, TOP and note, as the reader set them.

## Ops checked

The reader's patch: 104 adds, 6 `add-words`, 3 `check`, 1 `to-check`, 1 `names`, 1 `follows`; all 116 checked against the minutes and notes. Tags, places and threads: all of them checked (two faults found in the first five).

The mended patch: 146 adds (102 of the reader's and 44 by the audit), 8 `add-words`, 5 `check`, 1 `cite`, 1 `to-check`, 1 `names`, 34 `follows`. Two of the reader's adds were struck as duplicates of tree entries and their claims released (`ledger.drop`); the 44 new ids are claimed. `./bib patch-check`: 0 errors, 166 warnings (dense-day "also holds" and "a duplicate of?" lines; each pair it ranks was read: parts of one sitting against one another, separate acts, or unrelated threads).

`./bib dupes` on the reader's patch: its high-ranked pairs outside the patch were read. Two are true duplicates (C7 below). The rest are distinct: a part against its sitting, Adenauer's report against his letter of Nov. 27, the Brandt telegram against the part that reports it.

## Faults, by kind (op, page)

C7, duplicates: 2, struck.
- `cal.1963-01-30.west-germany` (58th, n.12) is the tree's `cal.1963-01-30.europe-and-the-alliance-federal-republic-9`. Replaced by a `cite` op there; the Dec. 19 part's link repointed.
- `cal.1963-04-30.west-germany` (57th, n.7) is the tree's `cal.1963-04-30.europe-and-the-alliance-federal-republic`. Replaced by `add-words` there. Its line also said what the page does not ("in answer to the Cabinet's decision").

C7, two acts in one entry: 4, split or cut.
- `cal.1962-11-28.west-germany-7` (55th, TOP C, n.14): the ministers alone at 10:40 and the spokesman's press conference after. The press conference is now `cal.1962-11-28.west-germany-10`, with `follows`.
- `cal.1962-12-06.west-germany` (56th, n.19): held the American pressing, which is Cronk's letter of Dec. 10 (`cal.1962-12-10.west-germany`). Cut.
- `cal.1962-12-12.west-germany-2` (57th, TOP B, n.14): Brandt's telegram and Adenauer's report of it, which is the tree's part `-5`. Cut to the telegram.
- `cal.1962-07.turkey` (special, n.10): the consortium of July and the Secretary-General's $45 million proposal, which Lahr gives at the sitting. The proposal is now `cal.1962-11-29.turkey`, "By Nov. 29".

C8, the line: 8.
- A document's number in the line, moved to `n`: `cal.1962-11-13.west-germany` (IV/733), `cal.1962-11-16.west-germany` (IV/755), `cal.1962-12-05.west-germany-7` (IV/704), `-11` (IV/809), `cal.1962-12-13.west-germany-3` (IV/845).
- `cal.1962-12-07.yugoslavia` (special, n.1): a verbal note with no matter. The editors cite it for the bombing; the line now says so.
- `cal.1962-12-05.west-germany-9` (56th, TOP B): Westrick's words on the NATO decision garbled. Rewritten from the minutes. Rudolph, *Wirtschaftsdiplomatie*, was given as if read; it is now behind "To check:".
- `cal.1962-12-08.west-germany` (55th, n.9): "A communiqué of the day is printed" spoke of the record. Now "A communiqué is issued."

C25 and C2, the line says what the page does not, or the cite does not support it: 3.
- `cal.1962-11-28.west-germany-4` (55th, TOP 3): the 55th gives the Interior Minister's view only by reference. The terms come from the 54th, n.14, now cited; the reader's Check dropped.
- `cal.1962-10-24.european-community` (special, n.3): "sends the Council": the note says only "vorgelegt". Reworded; "powers" supplied to a broken clause.
- The witness rows: every minute's `where` gave B 136/36128. The edition's notes give that file only for sittings of 1963 (55th n.9; 56th n.12). Corrected in the witnesses file.

C17, the entry's own act missing from `c`: 3.
- `cal.1962-11-29.west-germany-2`: Adenauer asks whether all the Commission's members approved; Erhard: yes.
- The 55th's line: the miners' bonus put off to the special sitting (B), added to the reader's `add-words`.
- The special sitting's line: Adenauer's word on the bombing of the trade mission (A), added to the reader's `add-words`.

C12 and C19, names: 2.
- `cal.1962-11-29.west-germany-5`: John XXIII named and not tagged.
- `cal.1962-12-19.west-germany-5`: "Names: Dahlgrün", not in the line; he is now in it.
- The register: the reader's row `thedieck` duplicated `thedieck-franz` (`./bib check` error). Removed from `sources/people.yaml`; unused by any entry.

C6, loose-date forms: 2. `cal.1962.turkey` "1962, summer" and `cal.1963.turkey` "1963, early" (the `when` lacked the season and the part of the year).

C28, Made public missing on a private paper or act: 30. The submissions, letters, notes, the NATO Council's decision and recommendation, the Budget Committee's resolution, the departments' meeting of Dec. 11, Brandt's telegram and Eckardt's errand: each now has "Made public:" the print volume, 2005.

C29, a disagreement with a line already in that the reader missed: 1. `cal.1962-12-05.europe-and-the-alliance-federal-republic` says "To Britain: advances up to DM 300 million". The minutes (TOP 3 b) approve the Foreign Office's requests within the 1963 appropriations; the DM 300 million is Hopf's figure for an advance whose cover was open. Check added. The reader's second disagreement is not one: the Nov. 28 line says the miners' bonus was put off to the special sitting, which is what the 55th's minutes say (TOP B). The matter was then taken on Dec. 5. The reader's Check on the part says so, and stands.

C14, the day's order and the time: 2.
- No order was set among the parts of the 55th, special, 56th and 58th sittings. The minutes record the items out of the agenda's order (55th: A, 2, 1, 3, 4, 5, B, C; 58th: A, 4, 1, 2, 3, B, C), that is, as taken. 33 `follows` ops now chain the parts on that basis, the weakest presumption, stated in each.
- The 58th's minutes put TOPs 4, 1, 2, 3, B and C after 12:15 ("Anschließend"), the sitting ending at 13:15. Those six parts now carry `time_range` 12:15–13:15, `range_basis: record`.

C1, C5 and C31, dated acts missing from the patch with no ground of C9 or C10: 44, now entries of the audit.
- 54th: the Nov. 20 press conference (n.17); the Plenipotentiary's telegram, by Nov. 20 (TOP C); the Economics Ministry's note of Nov. 17 and the Chancellery's of Nov. 20 (n.5).
- 55th: the Defense Ministry's letter of Nov. 13 (n.6); the Nov. 28 press conference (n.14); the council of elders, Nov. 28 (TOP A); the Olympic communiqué of Jan. 12, 1963 (n.9); the Post council's deputy member leaving, Oct. 15 (n.10).
- Special sitting: the Vatican Council's opening on Oct. 11, 1962, the end of its first period on Dec. 8 and the second period set for Sept. 8, 1963 (n.2); the Pope's illness, by Nov. 29 (TOP B); the social-security conference set for Dec. 10–15 (TOP 1, n.8); the Eastern-bloc states' word, by Erhard (TOP 1); the OECD Secretary-General's proposal (TOP C); the Economics Ministry's speaking note of Nov. 26 and note of Nov. 29 (nn.10, 12); the Foreign Office's submission of Nov. 26 and the Economic Cooperation Ministry's of Nov. 30 on the Euphrates dam (nn.14–15); the economics ministers' conference, Dec. 13 (n.19).
- 56th: the Labor Ministry's letter of Dec. 4 (n.4); the High Authority's view, by Dec. 5 (TOP 2); Strauss's halt of procurement over DM 1 million, by Nov. 24 (TOP 3 a); the joint Congo submission of Nov. 30 (n.13); the Economics Ministry's news of Jan. 15, 1963 (n.14); the postal vehicles stripped in the Congo, by Dec. 5 (TOP 5); the Agriculture Ministry's submission of Nov. 30 (nn.15, 23); the Economics Ministry's submission of Nov. 30 with the draft ordinance (n.16); Britain's stance on the NATO decision, by Dec. 5 (n.16); the three firms' contracts of October and the Economics Ministry's notes of Oct. 18 (TOP B, n.17); the Federal Railway's rises set for Jan. 1, 1963 (TOP G); the Bundestag committees' readiness to spend, by Dec. 5 (TOP D); the war-victims committee's proposal, by Dec. 5 (n.29); the Bundestag's readings of Dec. 5 (TOP H, n.30); Ripken's death, by Dec. 5 (TOP 1). The export-list ordinance of Dec. 14 (n.19) went by `add-words` and a Check into the tree's `cal.1962-12-18.europe-and-the-alliance-federal-republic`, which records the same ban from the *Deutschland Chronik*.
- 57th: North Rhine-Westphalia's word to Westrick, by Dec. 12 (TOP 2).
- 58th: the Dec. 19 press conference (n.1); Schröder with Couve de Murville, Dec. 16–17 (n.1); the Foreign Office's record of Oct. 26 (n.5); its submission of Dec. 15 (n.7); the Chancellery's note of Aug. 9, 1963 (n.7); the Posts Ministry's submission of Dec. 17 (n.9).
- Threads: the four Vatican entries are filed under `italy`, the nearest, with "Check: the thread". The patch proposes a thread for the Holy See and the Council (C4).

C30, the notes pass: not done by the reader, and not done here. The reader registered only the six minutes. The archival files, studies and printed papers each note names (B 102, B 106, B 136, B 145, PA AA, DzD, Bulletin, *Stenographische Berichte*, Seifert, Schoenbaum, Özren, Rudolph and others) are to be rows, open where not held, with edges in `sources/witnesses/by-work/kabinettsprotokolle-1962.yaml`, which does not exist. The reader's ground ("their content is not stated") is not one. It goes to the next batch with the volume's notes named above.

Counts by kind: C7 6; C8 8; C25/C2 3; C17 3; C12/C19 2 (and 1 register row); C6 2; C28 30; C29 1; C14 2; C1/C5/C31 44 entries; C30 1 (open).

## Passed over: outside the span (C3), C9, or already entered (C31)

How made: each act or state of things the six sittings' minutes and notes date, item by item, was checked against the patch, the tree (`grep`, `./bib show`) and the 1963 patch. Each item below is outside the span, already entered, or a pointer to an unread sitting.

- Special, n.5: the OEEC, founded 1948, and its long-term programmes: outside the span.
- Special, n.6: the report of May 5, 1955 on energy (the "three wise men"); the Cabinet Committee for Economics, 58th sitting, Sept. 10, 1956: outside the span.
- Special, n.7: the EEC treaties of Mar. 25, 1957 and the consent law of July 27, 1957: outside the span.
- Special, n.1: the break in relations with Yugoslavia, 1957: outside the span.
- 55th, n.1: the GB/BHE motion of Oct. 24, 1955 against Kraft and Oberländer, and the Bundestag's refusal to treat it: outside the span.
- 54th, n.14: the Cabinet's 88th sitting, Dec. 9, 1959, on all-German teams for 1960: outside the span.
- 57th, n.8: the Cabinet's 78th sitting, Sept. 16, 1959, on the American coal contracts: outside the span.
- Already entered, cited there: the FDP ministers' resignations, Nov. 19 (`cal.1962-11-19.europe-and-the-alliance-federal-republic`); Hopf's leave and Walter Strauß's dismissal, Nov. 5 (`cal.1962-11-05...`, `-2`); the question time of Nov. 7–9 (the tree's Bundestag entries of those days); Strauss's resignation, Nov. 30; the IOC's and NOC's letters of Mar. 8, May 10, Oct. 20 and Oct. 22, 1962; the inter-zonal committee, Nov. 9 and Dec. 11; North Rhine-Westphalia's refusal, Oct. 23; the Bundestag's call of Oct. 24; Spierenburg, Sept. 25; Linthorst-Homan, Nov. 7; the conference of Dec. 18; the Cabinet re-formed, Dec. 14; the Treasury notes and the bills of Dec. 17; the bridging allowance law, Dec. 3; the coalition agreed, Dec. 11; Adenauer's announcement, Dec. 7.
- The 54th's TOPs 1 and 2 and the 57th's TOP 1: entered by `2026-12-17-german-cabinet-1963` (`cal.1962-11-20.west-germany`, `-2`; `cal.1962-12-12.west-germany`).
- The persons named only by office in the personnel items: each item is in its part's line. The reader's ground "no row without a name" is not one and passes nothing over.
- Records of a meeting made afterward (the Foreign Office's records of Nov. 19 and 20 of the Washington talks, 54th n.3; the Economics Ministry's note of Dec. 20 of the meeting of Dec. 11; the conference office's note of Jan. 16, 1963; the Agriculture Ministry's note of Jan. 11, 1963 of the meeting of Dec. 11): the meeting's own record, not an act (C8); each is behind "To check:" on its meeting.
- The Chancellery's covering letter of Nov. 16 (54th, n.8): a covering paper that adds nothing (C9).

## Not read; for the next batch

- The sittings the notes name by cross-reference ("Siehe" and "Fortgang"). In the 1962 volume: 18th (Mar. 9), 24th (Apr. 25), 30th (May 30), 33rd (June 20, TOPs A, 2, 11), 38th (July 25), 39th (Aug. 1), 41st (Aug. 15), 48th (Oct. 4), 49th (Oct. 8, TOPs A, B), 50th (Oct. 10), 51st (Oct. 17, TOPs 2, 3, D), 52nd (Oct. 31), 53rd (Nov. 15, TOPs 4, 5, A, D); the Cabinet Committee for Economics, 6th (July 6) and 9th (Dec. 10, TOP A, the pipe embargo). In 1960–61: 121st (Sept. 14, 1960), 128th (Nov. 9, 1960), the special sitting of Jan. 30, 1961, 152nd (June 21, 1961). In 1963–64, for the 1963 volume's readers: 59th (Jan. 9, TOPs 2, 3, C, D), 60th (Jan. 16), 62nd (Jan. 30, TOP G), 64th (Feb. 13), 66th (Feb. 28, TOP H), 67th (Mar. 7, TOPs 2, 4), 72nd (Apr. 8), 73rd (Apr. 24), 78th (May 29), 80th (June 19), 103rd (Dec. 11, 1963), 113th (Mar. 4, 1964), 117th (Apr. 8, 1964); the Committee's 13th (May 30, 1963). Each dates an act the Cabinet took on the matter; its entry waits on the sitting's own minutes.
- The notes pass of C30 (above).

## Leads (C32)

- The reader's: BT-Drs. IV/755, IV/809, IV/845; *Bundesanzeiger* no. 241 (Dec. 21, 1962).
- Add: BT-Drs. IV/745 (new) and *Stenographische Berichte*, vol. 52, 2218–20 (the war-victims bill, Dec. 5); *Bundesanzeiger* no. 238 (Dec. 18, 1962), 1 (the export-list ordinance); *Dokumente zur Deutschlandpolitik* IV 8/2 and IV 9/1 (the Olympic communiqués); Rudolph, *Wirtschaftsdiplomatie*, 155–94 (no card found under that name; to be made before it is cited by card).
- A thread for the Holy See and the Vatican Council (C4).
