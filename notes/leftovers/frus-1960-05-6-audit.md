# FRUS, May 18–23, 1960, list 6: the audit

Audited by Opus, Dec. 3, 2026, against the brief `notes/briefs/frus-1960-05-6-audit.md`. The patch is `inbox/2026-12-02-frus-1960-05-6.yaml`. It passes `./bib patch-check` with 0 errors.

## The counts

- The reader's patch had 71 ops: 2 place-keys (Lajes, Nicaro), 66 adds, 1 `primary`, 1 `add-words` and 1 `follows`. All 71 were checked against their pages.
- Struck: 2 adds, both events already in the tree. The North Atlantic Council session of May 19 (`cal.1960-05-19.europe-and-the-alliance-2`) and the Working Group on Germany of May 19 (`cal.1960-05-19.berlin-and-vienna-2`) became ops on the tree's entries for the same meetings. Their ledger claims were released.
- Changed: 61 of the 64 adds kept. 57 had the line itself rewritten or corrected; 4 had other fields corrected. 3 stand as the reader wrote them.
- Added: 83 new entries, each claimed in the ledger, and 15 new ops on entries in the tree: 4 `edit`, 4 `add-words`, 3 `names`, 1 `tag`, 1 `follows` removal and 2 `check`.
- The patch now holds 167 ops: 2 place-keys, 147 adds and 18 other ops.

## What was read

- The 27 documents of `notes/frus-reading/1960-05-6.tsv`, with their source notes and footnotes, again in full.
- The Public Papers, 1960–61, items 156 to 162: Orly, Lisbon and Andrews.
- The Department of State Bulletin, vol. 42: p. 556 (Apr. 11, the stop at Lisbon announced Mar. 17), p. 789 (May 16, the dates set Apr. 26), pp. 855–58 (May 30, Dillon at Rutgers, May 12) and pp. 906–07 (June 6, the farewell visit to de Gaulle and the Council's communiqué).
- Hansard, House of Commons, May 20, 1960, vol. 623, cc. 1641–52.
- The calendar's entries for every day the patch touches; the ledger; patch 8, which is open. Patch 7 has been merged since the brief was written, so its entries were checked as tree entries.

## Main corrections

- Lines were brought to about 100 words each. Document forms and telegram numbers came out of the lines and went into the notes. Asides and color were cut.
- The farewell call. The Bulletin (June 6, 1960, p. 906) prints the White House text of May 18: the visit to de Gaulle was held "this evening rather than tomorrow morning". The tree's May 18 entry from FRUS doc. 173 is that call. The tree's May 19 entry for the planned morning call (`cal.1960-05-19.soviet-union-u2-4`) is corrected by a `kind: correct` edit that says it was set for the morning of May 19 and held instead the evening of May 18. The departure from Paris (`cal.1960-05-19.soviet-union-u2-5`) gets its hour, 7:45 a.m. from Orly, and loses its `follows` on the planned call.
- The Council session: it ran from 11 a.m. to 12:35 p.m. The Check on the tree's entry is reworded rather than dropped, because the record of the day says only that the three ministers reported, not who spoke on what.
- The Working Group: it met at the Quai d'Orsay at 11 a.m. The Check that asked for a record of the day is answered by doc. 191.
- Lisbon: the arrival was at 9:58 a.m. and the departure at 9:40 a.m. (Public Papers). The reader's hour for the Salazar talk, 6:15 p.m., is not in the record, so the line keeps it with a Check.
- Farley was State's adviser on atomic energy (S/AE), not the AEC's.
- Name tags were fixed: B. K. Nehru is `nehru-braj-kumar`; Ohno is `ono-bamboka`. Tags were added for Thomaz, Elbrick, Gaitskell, Kiyose, Sneider and Wollam, among others.
- Turkey: "İnönü" is spelled with its diacritic.
- Cuba: the trip of May 16–18 became a parent entry, with the parts of May 16 under it. The parts of May 17 and 18 stand alone and link back, since a part must share its parent's day. A dead link to `cal.1960-05-17.cuba` was removed.

## Duplicates

- The tree has no other duplicates of the patch's adds. Patch 8 has none either (it holds Fulbright in Cairo May 12–15, the C-47 of May 20 and the Hare–Van Roijen talk of May 26).
- Patch 7, now merged, adds nothing that this patch repeats. Its Japan entries of May 23–25 (doc. 159, the call of May 24, Asanuma) and its Dominican entry of May 25 (Hill–Clark) are other events. Its Moa entry of May 24 (`cal.1960-05-24.cuba-10`, Freeport Sulphur to reopen) is another event too, and this patch's Moa closing links to it.
- `./bib patch-check` flags 102 possible duplicates. All of them are other events on the same day and thread, so the merge should settle each with `--take keep`. None is a true duplicate.
- The `follows` on `cal.1960-05-23.japan-and-korea-far-east` now points to the parent meeting, `cal.1960-05-23.japan-and-korea-treaty-2`, rather than one of its parts. The meeting ran from 10:47 to 11:57 a.m.; Herter's cable went at 5:02 p.m. "after talking that morning". Patch 7 is merged, so this op needs no other patch first.

## New entries

- From the documents: the British, French, Australian and UN démarches on Laos; Guinea's currency reform, Diallo's letter, the investment law, the IMF official, and Eisenhower's request to Dillon; the Indonesian items around the Doorman cruise; the Vietnam calls by Douglas, Gates and Parsons. From doc. 191: the GDR blacklist, the Commonwealth Conference talks, and the British and French briefings. From doc. 196: Palmer's report, the travel orders, Norstad's units, and Lay's request.
- The Lisbon visit, from the plan of February to Andrews on May 20; Dillon at Rutgers, May 12; the Outer Seven at Lisbon.
- Fulbright in Israel, Nasser's speech, the IDA calls and the committee vote; the trade paper, from Anderson's request to CFEP 595/3; the Dominican Peace Committee steps and Goodpaster's call.
- McCone's and Farley's atomic talks in Paris, and Alphand's earlier word on the cut-off.
- From Hansard: Khrushchev's call on Macmillan and Lloyd on May 18; Macmillan with de Gaulle and with Debré on May 19; Hammarskjöld's statement of May 19. Also from FRUS doc. 288: the Soviet Ambassador's call on Macmillan.
- Turkey: Warren's message, Menderes's return from Izmir, and the two student deaths.
- Japan: the Tsutsumi meetings, the Treaty Committee not meeting on May 21, the extension vote set for May 23, the demands for an election, Ikeda's turn, the calls for Kishi to go, and the demonstrations.
- Cuba: each stop of Bonsal's trip; the visits called off; the Isle of Pines and Pinar del Río visits; Mrs. Díaz's visa; May Day at Santiago; Moa and Bethlehem Steel closed; the press of Holguín and Havana.
- India: Nehru with Brand; the request for $100 million from Britain; his trip to Europe set for early June.

## What waits, and on what

- The two letters of May 18 and 19 between Eisenhower and de Gaulle. Read, they may be two entries, a letter and its reply. The entry keeps a Check until then.
- *American Foreign Policy: Current Documents, 1960*, 432: the Council's communiqué. The Bulletin's text was used, so the work stays under "To check".
- The Poltos reports on the Council (2306, 2307 and 2319) and Secto 48 on the Working Group: not printed.
- Telegrams 3630 and 3786 from Tokyo; telegram 2873; despatch 476; Cuomo's memorandum on the Kennedy–Cromer talk; the JCS list (JCS 1907/267); and the 7 lines of doc. 196 not declassified.
- The days of the many items dated "By" a report: each carries "Check: the day".
- Whether Fulbright went to Paris at all. The tree's May 16 entry says he did, but FRUS XIII, doc. 146, has him in Israel May 16–18. A `check` op on the tree's entry says so.
- When Macmillan left Paris. The tree has him leaving the morning of May 19, but he told the Commons his last talk was with de Gaulle "yesterday afternoon". A `check` op on the tree's entry says so.
- Eisenhower's account to Salazar of the Soviet Ambassador's call on de Gaulle adds to the tree's entry `cal.1960-05-09.soviet-union-u2`. It was not added.

## Disregarded under R0

- An earlier plan in this audit treated the travel-orders action of doc. 196 and the IDA telephone call of doc. 146 as leads with no date. Under R0, R15a and R50 they are entries, dated by the report ("By May 23", "By May 17"), and they are entered.
- Nothing in the brief narrowed what is an entry. Events of 1958–59 named in the documents (the burning of Levisa, the visit to Spain decided in 1959, the Perrin talk, McCone's talk with Eisenhower "a year and a half ago") are outside the calendar's span (R1) and were left out under R18. Alphand's word on the cut-off ("a few months ago") is entered, with a Check that it may fall before the span.
