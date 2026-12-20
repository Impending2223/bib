# Audit: 2026-12-17-swa-petitions-2 (A/AC.73/3, pp. 170-179, 188-248; S/PV.857-861)

Auditor, Dec. 18, 2026 (Opus). Reader's book check: `notes/book-checks/un-ac-73-3-petitions-2.md`. Patch mended in place: `inbox/2026-12-17-swa-petitions-2.yaml`.

## The copies

documents.un.org by symbol: A/AC.73/3 (249 PDF pages, PDF = printed + 1) and S/PV.857, 858, 859, 860, 861, fetched into the scratchpad and deleted after. All five Council records carry an OCR text layer (the 861st's too: the book check calls it a scan with none). Offsets, from the printed numbers on every page: 857, 858 and 861, printed = PDF - 2; 859 and 860, printed = PDF - 1. The book check gives - 2 for the 860th; its cites follow - 1, so only the statement was wrong. S/PV.862 came down with the others and was deleted unread (not in the reader's pages: see below).

Pages opened as images: A/AC.73/3 printed 238 (the Viljoen heading, "D.T. du P."), 174 (lower half); the head of p. 1 of S/PV.858, 859, 860 and 861 (the hours). Text layer, English column: S/PV.857-861 throughout, each speech the patch enters read for its line; A/AC.73/3 236-239. Mechanical date scan only: A/AC.73/3 170-179 (Jansen and Rossouw rows), 204-219 and 240-248.

Tokens: about 200,000 (estimated; no counter is available to the auditor).

## Ops checked

40 ops of the reader's patch: 36 add, 2 edit, 1 follows, 1 check. Every add checked against its page; tags, places and threads on every add (not one in five), since two faults turned up at once (C12 tags, C14 time). The mended patch has 58 ops: 53 add, 3 edit, 1 follows, 1 check (the third edit is the audit's, on `cal.1960-03-16.testing`, base b83f519b, kind expand: an add the audit wrote for the Mar. 16 plan was withdrawn and its words folded into the tree's entry; an add-words could not carry them, since its item must be a works card).

`./bib dupes` on the patch: the pairs ranked high are the patch's own sittings and parts (distinct acts), and tree entries sharing only a name (Eisenhower, Herter, Khrushchev) on other matters. After the audit's adds, patch-check flagged `cal.1960-03-16.testing` against the audit's new plan entry: the same act, so the new entry was struck and its words added there by an edit (ledger claim released). The other flags are distinct acts: `cal.1960-05-15.soviet-union` and its parts give no word of de Gaulle on satellites; `cal.1960-05-20.europe-and-the-alliance-britain-2` is Eisenhower's letter, not the Commons; `cal.1960-05-19.soviet-union-u2-3` is Khrushchev leaving Paris. For the merger: the flags between `cal.1960-06-09.africa-5`, `-6`, `-7`, between `cal.1960-08-04.africa` and `-2`, `cal.1960-06-07.africa` and `-2`, `cal.1960-06-08.africa-2` and `-3`, `cal.1960-05-11.africa-2` and `-3`, and among the sittings and their parts are distinct acts: `--take keep`.

## Faults, by kind

**C14, the time (5).** Every sitting's hour is printed on its p. 1 ("Held in New York, on ..., at ..."). The 858th's `time` was inferred from the 857th's adjournment, the 859th's likewise with the claim that its hour is not in the copy, and the 860th and 861st were left without `time` and given a Check. Set from the record: 858th and 859th 3 p.m. (19:00Z), 860th 10.30 a.m. (14:30Z), 861st 3.45 p.m. (19:45Z); the Checks on the opening hours dropped (they were the reader's own adds, not tree Checks). The 859th's "It is only 5 p.m." (Lodge, para. 68, p. 14) was missing from the note: added.

**C14, the day's order (4).** `cal.1960-05-23.soviet-union-u2-3` (Gromyko) followed Lodge's agenda remarks; the President's opening statement (paras. 10-17) comes between: now follows the new `-5`. The 858th, 859th and 860th carried no `follows` though each record shows the last adjournment: added (858th after the parent `cal.1960-05-23.soviet-union`, as patch-check asks for a part's sitting; 859th after the 858th; 860th after the 859th).

**C14, a figure in the record's terms (1).** `cal.1960-05-24.soviet-union-u2-8`: "some two and a half weeks"; Berard says "eighteen days" (para. 6). Corrected.

**C25, a line the page does not support (4).**
- `cal.1960-05-25.soviet-union-u2-2`: "Slim cites French violations of Tunisian airspace". Slim names no country (para. 8: "an army which is engaged in a war in our immediate vicinity"; para. 28: "I did not mention France"). Rewritten.
- The edit of `cal.1960-05-26.soviet-union-u2-6`: "the vote by roll call". The record: "A vote was taken by show of hands" (S/PV.860, para. 87). Corrected, with the record's "failed to obtain the affirmative votes of seven members"; its stray "Names: Slim" (the line names no one) struck.
- `cal.1960-05-11.africa-2`: the cite to 239 was glossed as the cable of May 12; 238-39 is where the June 8 letter quotes Kutako's letter. Corrected.
- `cal.1960-05-12.africa`: "The Kutako letter reached Scott as the cable of May 12". 239 says Kutako sent Scott a copy of his cable. Corrected in the line and note.

**C7, the sitting and its parts (3).**
- The parent `cal.1960-05-23.soviet-union`: the edit set only `n`; the line did not name the 857th's items. Rewritten (kind `correct`): the thanks to Amadeo and his reply, the agenda, the President's opening, Gromyko with S/4321, Lodge's reply, the adjournment. Its "the ambassador's residence" corrected to his office (S/PV.860, para. 85: "hung in his office behind his desk").
- `cal.1960-05-26.soviet-union-u2-9` (Lodge) carried Gromyko's question, Lodge's answer and Michalowski's remark (paras. 84-86). Moved into the 860th's line.
- `cal.1960-05-25.soviet-union-u2-2` (Slim) carried the Berard-Slim exchange (paras. 24-31). Moved into the 859th's line.

**C8, the record's substance (11).** Lines that gave a vote or a "speaks for" and not what was argued: `cal.1960-05-24.soviet-union-u2-11` (Chang), `-13` (Ortona), `cal.1960-05-25.soviet-union-u2-3` (Correa), `cal.1960-05-26.soviet-union-u2-10` (Slim), `-12` to `-18` (Slim, Correa, Amadeo, Corea, Lodge, Dixon, Ortona). Each rewritten from its paragraphs.

**C17, the entry's own act from its cite (6).** Added to `c`: Kutako's health and journey (May 11); the Union's claim to sovereign jurisdiction (June 7); the transmitted copy of the June 8 letter (Aug. 4); Norway's and Pakistan's protests (Gromyko, 857th); the restricted-meeting proviso kept from the American public (Gromyko, 860th); Eisenhower's statement of May 25 (Gromyko, 861st).

**C12, tags (4).** Khrushchev on `cal.1960-05-23.soviet-union-u2-2`; Eisenhower and Macmillan on `cal.1960-05-24.soviet-union-u2-13`; Hammarskjöld on the Secretary-General's letters and cable (May 12, June 9, Aug. 4); Chang. For Chang the audit added a people row and took it out again: patch-check finds "C. M. Chang" a form of `chang-chun-ming` (FRUS's "Chang, Chun-Ming"), and nothing read shows they are one man. Left untagged, with "Check: the name" on `cal.1960-05-24.soviet-union-u2-11` and `cal.1960-05-24.taiwan`.

**C19, the order of the note (2).** "To check:" after "Names:" on `cal.1960-05-12.africa` and `cal.1960-06-09.africa-5`. Moved.

**C22, the pinpoint (4).** S/PV.861: Correa 3-4 (is 3-5), Amadeo 5-6 (5-8), Corea 8-10 (8-11), Ortona 13-15 (13-16). Corrected. Also the book check's offset for the 860th (above).

**C14/C16, a Check the record answers (1).** `cal.1960-06-07.africa`: the letter of June 7 says the Administrator letter is already written; that letter's copy is dated June 8 (238). The reader linked them without remark: Check added.

**C31, a passed-over row on no ground (1).** "857-861 | procedure | ... cited in the entries named": the agenda's adoption, the thanks and the arrangements of meetings are items of the sittings. They are now named in the sittings' lines (C7).

**C1/C5, acts on the pages read that the patch lacked (17 entries, 1 edit).** The audit enters them:
- A/AC.73/3: Kutako's long journey, by May 11 (`cal.1960-05-11.africa-3`, 238-39); the Hall report's charge against the petitioners, by June 7 (`cal.1960-06-07.africa-2`, 236, 239, 237); Scott's letter of June 8 to Kutako (`cal.1960-06-08.africa-3`, 239: "my letter of yesterday's date"); the Secretary-General's planned visit to South Africa, by June 9 (`cal.1960-06-09.africa-7`, 239).
- S/PV.857: Corea's opening statement as President, paras. 10-17 (`cal.1960-05-23.soviet-union-u2-5`, a part).
- S/PV.861: the four-Power letter of May 23, S/4323 (`cal.1960-05-23.soviet-union-u2-6`, 1, 2, 5).
- S/PV.858: Macmillan to the Commons, May 20 (`cal.1960-05-20.britain`, 24, 8); Gaitskell's answer (`cal.1960-05-20.britain-2`, 8); the Italian Foreign Minister to the Chamber's commission, May 19 (`cal.1960-05-19.italy`, 28); de Gaulle on Soviet satellites at Paris, May 15-17 (`cal.1960-05-15.soviet-union-u2-7`, 4); Tsiang away on a special mission, by May 24 (`cal.1960-05-24.taiwan`, 12); Transit I-B and the Soviet space ship in orbit, by May 24 (`cal.1960-05-24.space-5`, `-6`, 25); the five-Power plan of Mar. 16, its five Powers and surprise-attack measures, by an edit of `cal.1960-03-16.testing` (7).
- S/PV.859: the Nehru-Nasser communiqué of May 20 (`cal.1960-05-20.south-asia`, 11-12; with S/PV.858, 27); Tunisia's air space, by May 25 (`cal.1960-05-25.africa-algeria-morocco`, 2, 4; Berard's denial as a Check).
- S/PV.860: the *Pravda* and *Izvestia* campaign of March-April (`cal.1960-03.soviet-union-u2`, 14); the latest listening devices, by May 26 (`cal.1960-05-26.soviet-union-u2-20`, 14).
Already in the tree, found there before writing, and cited by this note only: the Afghan protest (`cal.1960-05-18.soviet-union-u2`), Pakistan's and Norway's notes, the Midas launch (`cal.1960-05-24.space`), Tiros I (`cal.1960-04-01.space`), the Ten-Nation talks of June 7 (`cal.1960-06-07.testing-2`), Eisenhower's address of May 25.

Counts by kind: C14 10; C25 4; C7 3; C8 11; C17 6; C12 4; C19 2; C22 4; C16 1; C31 1; C1/C5 18 (17 entries, 1 edit). Total 64.

## The reader's rows

- "Cites held up": the A/AC.73/3 rows stand. Petition 21 is not "in the tree": `cal.1960-09-09.africa-5` is in the audited patch `inbox/2026-12-17-swa-petitions-1.yaml`, not yet merged. It is already entered (petitions-1).
- "Passed over": the rows on pp. 170-179, 188-200, 204-219 and 240-246 hold on C3 (1959 and earlier); a date scan of 204-219 and 240-248 finds no 1960 date but "May of this year" in a petition of Oct. 26, 1959. The p. 177 telephone year is "195?" on any reading, so before the span; its present-tense remainder is `cal.1960-05-16.africa-7`.
- The reader's statement that petitions 16, 17, 20 and 21 were "disregarded under C1": the assignment's list narrows nothing; the four are entered (three in the tree, one in petitions-1's patch).

## Pages for the next batch

- S/PV.862 (May 27, the adoption of S/4328 and the votes on S/4326): documents.un.org has it (fetched by the audit and deleted unread; outside the reader's pages). The Check on `cal.1960-05-27.soviet-union-u2` waits for it.
- A/AC.73/3 pp. 180-187, 201-203, 220-235: not assigned to this batch. Pp. 204-219: read by date scan only.
- A/AC.73/SR.132, 133, 155: no copy (the reader's one try; the audit did not try again).
- S/4323 and S/4326 themselves, and the *Parliamentary Debates* of May 20, 1960: behind "To check:".

## Leads

The reader's seven stand, with these changes: Lead 6 (Chang) now reads: the register's `chang-chun-ming` (FRUS) may be the same man; where to look, the Council's list of representatives or the Yearbook of the United Nations, 1960. New: the Italian Foreign Minister's name (`cal.1960-05-19.italy`); the place of the Nehru-Nasser communiqué (`cal.1960-05-20.south-asia`).

## Facts from memory

None.
