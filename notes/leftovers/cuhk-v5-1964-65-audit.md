# Audit of the 1964–65 readings of Qian Xiangli, *Lishi de bianju* (vol. 5), Dec. 9, 2026

Patches: `inbox/2026-12-09-cuhk-v5-1964-65.yaml` (run 1, PART v5-1964-65) and `inbox/2026-12-09-cuhk-v5-1964-65b.yaml` (run 2, PART v5-1964-65b). The audit ran on Opus. It reread the readers' pages from the page images (the PDF page is the printed page plus 10). It checked every op against them. Pages 419–519 were left to the c/d/e audit, as the brief says. After the corrections, `./bib patch-check` shows 0 errors on both patches: 8 warnings on run 1 and 52 on run 2.

## What was checked

Each new entry was checked for its date, place, words, names, tags and characters. Each cite was checked for its page, its parenthetical, and the part of the line the page bears out. Each Check sentence was compared with the page. The "Made public" year of each entry that a cite of Qian reached was checked against the book's date of 2008. The two runs' "Passed over" tables were tested against R18 and R44.

## Run 1: the cites

Of run 1's 181 cites, 69 fall on pp. 419–519 and were left as they are for the c/d/e audit. Of the rest, most needed a pinpoint, a parenthetical or an `on:`. Where the page gives more than the line holds, the new words went in by `add-words`, with their page. The changes, by page:

- 304–305. The Mar. 22 instruction: two cites, each with `on:` (the three to four years; the lecturing and the "slackers"). The Mar. 28 cite on the wrong entry, and its Check, were dropped. In their place: a cite on the Handan entry, `cal.1964-03-28.china-leadership-5`, and Mao's words at the forum by `add-words`.
- 305. Apr. 2: `on:` the question on lecturing; Wang's answer and Mao's by `add-words`; a Check: the book has Mao come to Hankou, the entry Wuchang.
- 310. Liu's letter of Mar. 27: the page bears a part the line lacks, so the cite became `add-words` (Wu Chen and his band; the Taoyuan branch). A missed cite was added on `cal.1964-02.china-leadership` (the Spring Festival talk).
- 316–317. Apr. 10, Hakamada: pinpoint 316–17, and Mao's words by `add-words`. A missed cite on the letter to Lin Ke, `cal.1964-04-08.china-leadership-4` (316).
- 317, 363. Apr. 25, Hill: the two cites became one `add-words` (two kinds of communism; "now we are commanding Khrushchev"; the eighth commentary made the CPSU print its Feb. 14 resolution and Suslov's report).
- 318–319. June 2: `add-words` (resisting cadres "anti-Party", wreckers "counter-revolutionary"). June 8: `on:` Peng Zhen's presence; Mao on revisionism at the Center, arms and successors by `add-words`; a Check that Qian puts Baiyin, Xiaozhan and the third of the power on June 11. June 11: Mao's and Kang Sheng's words by `add-words`, and a names op.
- 321–326. Pinpoints, parentheticals and `on:` on July 15, Aug. 1, Aug. 5 (two entries), Aug. 16, Aug. 19 (two entries; the Wang Guangmei entry got two cites, on the letter and on her later reports), Sept. 18, Oct. 12 and Oct. 24. New words by `add-words` on Aug. 20 (Li Xuefeng's figures), Sept. 8 (Jiang owns his errors), Sept. 18 (Liu signs it out), Sept. 30 (the letter's point), Oct. 24 (Chen Boda wrote the Xiaozhan report) and Nov. 12 (Liu drafts the directive; the bare cite dropped). The Aug. 27 cite was on the wrong entry; it moved to `cal.1964-08-27.china-leadership-9` (the Taoyuan report printed), with Mao's comment by `add-words`.
- 358–373 (the polemic). Pinpoints and `on:` on Jan. 17, Feb. 4, Mar. 7 (two cites) and Mar. 31; the duplicate cites on Feb. 4 and Mar. 31 were dropped. New words by `add-words` on Jan. 17, Feb. 20 (the cite replaced), Feb. 27, Feb. 29, Mar. 31, May 7, June 15, Oct. 14 and Nov. 8. Parentheticals on May 7, June 15, July 14, July 28, Oct. 14, Nov. 5, Nov. 7, Nov. 12, Nov. 21, Feb. 5 and Mar. 23. Two Checks: Malinovsky spoke first to Zhou, then to He Long (368); the Nov. 8 meeting was that morning, Podgorny present (369). The Nov. 13 cite moved to `cal.1964-11-13.china-leadership`. Missed cites added on Nov. 9 and Nov. 11, 1964 (370) and Feb. 11, 1965 (372).
- 383–399 (literature and art). Sept. 27, 1963: the cite became `add-words` (Mao on the ten points and the stage), with the note that the book gives only the month. Jan. 3 and Feb. 3, 1964, June 23 and Mar. 2, 1965: parentheticals and new words by `add-words`, with names ops; a Check on Jan. 3 (Qian has Zhou Yang convey the comment). Aug. 18 and Apr. 7: the two cites of each merged into one, with a parenthetical. New: a cite on the Petőfi Club comment, `cal.1964-06-27.china-leadership-5` (386–87); a cite on "two into one", `cal.1964-06-08.china-leadership` (393); Mao on the Ministry of Culture and Qi Yanming, by `add-words` on `cal.1964-11-26.china-leadership` (389). Dec. 12: `on:` the written comment. Dec. 15: the two cites merged, and a Check (Qian has Liu preside, and Deng tell Mao he need not come).
- 400–418. Dec. 20, Dec. 28, Jan. 3, Jan. 14, Sept. 18 and Nov. 30–Dec. 8, 1965: parentheticals and new words by `add-words`. The Dec. 26 cite was dropped in favour of run 2's (below). A Check on `cal.1964-12-27.china-leadership`: Qian puts Mao's "two factions" on Dec. 28. The Aug. 11, 1965 cite became `add-words` (Mao on Chen Yun), with a names op. Jan. 9, 1965: `on:` the line on the U.S., and Mao's words to Deng by `add-words`. Nov. 10, 1965: the two cites were dropped; run 2's cite carries the pages.
- 520–526 (the chronology). Parentheticals on Dec. 14, 1963, July 31, 1963, Jan. 13, 1964 and Sept. 3, 1965. The Oct. 16 cite moved to the government statement, `cal.1964-10-16.china-leadership-3`. The NPC: a Check that Qian opens it on Dec. 20; the duplicate cite and Check on the second entry were dropped. Sept. 29, 1965: `on:` the press conference, and Chen Yi's words by `add-words`. "大事记:" became "the chronology," in the items.
- Lost apostrophes in run 1's items ("Maurers", "Luos", "Wangs" and others) were restored, on all pages.

Held as they were: #12, 14, 15, 63, 66, 67, 70, 71, 79, 80, 86, 87, 88, 116, 128, 129, 148, 151, 159 and 178.

## Run 1: the new entries

The Wilcox entry (Feb. 9) holds. The Mar. 23 Hakamada entry held Mao's words of Apr. 10; the book (316) says only that on Mar. 23 Mao spoke also of the Chinese Party's problems. Its line now says that, and the words went to Apr. 10. The adds on pp. 521–522 hold. The adds that rest on pp. 464, 485 and 491 are left to the c/d/e audit.

## Run 2: the new entries

- The Baiyin report and its transmittal. The book prints "1966年6月" on p. 312, but p. 318 has the same report printed for the Central Work Conference of May 15–June 17, 1964. The two entries were moved to 1964: `cal.1964-06.china-four-cleanups` (`at: before 1964-06-17`) and `cal.1964-06-23.china-four-cleanups`, each with a Check on the year. The old ids were released in the ledger and the new ones claimed.
- `cal.1964-11.china-leadership-11` (Mao hands command to Liu, late November) duplicated part 3 of `cal.1964-11-26.china-leadership`. It was dropped and its claim released. A cite went there instead (397, with `on:` Mao's words to Liu), and the new words by `add-words`.
- Nov. 8, 1964 (Brezhnev's speech printed): the tag `name:brezhnev-leonid` was restored. Brezhnev has a name entry; the reader's note that he has none is wrong.
- 1964, Kang Sheng and Chen Boda on Sun Yefang: a Check that the chronology (520) puts a criticism of his profit report in Sept. 1963.
- Sept. 1962, Jiang Qing calls the four ministers: the position became "soon after the meeting with Qi Yanming".
- Mar. 1963, Ke Qingshi and Yu Minghuang: the line was rewritten to the page (Jiang Qing found the report "an official piece"; Yu headed the East China Bureau's propaganda department), and `at: after 1963-03-16` set.
- Feb. 1963, the East China delegate at the work conference: `place: peking` and `at: after 1963-02-12`; `ok:fields-place` dropped.
- 1964, *Raid on the White Tiger Regiment*: the book has Zhang Chunqiao revise it at Jiang Qing's request, not on Ke Qingshi's order. The line was rewritten and Ke Qingshi's name taken off.

## The 1964 local reports

The eleven local reports of pp. 327–329 were entered as "1964, late". The pages give no day or month. They follow the directives of Sept.–Nov. 1964, and p. 330 speaks of the second half of 1964. All eleven now read `when: '1964, second half'`. Places were set where the gazetteer has them: Chang'an county for the four Chang'an reports (`ok:fields-place` dropped), Tong county, Qufu and Yantai. Qinghai, Guizhou, Shandong (Chengwu, which has no gazetteer key) and Shanghai stay.

## The "Position:" notes

Two became `at:` (above: Mar. 1963 and Feb. 1963). One was reworded (Sept. 1962). The rest stay as notes:

- May 1965, Mao at Wuhan: the visit itself has only the month.
- Sept. 1962, "during the plenum": the page gives no day, and the preparatory sessions are possible.
- Jan. 1964, Shanghai: the page gives no date for the festival's close.
- The 1964 local reports: a year-dated entry takes only `at: before YYYY-MM`, and the page gives no such bound.

## "Made public"

Qian's book (CUHK Press, Hong Kong, 2008) is the first open printing of six events whose entries give a later year. Each note was edited to R27's form: "Made public: abroad, Qian (2008); in China, ...". The entries: Jan. 17, Apr. 10, Apr. 25 and Aug. 27 (the Taoyuan report printed), 1964 (run 1); Dec. 31, 1964 and Jan. 25, 1965 (run 2). Bases were taken fresh from `./bib show`. The tool warns that these edits set only `n`; they change words, so an additive op does not serve.

## Run 2: the cites

- #8 (June 8) was dropped: the page puts the matter on June 11, which run 1's cite covers.
- #10 (June 15) and #11 (June 16): the long parentheticals became `add-words` (those present at the drill, with a names op; the meeting by the dam and Mao's words).
- #17 (the poem) and #42 (Peng Zhen's call) were dropped: the pages do not bear the lines.
- #21 moved to the first commentary, `cal.1963-09-06.china-leadership-5` (358–59).
- #49 (Mao's birthday): pinpoint 401–02, and a Check: the book has the banquet at Mao's residence in Zhongnanhai, three tables.
- #50 (Dec. 20) was dropped.
- #61 (the drafts of Yao's article) became `add-words` on `cal.1965-11-10.china-leadership` (413–14), with a names op.
- #64: pinpoint 414–15, 526 and n.18.
- The four Checks and the other cites hold.

## Names

Names ops were added wherever new words named a person with a name entry. Persons named with no name key, for the register: Liao Mosha 廖沫沙, Yu Minghuang 俞铭璜, Li Xifan 李希凡, Sun Yefang 孙冶方, Shao Quanlin 邵荃麟, Xiao Jinguang 萧劲光, Wu Chen 吴臣, Yang Kexian 杨克现, Zhang Fanghai 张方海 and Guo Shouming 郭守明.

## What the merger must do

Merge each patch with `./bib merge --auto`. The same-day and same-month warnings name distinct events, and every flagged duplicate should be kept (`--take keep`):

- run 1: Jan. 1, 1964 (Mao's poems, not the New Year editorial); Apr. 22, 1964 (the Dongjiang water works, not Chen Yi's or Zhu De's acts);
- run 2: Mar. 22, 1961; Aug. 31, 1961; Sept. 1962 (two); Feb. 1963; June 1964 (the Baiyin report, not Mao's six marks); Nov. 8, 1964; Dec. 28 and Dec. 31, 1964; the 1964 propaganda entries (three); the 1964 Four Cleanups entries (twelve, none the same as the Guizhou, Taoyuan or Silver Plant entries of the year); May 1965; Sept. 1967.

## Passed over

Run 1's table holds: the 1955–59 events are before the span, the 1999 honours after it, and the author's summaries are not events (R18). Run 2 passed over nothing. No row was passed over on other grounds.

## Waiting for a Sonnet reader

The audit saw these events on the pages and found no entry. An audit does not make the first reading, so they wait for a reader:

- 1963: the Federation's April session (Zhou Yang's report); Mao on *Xiju bao*, Nov. 1963; Peng Zhen's call to Zhou Yang and Lin Mohan, Dec. 1963; Dec. 25, 1963, oil self-sufficiency.
- 1964: Mao hears Wang Guangmei before the Spring Festival; the late-March meetings of the Propaganda Department; Jiang Qing sends the draft report to Mao; the June 11 finding on the high-salaried; Liu's report to Mao, July 25; Jiang Weiqing's clash with Liu; Wang Guangmei's call of July 29; July 31, Kang Sheng names poisonous weeds and Tian Han; Mao's comment of Aug. 27 on the revised Later Ten Points; the Nov. 13 regulations on the work corps; Jiangsu's work corps; Mao's meeting on the three- (five-) man group; the Feb. 23 meeting of Zhou Yang's; Khrushchev in Hungary; the nine parties under Rodríguez; the *Pravda* notice of Dec. 12; Mao's comment on the Romanian embassy report, Dec. 12; Mao's remark to Tao Zhu at *The Red Lantern*.
- 1965: the Xiao Wangdong Party group, May; the Philosophy Department's enlarged meeting of Oct.–Nov. 1963 (Zhou Yang, Oct. 26; Liu, Nov. 13); the Dec. 18 notice; Ai Hengwu and Lin Qingshan, May 29; Kang Sheng on Feng Ding's books; Li Weihan removed; Zhu De and He Long urge Liu; An Ziwen; Liu's self-criticism; Liu and Deng send out Peng's recording; Malraux, summer 1965; the Military Commission forum, Sept. 19; Peng Dehuai and Huang Kecheng posted away; Ke Qingshi's death at Chengdu; Wang Renzhong's record, Oct. 1965; Peng Zhen's "no reprint yet"; Jiang Qing calls Lin Mohan, and Mao's "a pamphlet"; Peng's meeting and Zhou's note, late November; Weng Dujian and Jian Bozan; Peng Zhen to Shanghai, Dec. 26; the poem "Niao'er wenda".
- Others: *Beijing wenyi* prints *Hai Rui*, Jan. 1961; Mme Sukarno, 1962; the CPSU's 23rd Congress, 1966; the minutes printed, Jan. 9, 1966.

## Works the book cites with no card

Luo Diandian, *Hongse jiazu dang'an*; Li Danhui, ed., *Zhongguo yu Yindu zhina zhanzheng*; Tao Wenzhao, *Zhong-Mei guanxi shi 1949–1972*; Shen Rong 沈容, *Hongse jiyi* (2005). The other works in the readers' lists have cards.

## R0

No brief, note or op was found that set aside an event on grounds other than the reader's brief and the owner's words.
