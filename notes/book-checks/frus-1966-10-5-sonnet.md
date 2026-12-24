# Book check: frus-1966-10-5 (FRUS documents of Oct. 18-22, 1966), Sonnet reader, Dec. 23, 2026

## Copy and pages read

Text of the documents with their footnotes, `/tmp/claude-0/s/530152238032/scratchpad/readers/texts/1966-10-5.txt` (no page offset; cited by volume, document and footnote). All 28 documents of `notes/frus-reading/1966-10-5.tsv` read whole, footnotes included, and each printed again beside its lines before handing in: IV 276, 278, 279; IX 125, 126, 330, 331, 332, 333; XIII 212, 213; XV 183; XVI 242; XXI 80; XXII 178; XXIV 367, 544, 545; XXV 381, 382; XXVII 19, 196; XXVIII 262, 263, 264, 265, 266; XXIX pt. 1 93. No document is left.

## Cites held up (C29)

None: no list cited any of these documents before this run.

## People rows added

`sources/people.yaml`: c-f-adermann, c-f-barnes, denham-henty, a-s-hulme, peter-j-lawler, narciso-ramos, kristianson, reuter, bahman-khan, bounphone, bond, gershon-b-o-collyer, westerman, dinh-trinh-chinh.

Also changed: a card `w.brandt-my-life-in-politics` (works/b.yaml; FRUS XV, doc. 183 n.2 cites pp. 159-161). The patch takes the tag name:bond-julian off cal.1966-10-25.laos (General Bond at Udorn, not Julian Bond) and puts name:bond on it. The Lao General La in cal.1966-10-21.laos and laos-4 is left untagged (ok:name-untagged): the register's one row "La" is a Vietnamese police officer.

The patch check's warnings are pairs of different entries of one day and thread ("a duplicate of", "one event?"); each pair was compared and is kept (`./bib resolve ID --take keep`).

## Passed over

How the list was made: each document and footnote set beside its lines; what no line tells is below.

| page | date | unit | ground |
|---|---|---|---|
| all 28, source notes | Oct. 1966 | classification, distribution, repetition and passing of the telegrams and memoranda | private routine (C10) |
| IX, doc. 125 (n.1); doc. 330 (n.1); doc. 333 (n.1) | Oct. 19 and 21, 1966 | drafting, clearance and approval of the telegrams, where not named in the cite | private routine (C10) |
| XXI, doc. 80 (n.1) | Oct. 21, 1966 | Moore drafts the memorandum, Davies initials it (named in the cite) | private routine (C10) |
| IV, doc. 279 (n.1) | Nov. 7, 1966 | the memorandum approved in U (named in the cite) | private routine (C10) |
| XXVII, doc. 196 (n.1) | Nov. 21, 1966 | the memorandum approved by S (named in the cite) | private routine (C10) |
| XXVII, doc. 19 (n.1) | Nov. 23, 1966 | Jorden approves the memorandum (named in the cite) | private routine (C10) |
| XXII, doc. 178 (n.1) | Oct. 27, 1966 | Meyer's letter received (named in the cite) | private routine (C10) |
| XXV, doc. 382 (n.1) | Oct. 6, 1966 | Laingen and Coon draft; clearances (named in the cite) | private routine (C10) |

## Leads (C32)

### Records not read
- Behind "To check:" in the patch and in `inbox/witnesses/2026-12-23-frus-1966-10-5-sonnet.yaml` (Central Files telegrams and airgrams, SNIE 40/50-66, the Kissinger-Davidson paper, Kent's covering memorandum).
- Willy Brandt, *My Life in Politics*, 159-161: the Abrasimov meetings (cal.1966-10-12.west-germany).
- Sullivan's answer to State 6070 on the barrier (cal.1966-10-21.vietnam-barrier).
- McCloy's report, telegram 4832 from Bonn (cal.1966-10-20.europe-and-the-alliance).

### Names and identifications
- "General Tri", Minister of Information and Chieu Hoi, taken as Nguyễn Bảo Trị (cal.1966-10-19.vietnam-saigon).
- General Bond at Udorn, Kristianson and Reuter: given names.
- A register row for the Lao General La.
- The Romanian ambassador in Rome and the Italian official of Oct. 20 (cal.1966-10-20.vietnam-diplomacy).

## Merger, before the merge (Dec. 23, 2026)

- Johnson's message to Wilson of Oct. 18 is one unit with cal.1966-10-18.africa-rhodesia (frus-1966-10-1): its words, cite, names and thread go there; cal.1966-10-18.africa-rhodesia-2 is now the Vorster half, `part_of` it. After the merge: take out that entry's "Check: what the answer says." (`edit` with base, `settles`).
- Long lines split: cal.1966-10-20.africa-rhodesia-2, cal.1966-10-19.foreign-aid-2, cal.1966-10-19.trade-2, cal.1966-10-21.vietnam-barrier-3, cal.1966-10-20.west-germany-3, cal.1966-10-21.vietnam-asian-trip-5, cal.1966-10-21.pakistan-3.
- For the merger of frus-1966-11-3: its cal.1966-10-17.nigeria-2 is the same talk as this run's cal.1966-10-17.nigeria.

### Names and identifications
- "Bounphone" (XXVIII, docs. 262, 266) and "Bounpone" (doc. 264): whether Boupone Makthepharak of the register (cal.1966-10-21.laos).
- "Roberts", NATO Deputy Secretary General (XIII, doc. 213), and "Waters" of AID (IX, doc. 125): tagged with the plain keys `roberts`, `waters`; given names not read in the lines' sources except Herbert J. Waters in the clearance line of IX, doc. 125.
