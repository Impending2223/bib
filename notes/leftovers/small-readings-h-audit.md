# Small readings, part H: the audit (Dec. 9, 2026, Opus)

The patch is `inbox/2026-12-09-small-readings-h.yaml`, corrected in place. `./bib patch-check`: 0 errors, 32 warnings. All 32 are "one event?" flags and duplicate flags on entries that are distinct (below). R0: I disregarded nothing in my brief. I went through R59 against the patch.

## What I read

- Pfeiffer, *Official History of the Bay of Pigs Operation*, vol. III, the Drive's copy: the cover and title page; pp. 1–79; the source notes of Part I and Part II (pp. 347–56). The printed page is the PDF page less 9 through these pages.
- *Operation Zapata*, the Drive's PDF: pp. 5, 163–64 (Dennison) and 194–95 (Lansdale). The printed page is the PDF page less 24.
- Fursenko and Naftali, *One Hell of a Gamble*, the Drive's PDF: the pages the Mar. early entry cites. The printed page is the PDF page less 16.
- The local FRUS text: 1958–60, VI, docs. 419 and 475.
- Every copy is deleted.

## A correction to every entry: when Pfeiffer III was made public

- The copy's cover carries two stamps: "CIA Historical Review Program, Release as Sanitized, 1998", and "JFK Act Release, 09-26-98". So vol. III was made public on Sept. 26, 1998, under the JFK Records Act. It was not among the volumes released in 2011.
- The reader wrote "Made public: Pfeiffer, III (declassified 2011)" on 27 entries. I changed each to "III (released 1998, under the JFK Act)".
- For the session, not the merger of this patch alone: 10 entries already in the tree (`lists/cal/196003.yaml`, from part G) say "III (declassified 2011)", and reader i's patch says it 91 times. They want the same change. I did not touch the tree or i's patch.
- The card `w.pfeiffer-official-history-of-the` says "Four volumes declassified 2011". That is true of vols. I, II and IV only, by the cover of III. The card wants correcting; I did not touch `works/`.

## The session's points

1. **Pp. 1–31 and R1.** Nothing on pp. 1–31 falls on or after Jan. 6, 1960, except the DCI's meeting of Jan. 8, 1960 (pp. 30–31, the Cabell briefing), which the reader entered as add-words on `cal.1960-01-08.cuba`. The reader's note says pp. 1–31 run to Jan. 7; that is wrong by that one meeting, which is entered.
2. **The year-dated entries.**
   - `cal.1960.cuba-bay-of-pigs-4` and `-5` (the Montego Bay weekend and Helms's call): Drain places the call after the Powers affair. I dated both "1960, after May 1", `at: after 1960-05-01`, with a Check that the year may be 1961, since the project ran to April 1961.
   - `-2` (Fort Sherman): Lansdale names it with the first actions of "last March", but gives no month for it. It stays year-dated, with Checks on the month and on which training it was.
   - `-3` (Cox on security) and `-6` (Helms stays out): the pages give no closer date.
3. **The Lansdale split** (`cal.1960-03.cuba-bay-of-pigs`, edit, `kind: correct`). It holds. Lansdale's sentence joins the installing on Swan Island to the obtaining "last March". But the Taylor board's narrative has Radio Swan installed and ready on May 17 (*Operation Zapata*, 5), and Dennison's command helped build the facilities there in April (163). So the installing belongs to its own entry, "By May 17". I wrote that record into the edit's note. The use of Fort Sherman is Lansdale's own addition, with no date, so it is its own year-dated entry.
4. **The gloss on `cal.1960-03-17.cuba`.** It is right under R19b: Eisenhower's account is a later recollection, dated and attributed. It agrees with the "Made public" sentence the session wrote for part G, since the same memoir sentence is both the first open printing of the Guatemala order and a later account of it. But the entry's own "Made public" named a 1985 printing first, though *Six Crises* (1962, 352) named the training of the exiles and *The White House Years* (1965, 533) named the order. Under R27 any work naming the act counts, so I corrected the Made public in the edit's note to give those two first. I also dated Gray's letter right: it is undated, and Pfeiffer quotes it from Gray's letter to William Colby of Dec. 3, 1974 (79 n.*, n.53).
5. **The `follows` the reader could not set.** The Gray–Eisenhower conference of Feb. 17 is a subentry of `cal.1960-02-17.defense-6`, so a follows onto it from another thread is refused. I put it on the parent: `cal.1960-02-17.defense-6` follows `cal.1960-02-17.cuba-bay-of-pigs`. The Special Group agreed to put the plan to Gray so that he could get the President's reaction (III, 49), and the conference ran 3:17–3:55 p.m. Patch-check takes it. The merger need do nothing more.
6. **The 32 warnings.** Every pair is distinct; the merger resolves each duplicate flag with `--take keep`.
   - Feb. 18: King's three asks (Perkins on sugar, Pawley on the *Diario*, Holland on money) are three acts.
   - Mar. 2 `cuba-5` (the Operations Coordinating Board on the fire-bomb flights): distinct from `cuba` to `cuba-4` (the JCS paper, Cuba's diplomats, the announcement, Herter). The same Board sitting also has `cal.1960-03-02.europe-and-the-alliance-3` in another thread; the tree keeps a sitting's matters apart, so I left them, but the merger may consider a parent.
   - Mar. 9: `cuba-2` (Rubottom), `cuba-3` (the Board), `cuba-4` (Belk's memorandum to Gray) and `cuba-5` (Belk's briefing note) are four acts.
   - March, by month: the transmitter and the CIA survey.
   - May 17: the installation (`cuba`) and the readiness for broadcasting (`cuba-bay-of-pigs`). I added a follows: the readiness follows the installation.
   - 1960, by year: Guatemala, Fort Sherman, Cox on security, the weekend, the call, Helms staying out.
   - June: Jones's safe houses and training, and Bissell's decision on who runs the project.
   - Dec. 6: the crypt change here, and reader i's `-2` (Esterline's paper).
   - May 5, 1961: the news conference and Hawkins's memorandum.

## What I changed, entry by entry

- Pinpoints moved to the page where the note's marker sits (R35a): Jan. 21 (45 n.15); Feb. 2 and Feb. 3 (47 n.17); Feb. 11 and Feb. 12 (48 n.19, and 48 n.** on Feb. 12); Feb. 15 (48 nn.20–21, 49 n.22); Mar. 9 `cuba-4` and `cuba-5` (63–64, 64 n.37); the June entry (39 n.10); `cal.1960.cuba-bay-of-pigs-4` (40–41, 41 n.11).
- Forward "See" links dropped or turned back (R29): Jan. 8, the January entry, Fort Sherman, `-3`, `-4`, `-5`, `-6`. On Mar. 9 `cuba-4` the pointer to the NSC meeting of Mar. 10 now reads "The meeting:", since it names the meeting the memorandum is for.
- January (`cal.1960-01.cuba-bay-of-pigs`): a To check for the Special Group's proposed agenda of Jan. 12 (42 n.12), and a Check on how much of the month's line is the meeting of Jan. 13 and that agenda.
- Feb. 2 and Feb. 19: dated "By" (R15a); the pages report them without a day of their own.
- Feb. 3: dropped a To check for E. Scott's memorandum of Feb. 3; 47 n.18 cites it for a Defense meeting, not the Special Group.
- Feb. 17, the Special Group (`cal.1960-02-17.cuba-bay-of-pigs`): added Dulles's agreement, that day, to give the group a covert program against Castro (III, 58). The reader had put it in a parenthetical (R33b). Added Scott and Castro to the names and tags; a Check on which point Herter made; a Check on whether Dulles agreed at the meeting or after Gray brought back the President's request.
- Feb. 17, Gray's entry (`cal.1960-02-17.cuba`): the add-words now say "Eisenhower doubts", not "He doubts". I took out a cite of III, 58, which does not bear out that line.
- Feb. 18 (Perkins): a Check on which Ambassador Hill; Pfeiffer gives no first name.
- Feb. 19 (Washburn): the cartoon sentence now says what was done: the USIA's planned cartoon effort goes to the CIA.
- Mar. 2 `cuba-5`: dropped a `name:quesada-elwood-r` tag (he is not in the line) and the Quesada sentence in the Check. Quesada's effort is an act of its own and waits for a reader (below).
- Mar., early (`cal.1960-03.cuba-bay-of-pigs-2`, Fursenko and Naftali): the line now says what their account has (the survey complete, a plan ready for signature); the Checks say there is no day, place it after Braddock's letter and before the Special Group meeting, and note that their source note bears on the next sentence only.
- May 17 (the Swan Island installation): dropped a To check for Watson; the Check now gives the board's date and Dennison's April work.
- Fort Sherman, `-3`, `-4`, `-5`: as in point 2. On `-3`, "the Assistant DDP for Action" is now "the A/DDP/P", as the page has it, with a Check that the crypt was JMARC until December 1960 (46 n.*).
- The June entry (`cal.1960-06.cuba-bay-of-pigs-2`): the gloss set in date order (R19b): Esterline, Oct. 3, 1973; McLean's history, December 1973; the source close to the DDP, Dec. 12, 1973; Elder, June 14, 1974; Bissell, Oct. 17, 1975; Drain, Jan. 8, 1976; Pfeiffer, 1984.
- Mar. 25 cite: the parenthetical trimmed to the part of the line the page bears.
- Mar. 17 edit (base 19b0d77e): now also sets `n`, with the Made public corrected (point 4) and the To check for *The White House Years*, 533, folded in. The separate `to-check` op on that entry had made a three-way conflict on `n` and broke the claims check, so I removed it.

## What the merger must do

- Merge the patch. Resolve the 15 duplicate flags with `--take keep`.
- Every ledger claim is used; nothing to drop.
- The Mar. 17 edit and the Lansdale edit carry bases (19b0d77e and f68c9043). If either entry changes before the merge, redo the edit on the new rev.
- For the session: correct "declassified 2011" to the 1998 release on the 10 tree entries and in reader i's patch, and correct the card's note (above).

## What waits for a Sonnet reader

- III, 47 n.18: King's memorandum for the record, June 26, 1960, of a meeting with a Defense representative on Cuba.
- III, 47 n.18: E. Scott's memorandum for the record, Feb. 3, 1960, of a meeting, 9:00 to 10:15 a.m.
- III, 47 n.18: Cheever to the Deputy Director for Support, Feb. 4, 1960, on a special allowance for a CIA representative to CINCLANT.
- III, 51 nn.24–25: Esterline's talk with King, 11:00 a.m., Feb. 18, 1960.
- III, 56: the Agency's full support of Quesada's effort, at the Federal Aviation Agency, to stop the flights over Cuba.
- III, 79 n.*: Gray, after Mar. 17, 1960, begins to make a memorandum of every meeting on the subject.
- III, 347 (Part I, n.12): a memorandum for the record, Jan. 27, 1961, "WHD Reporting on the Cuban Revolution and the Rise of Fidel Castro to Power". The page cites it for a finding of 1958; the memorandum itself is of the span.

## Persons named with no name entry (no rows added)

- Milo Perkins; Alfred T. Cox; Richard D. Drain; Ramón Barquín; David Phillips; James Flannery; Robert Reynolds; Philip Toomey; Edward Stanulis; J. E. Pond Jr.
- Ambassador Hill: unidentified. `hill-robert-c` exists, but the page gives no first name, so I tagged no one.
- Joseph Scott is now tagged `name:scott-joseph-w`, the State officer on Cuba.

## Works with no card

- The CIA Inspector General's survey of the Cuban operation (October 1961).
- Alfred T. Cox, "Paramilitary Ground Activities at the Staff Level" (CIA Staff History 183, 1970).
- McLean, *Western Hemisphere Division 1946–65* (December 1973).
- L. K. White's diary notes.
- Pfeiffer's oral history interviews (Esterline, Bissell, Drain, Elder).
- Gray's letter to William Colby, Dec. 3, 1974.
- Jackson's history of Dulles as DCI (already listed by the G audit).

## Witnesses owed

- None is registered for Pfeiffer III's source notes 1–53 or for *Operation Zapata*'s narrative and testimony.
