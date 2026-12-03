# After the merges, audited (Dec. 3, 2026)

The patch is `inbox/2026-12-03-after-merges.yaml`, corrected in place. It now holds 91 ops: 4 adds, 63 edits, 10 `follows`, 4 `tag`, 2 `add-words`, 3 `names`, 2 `check`, 2 `primary`, 1 `cite`. The reader's patch held 4 adds, 59 edits and 18 other ops. `./bib patch-check` shows 0 errors. Its warnings are "sets only n" on the See edits, "one event?" and "duplicate?" on same-day entries of one thread (each a different act, below), and "sets only src" on `cal.1960-09-10.laos` (the rebuilt claim map; its hash matches the line as it stands).

Every edit's base was checked against the rev the entry has now, twice, the second time after the 09-11 merge began. All match.

`./bib check` ends with 26 errors, none from this patch or its rows and joins. 25 are unresolved merge conflicts on Sept. 29 entries, from the 09-11 merge under way. One is the register row `jack-c-miklos`, another agent's row: it is a form of `miklos-jack-c`, whom another source holds, so the row should go. The register rows and joins written for this patch raise no error.

## What I read

The reader's brief and note; `notes/frus-reading/after-the-merges.md`; the audit notes it names; the merged patches where an audit pointed to them; every entry the patch touches; and these documents whole, with their notes: FRUS 1958–60, II, doc. 174; III, doc. 119, and its supplement, doc. 262; IV, doc. 132; V, docs. 132, 218, 220, 221, 340, and the supplement's DR–26 and VE–43; VI, docs. 523, 525, 526, 530, 578; X, pt. 2, doc. 108; XIV, docs. 199, 203, 212, 221; XVI, docs. 63, 388, 390, 394; XVIII, docs. 319, 331; XIX, docs. 351, 353; FRUS 1964–68, XXIII, doc. 24; and S. Rep. No. 94-465, pp. 23 and 194. FRUS's lists of persons for 1952–54, XI, pt. 2; 1955–57, VIII; 1958–60, XV; 1961–63, XIX; 1969–76, E-8 (for Naim).

## The items of after-the-merges.md

- June audits, list 2's three ops and list 3's ops on `cal.1960-05-31.cuba-2`: carried out rightly. Added: the meeting's hour, the morning band (10:00Z–16:00Z, New York). Doc. 523 has Rubottom on "the meeting with Secretary Anderson this morning", and doc. 530 has Mann calling a few minutes before he set out for it (that call is its own entry, `cal.1960-05-31.cuba`).
- The See links between the June patches: the reader's 30 or so are right. Four were missed and are now edits:
  - `cal.1960-06-09.africa-2` takes "See [[cal.1960-06-01.europe-and-the-alliance-2]]". The June list 5 audit took that link out until list 1 merged.
  - `cal.1960-06-17.testing` takes "See [[cal.1960-06-15.testing-2]]" (the June list 4 audit: Hood's talk and Lloyd's letter).
  - `cal.1960-06-22.cuba-3` takes "See [[cal.1960-06-08.cuba-8]]" (the June list 2 audit: Herter's sugar testimony).
  - `cal.1960-06-27.cuba-16` takes "See [[cal.1960-06-27.cuba-7]]". The June list 5 audit asked whether the two are one event. They are not: cuba-7 is the delegation's arrival (doc. 535), and cuba-16 is Rubottom's report at Herter's meeting that Cuba may not mean to buy (doc. 536).
- On `cal.1960-06-17.europe-and-the-alliance-france`, the reader put "See" before "Made public". That order is now fixed.
- Not written: the June list 4 audit's "may" links from `cal.1960-06-27.testing-4` and `-5` to `-15`. The calls report the break-up, and testing-15 is Eaton's plan given after it. Each is already linked within the day.
- List 8's See on `cal.1960-05-26.indonesia-4`, the `primary` on `cal.1960-06-20.cuba`, and the doubled stops: right.
- `cal.1960-06-02.thailand`: right. Doc. 63 gives the restricted session "the morning of June 2", which settles the Check.
- The port-security entries (doc. 255) and the refugees and McGarr: rightly found to be different acts, linked by See.
- Editorial notes 3 audit, `cal.1960-08-16.latin-america` cut to the meeting (`kind: correct`): the cut is right. The span Aug. 16–21 is the Sixth Meeting itself (VI, doc. 578; DR–26). I corrected the edit:
  - Church, p. 194 ("the OAS censured the Trujillo government") bore only the condemnation that left the line, so it is out of the note and the claim map. A `cite` puts it on `cal.1960-08-20.latin-america-dominican-republic`.
  - The pointer forward to the Aug. 20 entry is out. A calendar note points back, and the Aug. 20 entry already points to this one.
  - The `correct` edit's sentence naming the settling record is now written: DR–26 dates the condemnation and the call to break relations Aug. 20.
  - "Names: Trujillo, Betancourt" is out, since neither is in the line now, and a `tag` op takes off their tags.
  - The words that left the line go to the Aug. 20 entry by `add-words`, from DR–26 and V, doc. 340, nn.2–3: the charge, Dominican complicity in the attempt on Betancourt's life, and the condemnation for acts of aggression against Venezuela. Betancourt is named and tagged there.
  - Not carried over: "June 24" and "stop selling it arms". No source read gives them.
- Sept. list 1 audit, the 458th NSC meeting of Sept. 7:
  - `congo-19` as a part is right. Its `follows` on `cal.1960-09-07.china` now rests on XIV, doc. 199 itself. The memorandum puts "the first portion of Allen Dulles' briefing" before the Congo. The record of action (NSC Action 2294) lists the anti-ballistic missile program, Sino-Soviet relations, Khrushchev's plans, then the Congo and Laos. The reader's basis cited XIX, doc. 351, which does not show the order.
  - `laos` following `congo-19` is right ("turning finally to Laos", XVI, doc. 388).
  - The parent did not name the Congo, though the Congo is one of its parts. The parent is now `kind: correct`. Its line gives the subjects of the briefing from the record of action, and the Council's discussion of the Congo. It takes the hour, 2:30 p.m. (`time: 1960-09-07T18:30Z`), and XIV, doc. 199 as a source, with the sentence naming the settling record.
- Sept. list 1 audit, the Check on `cal.1960-09-02.latin-america-2`: rightly settled. Doc. 220's subject is "Letter on Additional Financial Assistance from President Frondizi"; doc. 218 is the letter and memorandum of Aug. 9; doc. 221 is the reply of Sept. 7. Corrected: the settling sentence stood after "Names:". It now stands before "See". Its pointer forward to the Sept. 7 reply is out.
- Sept. list 1 audit, the See from `cal.1960-09-02.vietnam`: already in the line. Right.
- The combines of `congo-2`/`congo-3` and `latin-america-6`/`latin-america-2`, and the Poland plan: rightly found not to stand. The 09-3 audit struck congo-3, the 09-5 audit struck latin-america-2, and the 09-2 audit struck `cal.1960-02-26.trade`. The tree holds one entry of each.
- Sept. list 2 audit:
  - The three `primary` ops moved to second place: right.
  - The doc. 166 trim on `cal.1960-09-10.soviet-union-un`: right, with `-4` holding the Department's statement.
  - Corrected, the "Made public" year of two of the parts. This is the reader's line about "XVIII, doc. 119 and the supplement". The document is FRUS 1958–60, III, doc. 119 (1996), not XVIII. Under R27 the year is the earliest printing of any work cited. `cal.1960-09-07.defense` now reads "Made public: FRUS 1958–60, III (1996)": doc. 119 prints the item two years before the supplement. `cal.1960-09-07.trade` now reads "Made public: FRUS 1958–60, IV (1992)": IV, doc. 132 quotes Hoegh, Herter, Mueller and the Council's concurrence. The parent now cites XIV, doc. 199 (1992) and reads "Made public: FRUS 1958–60, XIV (1992)".
- Sept. list 3 and 4 audits:
  - `cal.1960-09-09.congo-7` as a part of `cal.1960-09-09.defense`, with no `follows` left: right. `laos-3` follows it: right.
  - The See on the Sept. 10 Jordan entry: right.
  - The Tweedy cable split from `cal.1960-09-19.congo`: right, and corrected. See "The new entries" below.
- `cal.1960-09-13.united-nations-3` and `cal.1960-09-08.middle-east`: the entry has the See and a Check on whether the two reports are one. Right; no op.
- Sept. list 5 audit:
  - `cal.1960-09-12.latin-america-6` as a part, and the re-ordered `follows` with PM–55 as basis: right.
  - The flag item's and the King's audience's links: right.
  - The rebuilt claim map on `cal.1960-09-10.laos`: right (hash 507a8a0b).
  - The two new parents of Sept. 13 and Sept. 16: corrected, below.
- The register rows: below.
- The joins of name-tags sweep 1: below.
- `lives.fold` and the Shah's surname-first form: changes to code, not events; the session does them. Neither can ride in a patch.

## The new entries

- `cal.1960-09-13.transition-and-staff` (the synopsis of Sept. 13): XIV, doc. 212 and XVI, doc. 394 are one paper. The line's sentence on which sections are printed was about the document (R8a), and the note already says it, so it is out of the line. Added: `place: washington`.
- `cal.1960-09-16.transition-and-staff-nsc` (the Board Assistants, Sept. 16): V, doc. 132 and X, pt. 2, doc. 108 both say "at their meeting of September 16". Added: `place: washington`, and `follows: [cal.1960-09-16.comecon]` with its sentence. The Board Assistants note the Working Group's reappraisal (X, pt. 2, doc. 108). The reader was right to take `comecon-2`'s link to `comecon` away, since a part follows only its siblings; the parent now holds the order instead. "Made public: FRUS 1958–60, V (1991)" is right, V coming before X, pt. 2 (1993).
- `cal.1960-09-19.united-nations-4` (the Eisenhower–Home talk): rewritten from FRUS 1958–60, II, doc. 174, which the reader had not read.
  - Doc. 174 gives the hour, 9 a.m. (`time: 1960-09-19T13:00Z`).
  - It names those present, Caccia and John Eisenhower among them (both now named and tagged).
  - It gives the subjects in order, and says "The meeting ended with brief comments on the situation in the Congo".
  - "Made public" is now FRUS 1958–60, II (1991).
  - "Home" in Names is now "Douglas-Home", as in the parts. The tag `ok:fields-place` is added, since Berlin is a subject, not the place.
  - A new `follows` puts the Congo part after the United Nations part, on doc. 174's words.
- `cal.1960-09-19.congo-lumumba-2` (Tweedy's cable): rewritten from FRUS 1964–68, XXIII, doc. 24 and Church, p. 23.
  - The record reads "Eyes only COS from Tweedy", so the line now says chief of station, not "station officer".
  - Church, p. 23 gives the cable as Bissell's and Tweedy's, so Bissell is named and tagged (`name:bissell-richard-m-jr`).
  - The PROP channel is in the line, as doc. 24 ¶3 has it.
  - Devlin's memoir was cited with no page, so it now stands behind "To check:" (R30).
  - "Made public", the Church report of Nov. 20, 1975, is right: p. 23 quotes the cable.
- The old `cal.1960-09-19.congo`, now the crocodile remark alone: the reader's settling sentence cited Church, p. 23 for the cable, a claim no longer in the line. Church has no word of the crocodile remark. The sentence now names the records: XIV, doc. 221 gives the conversation alone; the cable is FRUS 1964–68, XXIII, doc. 24, an act of its own. "Made public: FRUS 1958–60, XIV (1992)" is right.

## The register rows

- `mamie-eisenhower` (Mamie Eisenhower): right. No other source holds her.
- `mrs-walter-p-mcconaughy` (Mrs. Walter P. McConaughy): corrected to `mrs-walter-p-mcconaughy-jr` (Mrs. Walter P. McConaughy Jr.). Her husband is Walter P. McConaughy, Jr. (Part III, `mcconaughy-walter-p-jr`). The register does not allow a comma in a name, so the row writes Jr. without one, as `norman-armour-jr` does. FRUS (XVIII, docs. 319, 331) gives her no forename. The two `tag` ops now carry the new key.
- Both rows now carry `polity: us`.
- A `names` op tags Mamie Eisenhower on `cal.1960-10-31.elections-1960`, whose line names her (`./bib check` warned of it).
- On `cal.1960-09-19.korea`, doc. 331 says the call "has been arranged for Monday, September 19th". The Check "whether it took place" rightly stays.

## The joins

Each was checked against `sources/frus-names/` (the roles of each key in each volume):

- Selwyn Lloyd, three keys (Minister of State from Oct. 1951, Minister of Supply from Oct. 1954, Defence 1955, Foreign Secretary from Dec. 1955): one man. Right.
- Ormsby Gore, two keys (Minister of State for Foreign Affairs in 1958–60; Ambassador to the United States from Oct. 1961): one man. Right.
- Pella, three keys (Foreign Minister until June 1958 and Feb. 1959–Feb. 1960; Budget Minister in 1951): one man. Right.
- Smirnov: right, but its `why` was wrong. `smirnov-andrei-a` is not a FRUS key. It is his Part III entry (kja III.J: Soviet Ambassador to West Germany, 1956–66). The FRUS key `smirnov-andrei-andreevich` already holds both list forms, "Smirnov, Andrei A." and "Smirnov, Andrei Andreevich". The `why` now says so.
- Huydecoper (First Secretary in Washington in 1958–60; Counselor until Aug. 1962): one man. Right.
- Rae (Minister of the Canadian Embassy in 1959–60 under both keys): one man; "S. E." is a misprint. Right.
- Leitão da Cunha (Ambassador to Cuba in 1958–60; Foreign Minister of Brazil from 1964): one man. Right.

## Naim

The reader was right. FRUS's lists show two men under the one key `naim-mohammad-aziz`:

- "Naim, Prince Mohammed": Foreign Minister of Afghanistan (1955–57, VIII), then Deputy Prime Minister and Foreign Minister until March 1963 (1958–60, XV; 1961–63, XIX). He is the man of `naim-sardar-mohammad` ("Naim, Sardar Mohammad", Ambassador to the United States until May 1953, 1952–54, XI). Sardar is the title, prince. The calendar's entries of 1960 already tag `naim-sardar-mohammad`, so they name the right man.
- "Naim, Mohammad Aziz": Deputy Director of the Legal and Treaties Department of the Afghan Foreign Ministry, 1974–78 (1969–76, E-8). He is another, later man.

The rule in `tools/lives/frus_names.py` (`join`, `alike`) joined them. "Prince" drops out as a title, and "Mohammed" fits "Mohammad Aziz". A join in `sources/frus-joins.yaml` cannot part them, because the two forms already share one key in `persons.json`. How to part them:

1. In `frus_names.py`, keep "Naim, Prince Mohammed" from joining "Naim, Mohammad Aziz". This needs a short list of listed forms never joined, or a rule that a description naming 1974–78 posts cannot join one ending in 1963.
2. Rerun `python3 tools/lives/frus_names.py --all`. "Naim, Prince Mohammed" then gets its own key, `naim-prince-mohammed` or `naim-mohammed`. `naim-mohammad-aziz` keeps only 1969–76, E-8.
3. Add to `sources/frus-joins.yaml`: `keys: [naim-sardar-mohammad, naim-mohammed]`, `name: Naim, Mohammad`, why: Ambassador to the United States until May 1953 (1952–54, XI); Foreign Minister, then Deputy Prime Minister and Foreign Minister, until Mar. 1963 (1955–57, VIII; 1958–60, XV; 1961–63, XIX).

I did not do this. It is a change to code and to `persons.json`, which this brief does not allow.

## Commands for the session

- None to combine. Each pair the notes named is one entry in the tree now, or was never two.
- `./bib resolve cal.1960-09-19.congo-lumumba-2 --take keep`, if the merge flags it against `cal.1960-09-19.congo` or `cal.1960-09-19.congo-lumumba`. The first is the crocodile remark and the second is WI/ROGUE's meeting: three different acts.
- `./bib resolve cal.1960-09-19.united-nations-4 --take keep`, if it is flagged against `cal.1960-09-19.united-nations`. That entry is its part.
- The reader's `./bib resolve cal.1960-08-25.congo-lumumba-2 --take keep` is not needed. Ednotes-4's `cal.1960-08-25.congo-lumumba` was struck at its audit as a duplicate of `cal.1960-08-24.congo-lumumba` and is not in the tree. `./bib conflicts` shows none.
- The reader's resolve of `united-nations-4` "against `united-nations-2` and `-3`": those two are not in the tree. Patches 09-6 and 09-7, still open, add them: Wadsworth's report on the Assembly hall, and the Department's evening telegram on admissions to the UN. Both are different acts from the talk, so the same `--take keep` applies if the merge flags them.
- After the merge, drop the rows `mrs-eisenhower` and `mrs-mcconaughy` from `sources/people.yaml` once no entry tags them.
- Two open patches touch the Sept. 19 talk:
  - 09-6 (`inbox/2026-12-03-frus-1960-09-6.yaml`) puts II, doc. 174 on `cal.1960-09-19.united-nations` as `primary`, `add-words` and `names`, and an edit (base `6f794280`, the base this patch's edit of that entry also uses) setting 9 a.m. Once this patch merges, that entry is a part. The hour and those present belong on the parent, which now has them. Whichever patch merges second gets a conflict on that entry. Keep the part's own matter (the Assembly, China, the plants) and leave the hour on the parent.
  - 09-7 (`inbox/2026-12-03-frus-1960-09-7.yaml`) adds `cal.1960-09-19.soviet-union-un-3` (the 9:45 a.m. conference on the Assembly speech) with `follows: [cal.1960-09-19.united-nations]`. Once that entry is a part, the link should name the parent: `cal.1960-09-19.united-nations-4`.
