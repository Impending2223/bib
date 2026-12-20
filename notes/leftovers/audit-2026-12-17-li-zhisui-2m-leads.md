# Audit of Li Zhisui, reader 2m-leads (Dec. 17, 2026; Opus)

The patch `inbox/2026-12-17-li-zhisui-2m-leads.yaml` was mended in place: `./bib patch-check` 0 errors, 25 warnings (24 same-day and duplicate flags on distinct acts, each checked below; one notice that the edit of `cal.1962-07.china-leadership-11` sets only `n` and `src`, which it must, since it takes cites out). The reader's book-check section is `notes/book-checks/zhisui-private-life-of-chairman.md`, "Reader 2m-leads"; the audit's section follows it there. Nothing in the assignment was disregarded under C1.

## Pages opened

- English, *The Private Life of Chairman Mao* (Drive `1VRSvBL2jKk5Ts5p5Rh9RUJ3-NDsiLuYM`, 746 PDF pages): printed 442-55 (PDF 494-507) from the text layer, each placed by its running head (plus 52 holds); printed 386-88 (PDF 438-40) for the reader's Check on Lin Biao's speech.
- Chinese, *Mao Zedong siren yisheng huiyilu* (Drive `1qTf6Kbz---VK2zGlbcpNMpWNdxMdIO8W`, 350 PDF pages): printed 426-37 (PDF 244-49) as page images at 150 dpi, each half read; the printed number on each image checked (PDF = printed / 2, rounded down, + 31).
- Qian Xiangli, *Lishi de bianju* (Drive `1wMXlom_PTSD7wA1bwzWhC3MjTpQkrC9o`, 549 PDF pages): printed 276, 379, 412 (PDF 286, 389, 422) as images; plus 10 holds on all three.
- All copies, text dumps and images were in a scratch directory of my own and are deleted.

Tokens: about 160,000.

## Ops checked

All 26 of the reader's ops: 14 adds, 4 edits, 8 additive ops. The mended patch has 41 ops: 13 adds, 4 edits, 24 additive ops. Every new entry against its pages in both editions; every tag, place and thread on the new entries (all of them, not one in five).

## Faults found, by kind

**C7, duplicate (1).** `add cal.1966-02-12.china-hai-rui` (Mao's night remark, reactionaries do not fall unless hit; English 449, Chinese 432) is `cal.1966-02-12.china-mao-cr`, already in the tree with the same words, place, band and range. The add is struck and its ledger claim released; the Chinese cite (432) goes onto the tree's entry by a `cite` op.

**C22, pinpoint (3).** `cal.1966-01-09.china-mao-8`: English 442-43; the pill talk is on 443 alone. `cal.1966-01-09.china-mao-cr` after the split: English 440-43 and Chinese 425-28 now stand only for the pamphlet talk, which ends on English 442 and Chinese 427; now 440-42 and 425-27, `src` rows to match. `cal.1966-02.china-mao-3`: the reduced following is on English 451, not 451-52.

**C25, a cite standing for words it does not support (1).** `cal.1966-02.china-mao-3`: one `add-words` put both new sentences under English 451-52, but "By the Chinese edition she stays one night" is not in the English (452: she "returned to Shanghai immediately"). Now two `add-words`: the following under English 451 (Chinese 434 cited on it), the one night under Chinese 434 (江青只住了一夜，第二天便趕回上海).

**C29, a cite left on an entry whose matter it does not treat (1).** `cal.1962-07.china-leadership-11` kept Qian 412 and 276 as support for "urges the Propaganda Department and the Ministry of Culture to condemn it", though the reader found (and I confirm on the images) that they treat only her report to Mao. They are taken off by an `edit` (base `c495d53d`); Qian 379 stays for the seeing alone ("the seeing alone: July 6"); a "See" to `cal.1962-07-06.china-hai-rui` and "Check: the day; Qian, 379, has her see the play July 6" are added.

**C2, words not as on the page (2).** `cal.1966-01-09.china-mao-8`: "ten times the usual dose"; English 443 has "more than ten times", Chinese 427 已經超過以往用量的十倍. Now "more than ten times". The `check` on `cal.1966-03.china-leadership-21` said Lin Biao came "of the second day after Li reached Shanghai"; 我到上海的第二天 is the next day, as English 452 says ("the day after I arrived"). Reworded.

**C8, substance (3).** `cal.1966-01-15.china-mao-3`: the line lacked why Li and Wu would go back (Chinese 429: staying on might bring trouble, 恐怕會有不愉快的事發生). Added. `cal.1966-02-08.china-hai-rui-12`: the Standing Committee's approval and the wait for Mao are Li's narrative on both pages (English 448, Chinese 432), not Peng's words; the line now gives them as a sentence of their own, adds the Outline's points as the Chinese gives them (431: seek truth from facts, all equal before the truth, persuade by reason, no overbearing like scholar-tyrants), and a Check that the English has the Standing Committee and the Chinese the Politburo agree it. The parent `cal.1966-02-08.china-leadership`: the new sentence {9} had Mao "tell Peng to work out the commentary himself"; Mao says "You people work it out" (448; 你們去寫, 432). The sentence now names each part in a few words.

**C17, a cite's parenthetical not in `c` (2).** `cal.1966-02-08.china-hai-rui-14`: the Chinese parenthetical gives a "comment of the Center" (中央批語) for Mao to see and send to the whole Party; now in the line. `cal.1966-01-09.china-leadership-5` (the Shi Shuhan call; its cite English 443): Shi urges a chest X-ray; added by `add-words`, with the Chinese cite 428 (照張愛克斯光片子).

**C15, the gloss used for the day's record (1).** `edit cal.1966-08.china-leadership-94` put Li's statement that Wang Dongxing was then trying to enter an alliance of his own with Lin Biao (English 453; Chinese 436, 汪東興正設法接近) in the gloss. It is Li's account of Wang's conduct at the time (C5, how public figures treat one another), not a later judgment. The edit is struck; the words go into `c` by `add-words` (English 453), the Chinese 436 cited on them, and Mao, now named, is tagged.

**C19, the note's order (1).** `edit cal.1966-01-09.china-mao-cr` dropped the label "Names:" before the list of names. Restored; the pointer to the split entries is now a "See" with what each holds.

**C12, tags (1).** The same edit left Zhang Yaoci in the names and `name:zhang-yaoci` in the tags after his words left the line (he is in `-mao-9` and `-mao-10`). Both taken out.

**C14, the day's order (2).** `cal.1966-01-09.china-leadership-5` (the Shi Shuhan call) still followed `-mao-cr`; by English 443 ("I passed Mao's orders on to Zhang Yaoci ... Then I used the secure line") it follows `-mao-10`. Mended here by two `follows` ops (remove, add with basis). `cal.1966-01-15.china-mao` (Li goes to Mao) had no link to the new `-mao-3` (Li and Wu tell Zhang first): `follows` added, basis Chinese 429 (先告訴張耀詞; 我又去見了毛).

**C14, the place (1).** The Feb. 8 parent has the East Lake villa from its other sources; Li puts the sitting in the reception room of the Meiyuan guesthouse 梅園招待所 (English 447; Chinese 431). A `check` added, and the Chinese cite (431) for Li's presence.

**C9/C31, passed over on no ground (1 item, three acts).** The Chinese note to 419 (428 n.1), read by the reader and passed over as "outside my list", which is no ground. Entered by me as cites on the tree's entries for its three acts: `cal.1965-11-10.china-leadership-2` (Yang Shangkun formally removed as director of the General Office, Nov. 1965); `cal.1966-05-23.china-leadership-2` (Yang and Luo Ruiqing removed from the Secretariat, May 1966); `cal.1965-12-29.china-leadership-2` (Luo formally removed, Dec. 1965; the note gives neither post nor date), the last with a Check whether the note's removal is that act. No new entry: each act is in the tree.

Counts by kind: C7 1; C22 3; C25 1; C29 1; C2 2; C8 3; C17 2; C15 1; C19 1; C12 1; C14 3; C9/C31 1. Total 20.

## What holds

- `cal.1962-01-29.china-seven-thousand-3` (Li hears Lin Biao backstage): English 452, Chinese 435 (七千人大會中，我也只從後台聽到他的演講，遠遠瞥到了他一眼). The Check citing Li 387 holds: English 387, "Lin's speech followed directly after Mao's". Distinct from `-seven-thousand` (Wu Faxian's account) and the other entries the flags list.
- `cal.1966-03-15.china-mao-2` (Mao reaches Shanghai): English 454, Chinese 437 (三月十五日毛來到上海，十七日到二十日召開了政治局常委擴大會). Distinct from `cal.1966-03-15.china-leadership-5` (Chen Yun's cable to Peng Zhen).
- `-mao-9`, `-mao-10`: English 443; Chinese 427-28.
- The Feb. 8 parts `-9`, `-10`, `-11`, `-13`: English 447-48; Chinese 431-32. The flags against `cal.1966-02-08.china-leadership-3` (the flight), `-8` (Peng Dehuai at the third-front committee), `cal.1966-02-08.china-mao` and `-mao-2` (Mao's sleeplessness; the dose) are distinct acts.
- `cal.1962-07-06.china-hai-rui`: Qian 379 (1962年7月6日...向毛澤東報告，說應該批判。但當時毛澤東並沒在意), 412 (江青曾向毛澤東進讒言，但當時毛沒表態), 276 (在這之前 [Aug. 5] ... 當面向毛澤東告狀，要批判《海瑞罷官》。毛雖未置可否). The flag against `cal.1962-07-06.china-leadership-7` (Mao back in Peking that morning) is a distinct act.
- `cal.1966-01-15.china-mao`: the clothes (English 445; Chinese 430, 等我叫你走的時候，你們再走); the gloss on the Four Cleanups figure (English 445; Chinese 430, 上千萬城市人口下鄉, 土改以來最大的運動).
- The edit kinds stay `correct`, as the reader wrote them: patch-check counts a tagged name leaving a line as a change of fact.
- Witnesses: none on these pages; the English notes to 443, 448, 451 and 453 cite no document. The Chinese notes ① to 434 and ② to 435 stand at the chapter's end (past 437) and were not reached.

## The day's order of each day touched

- Jan. 9, 1966: `-mao-cr` (about midnight) → `-mao-8` → `-mao-9` → `-mao-10` → `china-leadership-5` (the call) → `-mao-3` (the night train). By English 440-44.
- Jan. 15: `-mao-3` → `cal.1966-01-15.china-mao`. By Chinese 429.
- Feb. 8: the arrival (`-leadership-3`) → the sitting and its parts `-hai-rui-9` to `-14` in chain → `cal.1966-02-08.china-hai-rui` (Peng drafts the comment after) and `cal.1966-02-08.china-mao`. Holds.
- Feb. 12: unchanged; the tree's `-mao-cr` follows the circulation (`-leadership-2`).
- Jan. 29, 1962; July 6, 1962; Mar. 15, 1966: the new entries' links hold; July 6 has no order to set (Qian gives no hour or place).

## For the merger

- `./bib merge --auto inbox/2026-12-17-li-zhisui-2m-leads.yaml`; the same-day flags are distinct acts (`--take keep`).
- The ledger's lines of the unwritten patch 2026-12-10-li-zhisui-2n (for example `cal.1962-01-29.china-seven-thousand-2`, `cal.1966-01-15.china-mao-2`, `cal.1966-03-15.china-mao`, `cal.1966-01-09.china-mao-5` to `-7`) are dead claims; `./bib ledger drop 2026-12-10-li-zhisui-2n ...` releases them.

## Pages for the next batch (not read by me)

- Pu Weihua, *Zalan jiu shijie*, 78, the 2h row on `cal.1962-07.china-leadership-11`: not fetched by the reader.
- Qian 379 and 412 were read only for the 2h rows. Their other dated acts (on 379, Jiang Qing to Qi Yanming during the Tenth Plenum and to the four ministers, which the tree has as `cal.1962-09.china-propaganda` and `-2`; on 412, Jiang Qing to Lin Mohan in 1964, Zhou Yang at a Propaganda Department meeting, Li Xifan asked for an article, Jiang Qing in Shanghai in Feb. 1965, her speech of Apr. 12, 1967, Mao to the Albanian military delegation in Sept. 1967) want a reader who checks each against the tree.
- English 455 on and Chinese 438 on (with the Chinese notes ① to 434 and ② to 435): outside this assignment.
- The gloss on `cal.1966-01-09.china-mao-cr` keeps Li's view of the guesthouse remark (443), as the tree has it; the entry's note now points to `-mao-9`, the remark itself.
