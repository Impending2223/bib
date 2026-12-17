# Audit: frus-1961-01-residue (the January 1961 residue: FRUS, UN doc. A/4711, Poole, the Congressional Record)

Auditor: Claude (Opus), 2026-12-17. Patch `inbox/2026-12-17-frus-1961-01-residue.yaml`; reader's note `notes/book-checks/frus-1961-01-residue.md`; witnesses `inbox/witnesses/2026-12-17-frus-1961-01-residue.yaml`.

Each of the reader's 35 ops (29 adds, 2 `add-words`, 2 `check`, 1 `primary`, 1 `follows`) checked against its page, each entry against its cites (C17), and each day's order (C14). Tags, places and threads were checked on every entry, since faults turned up in more than two. `./bib dupes` was run on the patch and every high pair read: no reader add duplicates a tree entry (`cal.1961-01-20.congo-lumumba` is telegram 420, distinct from 421). The patch now holds 134 ops: 121 adds (the reader's 29 kept, all mended where faulted; 92 new), 3 `edit`, 5 `add-words`, 3 `check`, 1 `to-check`, 1 `follows`. The `by:` line names this note. Ledger: 92 ids claimed for the new entries; the ledger and the patch agree (121 ids). `./bib patch-check`: 0 errors, 171 warnings, the same-day "one event?" and "a duplicate of" notices; the 68 duplicate pairs read, none a duplicate (`cal.1960-12-27.congo-8` given a Check against `cal.1960-12-27.congo-2`, the Secretary-General's message of the same day). Witnesses: the misnumbered row renamed; 15 rows added (Gray's note, Rusk's memorandum of Dec. 27, 1961, the memorandum for the files of Jan. 2, 1962, telegrams 3655, 1491, 1498, 733, 277 and 257, and six JCS papers Poole cites), with Poole's edges (257 nn.20–22, the items of n.22 lettered a–h in the note's order) as comment lines for the merger to fold. `python3 tools/daybook/leaveouts.py` on the reader's note and on this one: 0 lines.

## Pages opened

- FRUS 1961–63 (stored text, `sources/frus-text/`): XXI, docs. 36, 360; XXV, docs. 3, 78, 82, 356; VII–IX, microfiche supp., docs. 226, 227, 339; XX, docs. 3, 7, 8, 16; XXIV, docs. 4, 9; XVII, doc. 2; X, docs. 6, 13; XIV, docs. 1, 250, 263 (and 176, 187 for doc. 250's n.4); XVI, doc. 358 and X–XII, microfiche supp., docs. 236–37 opened only at their heads.
- UN doc. A/4711 (Mar. 20, 1961), printed pp. 4–18 (PDF pp. 8–22): pars. 1–35 and 43–48 read; page images checked for pp. 4, 7, 9, 10, 12, 13.
- Poole, *The Joint Chiefs of Staff and National Policy, 1961–1964*, 256–57 and nn.19–22 (the DTIC text).
- 106 Cong. Rec. 11192–93 (May 26, 1960), page images.

## Faults, by kind

**C28, Made public wrongly given (3):** `cal.1961-01-06.africa-algeria-morocco` (XXI 36; a published statement, struck); `cal.1960-10.space` (XXV 356; Zhukov's article published openly, struck); `cal.1960.west-germany` (VII–IX supp. 339; struck).

**C2/C25, a claim the page does not bear (5):** `cal.1961-05-18.intelligence` (XXV 82: Coyne "of the NSC staff" not on the page, struck); `cal.1960-12-19.congo-2` (A/4711 p. 4: "on Dec. 6 the Advisory Committee had asked them" not on the page, struck); A/4711 cites giving par. 11 on p. 5 (it is p. 4: corrected throughout); `cal.1961-01-10.west-germany` (VII–IX supp. 339: the Greece/Turkey sentence was the paper's own assessment, told as a German act: struck); the witness `x.1961-01-18.nsc-memorandum-of-discussion-474th-…` (the 474th meeting was Jan. 12: id renamed `x.1961-01-18.nsc-memorandum-of-discussion-1961-01-18`).

**C14, place, follows and time (8):** places `paris`, `algiers` on `cal.1961-01-06.africa-algeria-morocco` and `bonn` on `cal.1961-01-10.west-germany`, none on the record: struck (`ok:fields-place` where the field stays empty); `follows` on `cal.1961-01-10.west-germany-2` against the reader's own "order unknown": struck; `follows` of 343 in XX 8 (`cal.1961-01-18.congo-lumumba-2`) wrong: 415 now follows 412, 354 follows Canup's comment telegram; time bands missing on the split A/4711 days (Jan. 19, Jan. 21) and on telegram 421 (07:00Z, Africa/Lubumbashi): set; `cal.1960-05-26.law-of-the-sea-2` out of the day's order (the 49–30 vote before the colloquy): rewritten in order.

**C20/C24/C26, a cited record not put behind "To check:" (6):** Gray's note of Jan. 17 (`cal.1961-01-17.transition-and-staff-nsc-2`); Coyne to Bundy (`cal.1961-05-18.intelligence`); Lay's memoranda of Dec. 30, Jan. 4 and Nov. 25 (`cal.1960-12-30.space`, `cal.1961-01-04.space`, `cal.1960-11-25.defense-8`); the `primary` op on `cal.1960-12-14.space` named a record the series does not hold as its primary: now a `to-check`.

**C7, one entry holding two or more acts (8):** `cal.1961-01-04.space` (a Jan. 5 sentence, already in `cal.1961-01-05.space`: struck); `cal.1961-01-17.congo-3` (the Commission's learning of the transfer moved to a new Jan. 18 interview entry); `cal.1961-01-19.congo-4` (Coquilhatville and Stanleyville: split); `cal.1961-01-21.congo` (the Songolo talk and Elisabethville: split); `cal.1961-02-13.congo-3` (Kasongo and Sendwe; Ileo and Adoula: split); XX 8, telegram 421 (`cal.1961-01-20.congo-lumumba-3`: Munongo's call, Katanga's denial, Berendsen, Canup's comment: split in four); the reader's `add-words` on `cal.1960-05-26.law-of-the-sea` (a second day's vote put in the first's line: now an `edit`, kind expand, settling its "Check: the day's record").

**C8, the act told short of the page (7):** `cal.1960-12-23.congo-3`; `cal.1961-01-11.congo-2` (Okito, Finant, Miruho added); `cal.1961-02-14.congo-10`, `cal.1961-02-15.congo-12` (Kasa-Vubu's replies; Morocco and Senegal absent); `cal.1961-02-20.congo-11` (Quaison-Sackey's reservation); telegram 421; `cal.1960-05-26.law-of-the-sea-2` (Johnson's motion to reconsider, Goldwater's inquiry, Gore's point of order, the colloquy).

**C12, name tags missing (6 entries):** the law-of-the-sea entries (Johnson, Goldwater, Gore, Long, Mansfield, Cooper) and the A/4711 entries naming Congolese leaders; 21 rows added to `sources/people.yaml` (Miruho, Finant, Kasongo, Kakwala, Lihau, Eketebi, Ekoko, Dombo, Gbenye, Babadet, Manzikala, Nendaka, Mukenge, Kimvay, Moanda, Kini, Nguvulu, Dondo, Daniel Kanza, Duran, Gomberg).

**C29, a disagreement misstated (2):** the reader's `check` on `cal.1961-01-31.congo-6` set Poole against FRUS; Poole, 257 nn.20–21, gives two memoranda (JCSM-46-61, Jan. 30; JCSM-52-61, Jan. 31), so the two agree: now an `edit` (expand, settles its Check) carrying JCSM-52-61. The `check` on `cal.1961-02.congo`: Poole gives the day, Feb. 17 (JCSM-92-61): now an `edit` (correct), settling "Check: the days."

**C31, acts on pages the reader read, now entered by the audit (92 new entries):** A/4711, pars. 1–35, 43–48: 41 (the Commission's journey, sittings, interviews and the leaders' acts, Dec. 19–Mar. 20); XX 8: 3; 106 Cong. Rec. 11192–93: 1 (the 77–4 vote on Executive V, the Beirut agreement); VII–IX supp. 339: 4 (the paper's reported German, American and Senate acts); Poole, 256–57, nn.19–22: 13 (the JCS papers Jan. 24, 1961–Feb. 5, 1962, OPLAN 330-61, Kennedy's task force). The documents the reader read and surveyed, now entered: XX 3: 9; XXIV 4: 7; XVII 2: 3; X 13: 3; XIV 1: 5; XIV 250: 3 (Rusk's draft of Dec. 27, 1961; Kennedy's letter to de Gaulle of Dec. 31; the memorandum of Jan. 2, 1962).

**C29, a variant found (1):** XXIV 9 n.4 numbers Eisenhower's reply to Sihanouk telegram 615; the tree's `cal.1961-01-16.laos-3` has 773 (XXIII 66 n.2): a `check` op.

Counts: C28 3; C2/C25 5; C14 8; C20/C24/C26 6; C7 8; C8 7; C12 6; C29 3; C31 92 entries.

## The reader's table of exclusions

The rows on 1957, 1959, the DIA (Aug. 1961, entered from its own document) and the archival telegrams with no copy stand on C1 and C9 grounds. The last row (the surveyed documents) does not: its ground, time, is none C1 allows, and the documents were read. The audit entered what it could of them (above); what remains waits for a Sonnet reader, as below.

## Pages unread: they wait for a Sonnet reader

- A/4711: pars. 36–42 (Feb. 7–10), sections III–VI and the annexes; the front matter (p. 3). No page beyond p. 18 was read.
- 106 Cong. Rec. 11112–11191 (the debate of May 26, 1960).
- FRUS XVI, doc. 358 (Turkey: the Aug. 1960 request, Warren's departure, Alican's resignation, the budget of Feb. 7, 1961); X–XII, microfiche supp., docs. 236–37 (the CIA's program from Mar. 17, 1960); XXI, doc. 360 (McGhee's reply of Nov. 5, 1962; the Holden Roberto decision); XXIV, doc. 9 nn.3, 5 beyond the variant above: all already cited in the tree; their further reported acts wait for a Sonnet reader.
- Kennedy's letters of Oct. 13, 1961 to Adenauer and de Gaulle and de Gaulle's reply of Oct. 21 (XIV, docs. 176, 187 n.2): for the reader of October 1961.

## Disregarded under C1

The assignment's line that the leads "wait for a Sonnet reader and are not exclusions": documents already read are to be entered by whoever read them (C31), so the audit entered the acts they report.

Tokens: about 1.5 million read across two contexts (an estimate).
