# Audit of patch 2026-12-03-frus-1960-ednotes-1 (FRUS 1958–60 editorial notes, Jan. 5–Mar. 11, 1960)

Opus audit of the Sonnet reader's patch. All 37 editorial notes were read again whole, with every op checked against its page. Also read: the Department of State Bulletin, Mar. 21, 1960, 440–44 (the Development Assistance Group invitations, the Indus statements, the Tibet letters) and Apr. 4, 1960, 529–31 (Dillon on the International Development Association); 11 U.S.T. 99 and 186 in the Library of Congress scan (the Polish and Peruvian agreements); the Public Papers, 1960–61, 360–64 (the news conference of Apr. 27). The patch was corrected in place. Patch-check: 15 errors, all [name-tag] for the eight keys listed under "Keys with no name entry", and 95 warnings. Of these, 47 are duplicate flags and 48 are "one event?" flags for the same thread on the same day. Every flagged tree entry was read; each is a distinct act (`--take keep` for all 47). The edit bases (b3abb780, ee49576a) are current.

## Counts

Before the audit: 88 adds and 33 other ops. After: 94 adds and 56 other ops (25 primary, 12 add-words, 10 names, 5 check, 2 edit, 1 to-check, 1 follows). Three adds were struck and their ledger claims dropped. Nine adds were new, claimed under the patch's file name. All 85 adds that remain from the reader were changed in some way. For many, the change is only to the note's form (a period, a quotation mark, or a "Made public" struck). The larger changes are listed below.

## Struck

- `cal.1960-02-29.latin-america-trip-4` (the seven unprinted subjects of the Chile talks). The memoranda are not dated by day, and the subjects belong to the talks already entered. They now go in an add-words on `cal.1960-02-29.latin-america-trip`, with the visit's company.
- `cal.1960-04-26.europe-and-the-alliance-4` (the claims talks resume at Washington). This is the tree's `cal.1960-04-26.trade-2`. It now takes a primary from X, pt. 2, doc. 95, and the Apr. 27 entry points back to it.
- `cal.1960-04-21.africa-algeria-morocco-2` (the African Chiefs of Mission with Dillon). This is the same meeting as the tree's `cal.1960-04-21.africa-algeria-morocco`: Padmore for nine African nations, the same memoranda file (Lot 64 D 199). The tree entry now takes: a primary from XIII, doc. 309; add-words with the memorandum's request; a names op (Dillon, Eisenhower, de Gaulle); and a Check on whom they met (doc. 309 says Dillon, VII, pt. 2, doc. 167 says Satterthwaite).

## Added

- `cal.1960-03-04.latin-america-trip`: the Embassy at Santiago's report on the visit (CH–28).
- `cal.1960-02.europe-and-the-alliance-2`: the Department agrees that the claims experts return to Warsaw, split from the Feb. 4 entry (R17).
- `cal.1960-02-15.european-community-4`: Leddy returns. The reader had this only as a clause of the parent entry.
- `cal.1960-02-29.south-asia-3`: the World Bank's Indus announcement, from the Bulletin. The Department's statement is a separate act and follows it, since the statement opens by citing the Bank's announcement.
- `cal.1960-01-25.cuba-6`: the handwritten changes to the revised statement on Cuba, apparently made by Eisenhower (VI, doc. 438), with a Check on whose hand and on the day.
- `cal.1960-03-02.laos`: the State–CIA meeting on the Lao elections, split from Parsons's report of Mar. 3 (R17).
- `cal.1960-02-29.vietnam-4`: Kent's visit to Saigon ("By Feb. 29", with a Check). The report of Feb. 29 follows it; its place is unset, since the record does not say where he wrote it.
- `cal.1960-03-11.cuba-5`: the British give the Department's Caribbean officer their Joint Intelligence Committee paper on Cuba ("By Mar. 11"), from Caccia's letter.
- `cal.1960-03-02.foreign-aid`: the U.S. invitations to the Development Assistance Group meeting, from the Bulletin (press release 95). I read this page while checking doc. 109's days.

## Changed

- The line (R8a). Rewritten from the page, at about 100 words: the Feb. 18 Cuban reply; the Mar. 10 Council parts on Iran, Khrushchev's trip and Guinea; the Mar. 2 OCB meeting on Greece; the Burden meeting; Lloyd's letter of Mar. 17. Daud and Sékou Touré are now in the lines that name them in Names. Hood is out of the Mar. 17 entry, since his note only covers the letter.
- Treaty cites. Each agreement's cite is now linked in `c` after the agreement: [11 U.S.T. 99] for the Polish wheat agreement of Feb. 11 and [11 U.S.T. 186] for the Peruvian agreement of Feb. 12. The figures and the signers come from the U.S.T. text: Adair and Lychowski; Neal and Porras Barrenechea.
- Bulletin cites. Each is now the first source on its entry, linked to the archive.org page: the Indus releases, the Tibet letters (press release 89), Dillon's IDA statement (press release 130), and the House subcommittee hearings.
- Corrections:
  - Farland "assured" the Nuncio, not "adds".
  - The Peruvian and Polish agreements, the Cyprus events, the Feb. 29 Tibet release, the Mar. 7 return, Khrushchev's visit to India, the DAG meetings, the OECD convention and the Apr. 1 communiqué were public acts, so "Made public" is struck from each. The Tibet letters of Jan. 5 and Feb. 20 now say "Made public: press release 89, Feb. 29, 1960".
  - "Chou En-lai" is now Zhou Enlai.
  - Single quotes in lines are now double quotes.
  - The Leddy–Corse parent entry is dated Feb. 3, the day the mission left.
  - The Feb. 8 Cyprus entry now carries the failure to agree, which the reader had put under Feb. 5.
  - The Mar. 3 Trujillo statement no longer has a place.
  - The Feb. 15 OAS entry now has `also: latin-america`, not united-nations.
  - The Polish claims entries now have `also: trade`.
  - The Mar. 24 Polish entry is now "By Mar. 24", with a Check on the day.
  - The forward link from the Mar. 9 letter to Apr. 13 is struck.
  - The doubled `also: economy` on Aug. 12 is struck.
  - The unsupported `follows` on the experts' departure of Feb. 26 is struck.
  - Missing periods after parentheses in the notes are added.
- The Apr. 27 news conference entry is rewritten from the transcript (Pub. Papers 363): Donovan's question, Eisenhower's question to de Gaulle about the Sept. 16, 1959 speech, the speech at Constantine, and "I endorse what you are doing". *Current Documents* goes under To check.
- Laos, Jan. 7. An edit (`kind: correct`) on the tree entry gives the finance minister's name as Leaum Rajosombat, from doc. 322, and settles the entry's Check on the two names. The edit comes before the add-words in the op order, so that the add-words adds to the corrected line. The add-words now lists only the ministers the line does not already name.
- The Jan. 26 statement on Cuba. Add-words for the release (10:31 a.m., Executive Office Building) and for the statement's three other points, and a names op for Castro.
- New add-words or primaries on tree entries: Jan. 23 testing-2 (Goodpaster to get State's paper and the British proposals of Jan. 18); Feb. 8 testing (the later draft that Eisenhower initialed); Feb. 18 defense (Eisenhower, Kistiakowsky and Dulles, Twining); Mar. 11 DAG (the countries represented; a Check that the days differ in three sources; the Bulletin's p. 577 under To check); July 5 DAG (the Netherlands joins; forms of credit); Mar. 31 NATO (the delegation; a Check that doc. 252 puts Gates's MRBM statement at the morning session of Apr. 1).
- Names and tags (ruling 130, Dec. 3, 2026). Every person a line names, or whose act it records, now has a `name:` tag and appears in the entry's "Names:" line, whether or not he has a name entry yet. Restored: the Dalai Lama, Kotlicki, Corse, Spengler, Czyzak, Zanini, Donovan, Vergara Donoso and the three Lao ministers. Also tagged: Foot (the Governor of Cyprus, Feb. 8); Eisenhower, as the President, on Jan. 25 (the draft statement), on the Feb. 18 Panama part and on the Mar. 10 synopsis; Braddock and Roa on the delivery of the note, Feb. 10; Trujillo on the two Dominican tree entries that have new words about him. "'easy money'" on Aug. 12 now takes double quotes.

## Keys with no name entry, for the register

Patch-check gives 15 errors, all of the kind [name-tag]. They come from these eight keys, which no name entry, register row or FRUS list of persons holds. They will clear once the register (`sources/people.yaml`) has a row for each; this audit may not edit `sources/`. Each is given with the name in full as the record writes it.

- `dalai-lama`: "the Dalai Lama" ("His Holiness the Dalai Lama"; he signs "Dalai Lama"). FRUS 1958–60, XIX, doc. 401; Department of State Bulletin, Mar. 21, 1960, 443–44.
- `kotlicki-jan`: "Kotlicki". FRUS 1958–60, X, pt. 2, doc. 95 gives no forename; the forename in the key is the coordinator's.
- `zanini-lino`: "Papal Nuncio Lino Zanini". FRUS 1958–60, V, microfiche supp., doc. DR–11.
- `donovan-robert-j`: "Robert J. Donovan, New York Herald Tribune". Public Papers, 1960–61, 363.
- `vergara-donoso-german`: "Germán Vergar Donoso, Chilean Minister of Foreign Affairs" (so spelled in doc. CH–28; the tree's Mar. 1 entry has "Vergara Donoso").
- `leaum-rajosombat`: "Thao Leaum Rajosombat, Minister of Finance, National Economy and Agriculture". FRUS 1958–60, XVI, doc. 322.
- `souvath-sayavong`: "Chao Souvath Sayavong, Minister of Health". The same document.
- `oudong-souvannavong`: "Oudong Souvannavong, Minister of Public Works, Plan, Transportation and Communications". The same document.

The keys `corse-carl-d`, `spengler-william-f` and `czyzak-john-j` pass patch-check, because the FRUS lists of persons hold them. They need no row.

## The order of the Council parts (R25c)

- Feb. 18, the 435th meeting. Khrushchev in India (`cal.1960-02-18.south-asia-2`) and Panama (`cal.1960-02-18.latin-america-panama`) both follow `cal.1960-02-18.foreign-aid`, item 2, by the same basis as the tree's Cuba part: IV, doc. 254 puts items 3 and 4 after item 2, and VI, doc. 456 has Herter presiding after Eisenhower left. The order among the three briefing parts (Cuba, India, Panama) is not shown.
- Mar. 10, the 436th meeting. Dulles opens his briefing with Iran (XII, doc. 287: "he would cover certain situations which had developed during the absence of the President"). The Khrushchev part follows Iran (XVII, doc. 244: "Mr. Dulles then reported"). The Guinea part follows Iran. A follows op puts the tree's Cuba part after Iran (VI, doc. 474: "Mr. Dulles then summarized", after other matters). The order among Cuba, Khrushchev and Guinea is not shown.
- Other `follows` added: the Ottawa stop after the departure (Feb. 3); the Department's Indus statement after the Bank's announcement; the handwritten changes after the evening text (Jan. 25); Kent's report after his visit; Caccia's call after the JIC paper (Mar. 11); the Apr. 27 Algeria answer after the Korea answer of the same news conference (Pub. Papers 360–61, 363); Aug. 12, Eisenhower with Herter, after the 455th meeting ("following a meeting of the National Security Council").

## Duplicates and other patches

- The OCB's Operations Plan for Poland of Feb. 26 is added twice: as `cal.1960-02-26.europe-and-the-alliance-2` here, and as `cal.1960-02-26.trade` in `inbox/2026-12-03-frus-1960-09-2.yaml`. Keep this patch's entry: it reads doc. 95 itself, which the other cites only under To check. The other patch was not edited, and its merger should drop that entry or fold it in with `./bib combine`.
- Ops on entries that only another open patch adds: none.
- The other duplicate flags are all distinct acts (see above).

## What waits

- To check, on the entries: the unprinted telegrams and memoranda named in each note; the Bulletin of Mar. 14, 1960, 422 (the IDA message); vol. 42, 577 (the DAG delegations and communiqué); *Current Documents*, 1960, 515–16; R.I.I.A., *Documents on International Affairs*, 1960, 475–77; *Texts of Final Communiqués*, 122.
- The Checks left open: the day of the Department's telegram 367 (Dominican Republic); Couve de Murville's Feb. 18 letter, known only from the reply; the day of the Jan. 25 meeting of Eaton's group; the days of the first DAG meeting; whom the African Chiefs of Mission met on Apr. 21; which letter Caccia handed Merchant on Mar. 11; the day of the Indus meeting (Feb. 3 or 4).
- The Bulletin of Mar. 21, 1960 also prints the U.S. note to Cuba of Feb. 29 (press release 92, pp. 440–41). This audit did not read it, and it is not one of the assigned documents.

## Disregarded under R0

Nothing in the audit brief narrowed what counts as an entry. Under R0 and R5, I entered the DAG invitations of Mar. 2, which the Bulletin page read for doc. 109 dates.
