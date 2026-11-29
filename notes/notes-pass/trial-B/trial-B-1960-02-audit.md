# Notes trial B, February 1960: the audit

Patch audited: `inbox/2026-11-29-notes-trial-B.yaml`, corrected in place. `./bib patch-check`: 0 errors; two warnings, both edits that set only `n` (the split of Feb. 22 and the fix of Feb. 28, below). Nothing merged, built or committed.

## How it was audited

Every op was read against the entry's note and the rows. The pages were then read for most of them: the Deng Xiaoping nianpu, III, 1527–1531; the Peng Zhen nianpu, IV, 3–5; the Chen Yi nianpu, 803–805; the Zhu De nianpu (new edition), III, 1762–1763; Yang Shangkun's diary, I, 478–479 and 484; FRUS 1958–60, VI, docs. 425 and 456; I, doc. 107; III, microfiche supp., doc. 239. Those pages cover 76 of the reader's 106 `add-words` and 47 of the 52 `names`. The rest (Guan, Jian, Friedman, Fursenko, Young, Morris, Meier, Branch, Ritchie, Sundquist, the Liu Shaoqi nianpu, the *Prezidium* volumes, the *Jianguo yilai* volumes, the *Mao Zedong zhuan*, Yang Jisheng, the *Waijiao* chronology, the Congressional Record, the *Times*) were held to their parentheticals in the tree; their pages were not opened.

## Ops

The reader wrote 163 ops. 148 held, 13 corrected, 2 struck. The audit added 12.

Held: the new entry's substance and its claim in the ledger; the split of the Feb. 22 note; the `time` and `time_zone` on Feb. 11 (Yang's 10:30 a.m. is Zhou's return, I, 478); the check on the Russell entry (Woods, 302); 93 `add-words`; all 52 `names`. On the pages, every Deng and Peng stop the reader added is there, on the day given, except the three Wuhan items below. Every person tagged has a name entry; the Greensboro four, Ivory and the Federation's vice-chairmen have none, so no tags were missing.

Corrected:

- The new entry `cal.1960-02-23.china-agriculture`: in the note, "Made public" now comes before "See", the order R26 sets.
- Feb. 1, `cal.1960-02-01.china-leadership-2`: "Among them:" became "The groups:". The Chen Yi nianpu, 803, lists the four groups received, and only those four.
- Feb. 2, `cal.1960-02-02.china-leadership`: "flies the same flight" became "also flies from Haikou to Zhanjiang that morning". The Deng nianpu, 1527, says nothing of whose plane he took.
- Feb. 4, `cal.1960-02-04.soviet-union`: "The Chinese observers state for general disarmament and that ..." became "The Chinese statement: for general disarmament; China bound by no agreement made without its signature." The parenthetical says "the Chinese statement".
- Feb. 5, `cal.1960-02-05.soviet-union`: "has the say on admissions" became "has the dominant say", as the parenthetical has it.
- Feb. 13, `cal.1960-02-13.cuba`: "The sugar is over three years" became "The sugar over three years." FRUS VI, doc. 456 also gives "over the next three years", so the words stand on two sources. The note's Check on the agreement's text stays.
- Feb. 15 and 16, `cal.1960-02-15.china-leadership-4`, `cal.1960-02-16.china-leadership`, `cal.1960-02-16.china-leadership-2`: the Peng Zhen nianpu, IV, 4, puts the Wuhan briefing, the factories and the bridge under "Feb. 15, 16" together. The reader's "too" placed each on one day. Each now reads "the 15th or 16th", and the factories are no longer said to be the steel works.
- Feb. 21, `cal.1960-02-21.china-leadership-3`: "the steel works and a fertilizer plant" became "the special steel works and a small fertilizer plant" (Deng nianpu, 1530; the line names two steel works).
- Feb. 26, `cal.1960-02-26.china-leadership-3`: "Marxism–Leninism" now takes the hyphen, as the line of Feb. 5 does.
- Feb. 27, `cal.1960-02-27.china-leadership`: "Nearly every day to Mar. 6" was struck. The entry runs Feb. 27–29 by the Mao nianpu; the *Zhuan*'s longer run is a reading of its own and stays in the parenthetical. "He reads the volume through, to settle the text" stays.
- Feb. 28, `cal.1960-02-28.china-leadership`: "Deng Xiaoping reports on his tour, Guangzhou to Tianjin, Feb. 14–27" became "Deng Xiaoping reports the impressions of the trip." Yang's diary (I, 484) says only "our trip" (我们此行). The trip began on Hainan in late January, and the Deng nianpu (1531) names Guangdong first. The same gloss, "(Guangzhou to Tianjin, Feb. 14–27)", stood in the note's parenthetical; the audit's `edit` (base 9d6711bd, placed first among the ops so that it meets the base) takes it out.

Struck:

- Feb. 4, `cal.1960-02-04.cuba`, "The exhibition has come from Mexico City." FRUS VI, doc. 425 is Dulles's forecast to the NSC on Jan. 21 that the exhibit "would move from Mexico City". A forecast does not show that the move happened.
- Feb. 17, the check on `cal.1960-02-17.defense`. The line never says that Symington asked the question; "Symington had made it" refers to the charge, which Kallina supports. The reader's own words now in the line say that the question was a reporter's.

Added by the audit, all from parentheticals the reader read and, where marked, from pages the audit read:

- Feb. 4, `cal.1960-02-04.soviet-union`: Kang Sheng speaks for China; nothing of the struggle in South Vietnam, and a brief word on American support for the reactionaries in Laos (Guan, 134–135, 140–141). The `names` op adds Kang Sheng. Guan's "extremely anti-Soviet" is his own judgment and stays out of the line. The reader had held back because Kang's and Trường Chinh's sentences seemed tangled; the parenthetical gives the speech to Kang.
- Feb. 4, `cal.1960-02-04.soviet-union-2`: a variant, Friedman, 51: Khrushchev calls Mao "a pair of worn out galoshes", as Lüthi quotes it, set against the line's general remark. The parenthetical already gives this reading, so no page was needed for it.
- Feb. 5, `cal.1960-02-05.china-leadership-4`: "At Yang Shangkun's lodging." (Peng nianpu, IV, 3; on the page).
- Feb. 12, `cal.1960-02-12.china-leadership-2`: "The photograph at Jijingkeng." (Yang, I, 478; on the page), and `place: canton`.
- Feb. 13, `cal.1960-02-13.sit-ins`: "It is Tallahassee CORE's first sit-in, the day after Rock Hill's." (Meier, 104).
- Feb. 22, `cal.1960-02-22.china-leadership-2`: "Deng Xiaoping is at the Shushan commune too." (Deng nianpu, 1530, which the reader cited on the next entry; on the page). The `names` op adds Deng.
- Feb. 26, `cal.1960-02-26.china-leadership`: a check on the day. The Mao nianpu is cited at Feb. 25, the Zhou nianpu at Feb. 26.
- Mar. 1, `cal.1960-03-01.china-leadership-6`: a `cite` of Dikötter, 309, for the arrest of Xi Daolong and his aides. Dikötter stood in the note of Feb. 8, and the arrest already has its own entry on Mar. 1.

## Entries the reader left unchanged

The reader rightly left most of the 58 as they were. The audit made the changes above to Feb. 4 (two entries), Feb. 13 (Tallahassee) and Feb. 26 (the day). Still missed, and in need of a page or a further reading:

- Feb. 2, `cal.1960-02-02.china-leadership-6`: the note says the report was printed with the Center's comment of Mar. 8, 1960. The tree has no entry for that comment. The reader's ground, "outside this month's list", is not one of R18's grounds.
- Feb. 7, `cal.1960-02-07.soviet-union`: Lodge at the Kremlin on Feb. 8, and the President free to travel anywhere in the Soviet Union. The tree has no Feb. 8 entry. FRUS X, pt. 1, doc. 146 must be read for whose words these are.
- Feb. 11, `cal.1960-02-11.testing`: the threshold and the British on Feb. 2–3 (FRUS III, docs. 242, 243). Not entered.
- Feb. 18, `cal.1960-02-18.indonesia`: the credit of more than $250 million that Friedman, 75 and 140, gives to the 1960 visit. Its day needs the page.
- Feb. 13, `cal.1960-02-13.sit-ins`: the Nashville count (forty against five hundred) stays a Check.

## Errors of fact

- In the reader's ops: "the same flight" (Feb. 2); the Mexico City exhibition taken from a forecast (Feb. 4); Peng Zhen at Wuhan put on single days (Feb. 15, 16); the Mar. 6 run in a Feb. 27–29 line; the tour's route and dates (Feb. 28).
- Already in the tree:
  - Feb. 28: the parenthetical's "(Guangzhou to Tianjin, Feb. 14–27)", now fixed.
  - Feb. 4, `cal.1960-02-04.cuba`: its Check says that neither FRUS document gives Feb. 4. Doc. 456's footnote 2 gives "Mikoyan visited Havana February 4–13". The audit only saw this in passing, so it goes to a reader and was not changed.

## Found on the pages the audit read, for a Sonnet reader then an Opus audit

None of these was entered, because an audit does not make the first reading of anything.

- Peng nianpu, IV, 3: Peng Zhen with Deng on Hainan and at Zhanjiang, Jan. 29 to Feb. 4. The tour entries of Feb. 1–4 do not name him.
- Peng nianpu, IV, 4: Feb. 28, afternoon. Peng, Liu Shaoqi, Deng and Li Xiannian receive the Railway Corps activists at the Huairen Tang. This bears on the Feb. 28 Check, since Deng is at Liu's meeting that afternoon.
- Peng nianpu, IV, 4–5: Feb. 29. Peng at the close of Peking's congress of heroes of the culture and education front, and his speech there. In the afternoon, Peng presides over the joint meeting of the NPC Standing Committee and the CPPCC that sets the NPC session for late March.
- Zhu De nianpu, III, 1762–1763: the NPC Standing Committee's meetings of Feb. 11, 12, 16, 17, 19 and 20; Zhu's welcome and send-off of Fierlinger, Feb. 10 and 14; Feb. 21, the receptions of the judicial, procuratorial and public-security conferences. Each is to be compared with the tree.
- Chen Yi nianpu, 804–805: Feb. 6, 8, 12 and 13, items on those days. Each is to be compared with the tree.

## Scope

R0 was followed. Nothing in the brief narrowed what was audited. The brief's rule that an audit makes no first reading is why the items in the last two sections were listed and not entered.
