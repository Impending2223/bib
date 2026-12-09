# Audit of Li Zhisui, part 2d (Dec. 9, 2026; Opus)

The patch `inbox/2026-12-09-li-zhisui-2d.yaml` was corrected in place. `./bib patch-check` shows 0 errors and 34 warnings. Every warning is a "one event?" or "a duplicate?" flag, and every flagged pair is a separate act (see "What the merger must do").

## What was checked

- The English edition, read again: printed pp. 401, 408–10, 458, 460, 494, 508–09 and 527–30. PDF page 581 (printed 529) was read as an image, since its text layer gives the wrong page number. The notes (639–50) and the chronology (651–54) were read for these pages.
- The Chinese edition, read again as page images: pp. 386–87, 394–97, 440, 442–43, 476, 490, 506–08 and 523.
- The *Mao Zedong nianpu* (`[[w.zedong-mao-zedong-nianpu]]`), for Mao's movements in May and June 1963 and for 1970 (January to December).
- Every op against its page: dates, `at:`, places, words, names and tags, pinpoints, `on:`, Checks, `follows`, and "Made public".
- Each new entry against the calendar's entries of its day, month or year, and the 1f, 2b and 2c patches, which are now merged.
- The reader's "Passed over" list against R18 and R44.

## The patch was not as the reader's section says

The patch held 23 new entries, not 22. It now holds 17. Eight were struck under R1 (below). Two were split, and three were given new ids because their dates changed.

## Changes, item by item

**Item 1: Chinese 476 (`cal.1968.china-leadership-126`).** The words hold on the page. "Made public" now names the Chinese edition, since the English (494) does not tell this act.

**Item 2: English 509, Chinese 490 (`cal.1969.china-mao-9`, `cal.1969.china-leadership-80`).**
- Both were dated "1969" with `at: before 1969-04`. The `when` now says what the `at` says: "1969, by April". Li dates neither act. He says only that he told Zhou of them before the Ninth Congress (April 1969). So each is dated by that report (R15a), with "Check: the year".
- `cal.1969.china-mao-9`: the characters in the line are now those page 490 prints (文革小組, not 中央文革小組). The quoted Chinese in the note is the sentence that carries Mao's order.
- `cal.1969.china-leadership-80`: the line no longer says "by the English edition". The English (509) names Kang Sheng and Chen Boda and has Li hear them. The Chinese (490) has only "Jiang Qing and a few others" and does not say Li heard them. A Check says so.
- This id was claimed once before, by part 2b, and dropped there before any merge. The reader claimed it again. It was never in the tree, so the id is kept.
- The cite on `cal.1969.china-zhou` now says how the Chinese differs. Page 490 has Li meet Zhou one night at the South Building 南樓, not at Wang Dongxing's home (English 508). It also dates the toothache trip to 1945. A Check gives the place.

**Item 3: Chinese 507–08, English 530 (seven entries dated Nov. 1970).** All seven are struck under R1, with their ledger claims. See "The seven acts of Chinese 508" below.

**Item 4: English 529, Chinese 507 (`cal.1970.china-mao`).** Struck under R1, with its claim. Both editions say only "early in 1970". The nianpu dates the act: on Mar. 7, 1970, at Wuchang, Mao said there should be no head of state, and sent Wang Dongxing back to Peking to say so. Wang told the Politburo, with Zhou in the chair, on the evening of Mar. 8. The nianpu has nothing on the question from Jan. 1 to Jan. 19, 1970. So Li's "early in 1970" is March, outside the span. This agrees with the second audit of part 2b, which struck the same event (`notes/leftovers/li-zhisui-2b-audit.md`). The Chinese (507) also has Mao say there should be no such post at all.

**Item 5: Chinese 523 (`cal.1966-03-18.china-leadership-3`).** The translator's note bears out only the jump and the injury (the left leg broken), not the three-story building, "feet first" or the hospital. The cite's parenthetical now says so. The Check is rewritten: it names the calendar's Shanghai meeting of December 1965 by its entry (`cal.1965-12-08.china-leadership`).

**Item 6: English 458, Chinese 440 (`cal.1966.china-mao-16`).** The line now follows the English: Jiang Qing "responded well" to the apology and took him under her wing as her leading lieutenant. The reader's "answering ... well" read the English wrongly. Its "See" now points to the letter's entry, `cal.1966.china-mao`, which carries the bibliography. A `follows` link to `cal.1966.china-mao-14` was tried and refused by patch-check, since year-dated entries with no `at:` are not one day.

**Item 7: English 460, Chinese 443.** Mao's talk of his boyhood is one talk on one day of a stay of eleven days (June 18–28, 1966). An entry dated June 18–28 was a span longer than a week for a single act (R17). It is now `cal.1966-06.china-mao-3`, "June, after the 18th", `at: after 1966-06-18`, with "Check: the day". The id changed with the date: `cal.1966-06-18.china-mao-3` was released and the new id claimed. I weighed R18 ("remarks with no bearing on public business") and kept it: R18 takes in a principal's travel and private doings, and the owner's examples include Mao's swims.

**Item 8: English 408–10, Chinese 394–97 (the abscess of 1963).**
- `cal.1963-05.china-leadership-9` (edit): the English pinpoint is now 408–09 and the Chinese 394–95, the pages of the act the line keeps. The sentence that pointed forward to the new entries is replaced by one that names the pages that give the later acts (changing.md: a split's old note does not point forward). A Check gives the nianpu: Mao was at Hangzhou until May 22, at Wuchang from May 27, and left Wuhan by special train on June 12, reaching Peking June 15. Li's own count (five days after reaching Peking, then three more, then "the end of June") fits a train in mid-June better than one in May. The nianpu does not mention the illness, so it does not settle the month (R22), and the date stays.
- `cal.1963-05.china-leadership-10` (edit): the line said the second incision came five days after the first. Both editions count the five days from the train's arrival in Peking (English 410, "shortly afterward. In another five days"; Chinese 396, 又過了五天). The line is corrected, with that sentence in the note. It adds "much pus drains" (410; 396). Its `follows` now names `cal.1963-05.china-mao-7`, the act it comes directly after, in place of `-9`. The note's "The order:" sentence is changed to match. The reader's separate `follows` op is taken out: the edit does it.
- `cal.1963-05.china-mao` (the evening call): adds the fever of 38.7 degrees (Chinese 395).
- `cal.1963-05.china-mao-3` held two calls: Shi Shuhan's report to Zhou, and Shi's call back to Li. It is split. `-3` keeps the report to Zhou (English 409, Chinese 395). New `cal.1963-05.china-mao-8` takes Shi's call to Li and Li's answer (Chinese 395 only; "Made public" names the Chinese edition). `-4` now follows `-8`.
- `cal.1963-05.china-mao-5`: Mao's word that no nurses should come yet, since the head nurse is with him, is moved from a Check into the line (Chinese 395–96, not 396 alone).
- `cal.1963-05.china-mao-6` held the arrival and the examination (R59, 4). It is split. `-6` keeps Ji Suhua's flight to Nanjing and his boarding of the train, now with `place: nanjing`. New `cal.1963-05.china-mao-9` takes the examination and the agreement to wait. The word "nervous" is cut as color.
- `cal.1963-05.china-mao-7` (the first incision): "on the train" is cut. Neither edition says where the cut was made, and the English says the compartment was too crowded for the equipment. The reader's parenthetical said Mao agreed to the cut; on page 396 his agreement is to the wait, the day before. Ji's proposal of a small cut at the top goes into the line, from the Chinese.
- The third incision and the recovery were dated "May, after the 11th". Both editions put them at the end of June (English 410, "By then it was the end of June"; Chinese 396, 這時已是六月底). They are now `cal.1963-06.china-mao` and `cal.1963-06.china-mao-2`, "June, end", `at: before 1963-06-21`, in Peking. The old ids `cal.1963-05.china-mao-8` and `-9` are used for the two new split entries above. The recovery line no longer says the wounds were open in mid-July: that is the tree's `cal.1963-07.china-leadership-6`. It now gives the daily dressing (Chinese 396). The third incision no longer `follows` `-10`, since the two now fall in different months.

**Item 9: English 401, Chinese 387 (`cal.1962.china-mao-5`).** "Nervous weakness" is now "neurasthenia", the English page's word.

**Added: a cite.** `cal.1970-11.china-leadership-4` (Wang Dongxing's talk with Li after Nov. 7) takes Chinese 508, which gives the same talk. The reader read the page and did not cite it there.

## The seven acts of Chinese 508

The entries were `cal.1970-11.china-leadership-5` to `-9`, `cal.1970-11.china-mao-4` and `-5`: Zhou's talk with Yang Dezhong, Kang Sheng's with Wang Liangen, Yang's word to Wu Jianhua and Chi Qun, their tip to Wang, Wang's report to Mao of all Ye Qun had said, Mao's order to Wu Xujun, and Mao's praise of Wang.

What the pages say. Chinese 506 opens the passage with Li asking Wu Xujun, on his return of Nov. 7, 1970, what had happened. What follows is told as what had already happened by then. Wang's report to Mao is part of the self-criticism he wrote at home after Lushan (507–08). Zhou's and Kang's talks are "in this period" 這期間, while Wang was suspended. Mao's order to Wu Xujun is part of the "aftermath" of Wang's affair 餘波. No act is given a month.

What the nianpu says. Mao read Wang's written self-examination on Aug. 27, 1970. Wang sent a second one on the evening of Sept. 15. On Sept. 16 Mao told Wang his understanding of the problem in it was "very good". On Sept. 29 Mao spoke of Wang's letter again. So Wang's report and Mao's praise fall in August and September 1970.

The ruling. All seven fall between the end of August and Nov. 7, 1970. The nianpu puts two of them in August and September. The page ties the other five to the same weeks, and nothing on it places any of them in November. They are struck under R1. This follows minor ruling 159, the nearest default: a matter that began before November 1970 is dated to its start. It also agrees with the second audit of part 2b, which struck the new heads of the Guards Bureau and the General Office and Wu Xujun's loss of her duties, from English 530.

The question and the default, for the owner. Question: an act with no month, which a memoir places after the Lushan plenum and tells as already done by Nov. 7, 1970: is it dated "Nov., by the 7th" by the report (R15a), or before November, outside the span? Default taken: outside the span, struck. Where it applies: these seven entries. To overrule, they would come back from the reader's patch (its text as the reader left it is in commit `10764808`, `inbox/2026-12-09-li-zhisui-2d.yaml`) dated "Nov., by the 7th". One point would need a Check if they came back: on Nov. 7 Wu Xujun was still in the duty room (Chinese 506), and the English (530) says Mao kept her for the most needed nursing only.

## Passed over by the audit, on R1 and R18

Each row: page | date | event | the ground (R1 or R18).

- English 529; Chinese 507 | Mar. 7–8, 1970 (nianpu) | Mao will not again be head of state, and wants no such post | outside the brief (R1)
- Chinese 507–08; English 530 | Aug.–Sept. 1970 (nianpu) | Wang Dongxing tells Mao all Ye Qun said to him | outside the brief (R1)
- Chinese 508 | Sept. 1970 (nianpu, Sept. 16) | Mao praises Wang Dongxing, and his suspicion of Wang ends | outside the brief (R1)
- Chinese 508; English 530 | after Lushan, by Nov. 7, 1970 | Zhou Enlai tells Yang Dezhong to be ready to take over the Guards Bureau | outside the brief (R1; minor ruling 159)
- Chinese 508; English 530 | after Lushan, by Nov. 7, 1970 | Kang Sheng has Wang Liangen ready to take over the General Office | outside the brief (R1; minor ruling 159)
- Chinese 508 | after Lushan, by Nov. 7, 1970 | Yang Dezhong tells Wu Jianhua and Chi Qun of Zhou's plan | outside the brief (R1; minor ruling 159)
- Chinese 508 | after Lushan, by Nov. 7, 1970 | Wu Jianhua and Chi Qun tell Wang Dongxing | outside the brief (R1; minor ruling 159)
- Chinese 508; English 530 | after Lushan, by Nov. 7, 1970 | Mao tells Wu Xujun to expose Wang and takes her off duty | outside the brief (R1; minor ruling 159)
- English 410; Chinese 396 | May 1963 | Mao asks Ji Suhua about his surname and the Qing writer Ji Luqi | private (R18: a remark with no bearing on public business)

The reader's own rows hold. Each event it names is in the tree (checked by id) or lies outside R1 (Lushan, Aug. 25, 1970; Chen Yi's funeral of January 1972, which is before the primary season the series takes in).

## What the merger must do

- Merge after the 1f, 2b and 2c patches. They are now merged, and patch-check finds every id this patch names.
- The 34 warnings: keep every flagged new entry with `./bib resolve ID --take keep`. Each was read against the entries named. None repeats an act already entered. The flagged entries: `cal.1962.china-mao-5`; `cal.1963-05.china-mao` and `-2` to `-9`; `cal.1963-06.china-mao` and `-2`; `cal.1966-06.china-mao-3`; `cal.1966.china-mao-16`; `cal.1968.china-leadership-126`; `cal.1969.china-leadership-80`; `cal.1969.china-mao-9`.
- The two edits carry bases `e5cdb037` and `eb7aad7a`, read from `./bib show` during this audit. The `-10` edit replaces that entry's `follows` with `cal.1963-05.china-mao-7`.
- The ledger is in order: 17 adds, 17 claims under the patch. Nine claims were released (the eight struck entries and `cal.1966-06-18.china-mao-3`). Three were claimed (`cal.1966-06.china-mao-3`, `cal.1963-06.china-mao`, `cal.1963-06.china-mao-2`).

## What waits for a Sonnet reader

An audit makes no first reading. Each item below is on a page read and waits for a Sonnet reader, then an Opus audit:

- English 401; Chinese 387: the *People's Daily* prints the photograph of Jiang Qing with Mao and Hartini Sukarno on Sept. 30, 1962, the first published photograph of Mao's wife, and it draws wide public notice. The calendar has the reception of Sept. 29 (`cal.1962-09-29.china-leadership`) and no entry for the paper of Sept. 30, which waits for a Sonnet reader.
- English 410–11; Chinese 396–97: mid-July 1963, Jiang Qing complains that with Mao kept from Beidaihe the other leaders cannot go either and their holiday is spoiled. The tree's `cal.1963-07.china-leadership-6` has Li keep Mao from Beidaihe and Mao's rebuke, not her complaint, which waits for a Sonnet reader.
- Chinese 397: Zhang Yufeng resents Li for not taking the blame for her squeezing of the pimple, and Mao holds it against her for the rest of his life. Waits for a Sonnet reader, who weighs R18 (private) against R7.
- English 460, note to p. 460 (English 639–50): Fu Lianzhang died in March 1968. The tree's `cal.1968-03.china-leadership-3` cites p. 460 as "undated", and a cite of the note, for the month, waits for a Sonnet reader.

## Persons named with no name key

The audit changed nothing in `sources/`. Zhang Yufeng 張玉鳳 is named in `cal.1963-05.china-mao` and has no key (the entry carries `ok:name-untagged`); the form the series uses is "Zhang Yufeng" (Chinese 395 prints 張玉鳳). The struck entries named Wu Xujun 吳旭君, Wu Jianhua 武建華, Chi Qun 遲群 and Wang Liangen 王良恩, also without keys; they need rows only if those entries come back. Shi Shuhan, Ji Suhua, Yang Dezhong and Mao Yuanxin have keys.

## Works with no card

None. Every work cited has a card: `w.zhisui-private-life-of-chairman`, `w.zhisui-mao-zedong-siren-yisheng`, `w.zedong-mao-zedong-nianpu`.

## R0

The brief and the message opened with R0 and set no other limit. Nothing was disregarded. The only grounds used to strike are R1 and, for one row, R18. The span used is R1's whole span, Jan. 1–19, 1970 included: each 1970 act was tested against it, and none falls in those days.
