# Audit of the 1963 reading of Qian Xiangli, *Lishi de bianju* (vol. 5), Dec. 9, 2026

Patch: `inbox/2026-12-09-cuhk-v5-1963.yaml`. The audit ran on Opus. It reread the reader's pages (printed pp. 289–313 and 332–362; the PDF page is the printed page plus 10) from the page images. It checked every op against them. After the corrections, `./bib patch-check` shows 0 errors and 39 warnings. The warnings are same-day and same-month notices, listed under "What the merger must do".

## What was checked

Each new entry was checked for its date, place, words, names, tags and characters. Each cite was checked for its page, its parenthetical, and the part of the line the page bears out. Each Check sentence was compared with the page. Each new entry's day was compared with the tree and the ledger (`./bib ledger find`), to find duplicates. The "Passed over" table was tested against R18.

## Changes to the new entries

Six new entries duplicated entries already in the tree. They were taken out of the patch, and their ledger claims were released. What the book adds went to the tree's entry instead.

- `cal.1963-01-15.china-center` (Zhou drafts the notice for the work conference) is `cal.1963-01-15.china-leadership`. It became a cite there (294–295), on the first clause.
- `cal.1963-02-21.china-polemic` (the CPSU letter of Feb. 21) is the letter Chervonenko handed over on Feb. 22, `cal.1963-02-22.soviet-union`. It became a cite there (347), on the sentence on what the letter asks.
- `cal.1963-03-30.china-polemic` (the CPSU letter of Mar. 30) is the letter handed to Zhou and Deng on Apr. 2, `cal.1963-04-02.china-leadership`. Its content went there by `add-words` (349): five points for the talks, an invitation to Mao, and Zhou's answer that Mao cannot go, for his health. Mao's name tag was added there.
- `cal.1963-04-08.china-four-cleanups` (Mao hears the Hebei committee) is the same stop at Tianjin as `cal.1963-04-08.china-leadership-6`, by ruling 114. Mao's question on the branch secretaries went there by `add-words` (296).
- `cal.1963-06-18.china-polemic-2` (the CPSU statement of June 18) is `cal.1963-06-18.soviet-union`. Its one new point, that the Chinese letter distorts the Moscow Declaration and Statement, went there by `add-words` (350).
- `cal.1963-07-07.china-polemic` (the Peking rally for the five expelled) is `cal.1963-07-07.china-leadership-4`, Chen Yi's speech at that rally. It became a cite there (351), on the date.

The default taken for two of these: a letter dated one day and handed over on another is one event. Where the tree already enters the handing-over, the letter's content goes into that entry.

Dates corrected:

- `cal.1963-02.china-four-cleanups`, the Jiangsu report. Page 297 has it at the end of February (2月底), after the Jiangsu leaders came home from the February conference. `when` is now "Feb., end", and `at` is now after Feb. 28.
- `cal.1963-02.china-four-cleanups-5`, the Hunan deaths. Page 302 counts them to the end of February. `when` is now "Feb., end", and `at` is now after Feb. 28.
- `cal.1963-10.china-four-cleanups` and `-2`. Page 308 dates the second batch of pilots "autumn and winter of 1963" (1963年秋冬), not October. Each is now dated '1963', with `when` "1963, fall–winter" and `at` before 1963-09. Their ids are left as claimed, since an id is never changed. The words "Autumn and winter:" were taken out of the first one's line, since `when` now carries them.

Checks added to new entries:

- `cal.1963-06-18.china-polemic` (Khrushchev at the plenum): a Check on the day of the speech, since `cal.1963-06-21.soviet-union` has Khrushchev speak on the day of the resolution.
- `cal.1963-07-05.china-polemic` (the Chinese second statement): a Check whether it is the statement the radio broadcast at midnight, `cal.1963-07-04.china-leadership-8`.

## Changes to the cites

The reader's 91 cites carried no `on:`, so each stood for the whole line. Most lines hold much that the book does not say. Each cite now has the `on:` of the part the page bears out, unless the page bears out the whole line.

Kept whole, because the page bears out the whole line: 01-07 soviet-union, 02-20-4, 03-01-4, 04-04, 05-08-3, 05-09-8, 06-06 china, 06-21 china, 07-04-5, 07-09 soviet-union, 07-10, 08-02, 10-05-2, 11-04-3.

Given an `on:` (the page in brackets): 01-04 (345), 01-09-3 (343), 01-11-6 (346), 01-16 berlin-and-vienna (346), 01-18 soviet-union (346), 01-27-2 (347), 02-11 (pinpoint now 294–295), 02-12-3 (295), 02-20-2 (pinpoint now 294–295), 02-23-2 (348; two cites, the polemic clauses and "The sky will not fall"), 02-25 (295), 02-25-2 (301), 02-27-2 (348), 02-28 (295), 03-08-4 (348), 03-08-3 (pinpoint now 348–349, on "the open polemic held back from Mar. 9"), 03 china-leadership-6 (pinpoint now 311–312), 03-23-4 (296), 04-10 (296, on the date only), 04-17 (349), 04-25 (296), 05-07 (298), 05-10 (299), 05-10-4 (pinpoint now 296), 05-18 (299), 05-20-5 (299–300), 05-22 (pinpoint now 349), 05-29-2 (301), 06-14 (350), 06-17-3 (350), 06-21 soviet-union (350), 07-01-4 (350), 07-06-2 (352), 07-10-3 (352), 07-15-4 (352), 07-19 (pinpoint now 352–353), 07-20-3 (pinpoint now 352–353), 07-20-5 (353), 07-20-6 (358), 07-21 (353–354), 07-25 testing (355–356), 07-30 (307), 07-31 china (357), 09-06 (302), 09-06-5 (358), 09-09 (304; two cites), 09-13-3, 09-26-4, 10-22-2, 11-19 and 12-12-5 (359; the commentary and its title), 09-19 (308), 10-25 (303), 10-31-6 (303; two cites), 11-01-3 (303, on the place only), 11-14-2 (303), 11 china-leadership-3 (309), 12-14-4 (304), 01-22 testing (355), 06-20 testing (337–338), 07-02 testing (356), 07-15 testing-2 (357), 02 china-leadership-2 (344).

Cites taken out, because the page does not bear out the entry's act:

- 01-07 china-leadership-5. Yang Shangkun's reading of *Pravda* is not in the book.
- 01-17 china-leadership-3. The Politburo meeting is not in the book. Khrushchev's naming of China went to 01-16 instead.
- 02-23 china-leadership. The Standing Committee meeting is not in the book. The letter it discussed went to 02-22 soviet-union.
- 03-09 china. The book does not give the entry's words. The reply's content went in by `add-words` (348–349): talks welcomed, the proposals of Apr. 7, 1962 renewed, public answers held back with the right to reply kept.
- 04-02. Replaced by the `add-words` described above.
- 05-02-8. The book has Peng Zhen draft the comment and Mao revise it. The reader's Check stays.
- 07-01 china-leadership. The book does not give Zhou's words. Its own item went in by `add-words` (307): Li Fuchun brings the two views of the plan conference to the Politburo, and Mao decides on three more years of adjustment. Li Fuchun and Mao were named and tagged.
- 07-05 china. The book has the delegation reach Moscow July 5 and the talks open July 6. A Check says so. The cite moved to the flight, `cal.1963-07-05.china-leadership-4`, on its arrival sentence.
- 07-14 china-leadership. The cite moved to the Open Letter itself, `cal.1963-07-14.soviet-union` (352).
- 08-04. Mao's words in the book (304) differ from the entry's. They went in by `add-words`: a third of the production teams are still in the enemy's hands. The book prints the visitor's name 藏厚雄人, which is Kurahara.
- 08-10 china-leadership (Zhou and Shermarke). The book's item of Aug. 10 is the "Observer" article, a different act. It waits for a reader, below.
- 10-02. The book gives other words to Balluku (304). They went in by `add-words`.
- 11-16-3. The book does not have the morning comment. A Check instead: the book has Mao write the instruction on Nov. 15 (304).

Words added to tree entries by `add-words`, each with its page: 01-16 berlin-and-vienna (Khrushchev names China; 346); 01-18 soviet-union (Wu welcomes an end to attacks and asks for an early conference; the chair's protest; 346); 02-25 (Mao's words on three jin of pork; 295); 02-28 (the "black wind"; 295); 03 china-leadership-6 (Gao Yangwen leads the team, some fifty strong; 312; tagged); 03-23-4 (Mao's heading for the Xiyang material; 296); 05-22 (the "three conciliations and one less"; 313); 06-14-2 (the occasion, Handan with Lin Tie; 304); 07-06-2 (the five points of procedure; 352); 07-30 (Deng conveys three more years of adjustment; 307); 09-06 (Deng Xiaoping and Tan Zhenlin preside, Tian Jiaying writes; 302; both tagged); 09-09 (the base to rely on; 304); 09-19 (the Soviet debt; the plan from 1966; 308).

Other ops:

- `cal.1963-06-14.china-leadership-2` has an `edit` of its note on base 010ab8f1. The edit settles "Check: the occasion", since page 304 gives it. The place is set to Handan, and Lin Tie is named and tagged.
- `cal.1963-11-04.china-leadership-3`: the place is set to Shanghai, from the page in the note.
- `cal.1963-07-04.china-leadership-9` (Deng drafts the reply) now follows the new `cal.1963-07-04.china-polemic` (the CPSU statement it answers).
- New Checks: 11-01-3 (the book has Liu Shaoqi report to Mao at Shanghai on Nov. 1, and Deng revise after) and 05-08-3 (the book has the two Hunan reports issued with four documents of *Zhongnan tongxun* under one comment).
- The reader's seven Checks stay. The Baiyin one was reworded to give Dikötter's page.

## What the merger must do

- Merge the patch with `./bib merge --auto`. The edit on `cal.1963-06-14.china-leadership-2` takes base 010ab8f1. If the entry has changed since, refresh the base.
- Keep every same-day and same-month warning (`./bib resolve ID --take keep`). None is a duplicate; each is another act. The entries are 01-14, 02-08, 02-25, 03-07 and 03-15 china-four-cleanups; 02 china-four-cleanups and its -3, -4 and -5; 05 china-four-cleanups and -2; 06-18, 06-30, 07-04, 07-05 and 10-25 china-polemic; 10 china-four-cleanups and -2 (now dated 1963); and 1963 china-economy.
- Nothing is left to combine. The six duplicates were folded in before the merge.

## Passed over, tested against R18

Every row of the reader's table gives the ground "another reader's dates". That is not an R18 ground. So each row was checked for whether another run read the page.

- Pp. 291 and 292–293 fall in the v5-1962 run's pages (246–293). That run covers them.
- Pp. 304–305, 310–312, 314–323 and 359–362 were read by the v5-1964-65 run. That run covers them.
- Pp. 306–307 (the 1962 urban work conference and the urban directive of Oct. 6, 1962), 332–341 and 343–345 (the 1962 items), and 357–358 (the fifteen-man commission of Nov. 1962) were read by no other run. They wait for a Sonnet reader.

## Waiting for a Sonnet reader

The audit makes no first reading. These items stand on the pages the reader was given, or on pages no run has read. They go to a Sonnet reader first, then to an Opus audit.

On the reader's pages, neither entered nor listed:

- 289: May 1965, Mao revisits Jinggangshan.
- 290: the 1960 rural three-anti and rectification; the Center's directive of Nov. 1961 on rural socialist education; Mao's "a third not in our hands" of autumn–winter 1960.
- 294: Hebei begins the "four clean-ups" in mid-February 1963; Baoding sums up its steps.
- 297: Jiang Weiqing and Liu Shunyuan tell the Jiangsu standing committee to go steadily (after the February conference).
- 299: Mao settles the First Ten Points on May 10, and speaks the evening of May 11, if the tree lacks them.
- 301: Liu Shaoqi, back at Kunming in May, reads and approves the Ten Points.
- 302–303: Deng Xiaoping on the last day of the September conference; Tian Jiaying criticized for a remark on the First Ten Points.
- 307: first-quarter 1963 growth and a fiscal surplus of over a billion. The State Planning Commission's early-1963 draft of the Third Five-Year Plan may be `cal.1963.china-leadership-20`; if so, it is a cite there.
- 308: by mid-1963 the three main cuts are done.
- 309: Wang Guangmei asks Liu for advice before Taoyuan, Nov. 1963 (perhaps `cal.1963.china-leadership-11`); the Tanzhou work group's summary of 1961.
- 312: June 1966, the Gansu committee's report on Baiyin; June 23, 1966, the Center forwards it.
- 342–343: Mao to the Japanese party leaders on Togliatti; Mao's 69th birthday and his poem "Dong yun" of Dec. 26, 1962; Mao hears Liu Xiao, Wu Xiuquan and Zhao Yimin at Hangzhou; Kang Sheng's doggerel.
- 347: the joint statement of Ho Chi Minh and Novotný; Ho's mediation; the Chinese answer.
- 349: Chen Boda's memorandum, not sent, April 1963.
- 353: the CPSU Presidium's banquet of July 20, where Deng invites Khrushchev to Peking.
- 354: Mao after the talks, on handling the contradiction.
- 357: the *Renmin ribao* editorial of Aug. 2; the "Observer" article of Aug. 10; Chen Yi's "trousers" remark.
- 358: Mao's poem "Niannujiao: niao'er wenda", autumn 1965; the records of the talks sent to cadres.
- 360: early 1963, the Chinese call for a world conference and Khrushchev's refusal.
- 361: end of 1963, the CPSU's internal paper on Mao's cult.

On pages no run has read: the 1962 items of pp. 306–307, 332–341 and 343–345 (listed in the book-check file's "Passed over" table, with the further items on Ili and Tacheng, Wang Bingnan and Cabot, Zhou and Chervonenko of Oct. 8, Zhou at Pyongyang Oct. 21, the Cuba statement and rally, Chen Yi's note of Nov. 1, and the late-1962 congresses); p. 331; and the 1963 part of the chronology (大事記, pp. 515–526), which the v5-1964-65 run read for 1964–65 only.

## Persons named with no name key

- Balluku, Beqir (Albanian Defense Minister; `cal.1963-10-02.china-leadership`).
- Wilcox, V. G. (general secretary of the New Zealand Communist Party; `cal.1963-05-22.china-leadership`; the tree's `wilcox-francis-o` is another man).
- Williams 威廉斯 (chairman of the New Zealand Communist Party; `cal.1963-09-09.china-leadership`; his given name is still to be found).
- Burlatsky, Fedor M. (`cal.1963-07-14.soviet-union`).
- Liu Shunyuan 刘顺元 (Jiangsu secretary; p. 297, waiting).
- Wu Chen 吴臣 and Su Changji (Taoyuan; p. 310, read by the v5-1964-65 run).

## Works

The footnotes on the pages reread cite Wu Lengxi, *Shinian lunzhan*, in another edition (card `w.lengxi-shinian-lunzhan-1956-1966`). No work without a card was found.
