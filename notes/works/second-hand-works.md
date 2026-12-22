# Works the calendar cites through another work, without a card

Counted by script on Dec. 22, 2026 (`tools/works/second_hand.py`). The list is `notes/works/second-hand-works.tsv`, a row a work. The count changed no entry and no card; the cards came after (below).

**How many.** The calendar cites 967 works through another work that have no card. It cites them 2,269 times, in 1,757 entries. Another 229 works seem to have a card already under another form; the list names the card, and a reader should confirm it.

| | Books | Articles | Chapters | Theses | All |
|---|---|---|---|---|---|
| All languages | 569 | 307 | 89 | 2 | 967 |

By language: English 572, Chinese 359, Vietnamese 14, Russian 10, French 8, German 4.

**The cards.** Every work whose title is known gets a card, with the parts the cites give; a part no cite gives is left out, and no part is guessed. `tools/works/second_hand_cards.py` wrote 831 cards on Dec. 22, 2026: 465 books, 281 articles, 83 chapters and 2 theses. `notes/works/second-hand-cards.tsv` says which card is whose, and what each would still take. The other 136 works have no new card; `notes/works/second-hand-left.tsv` gives the reason for each: 100 rows are faulty or are no published work, 21 works seem to have a card, and 15 have no title.

Of the 831 cards, 509 lack nothing the script looks for. The others would still take:

- the author's given name: 141. The cites give the surname alone;
- the year: 124 (tagged `lacks:year`). An undated card is written whole ("Watters, *Down to Now*");
- the characters of a Chinese title: 56. These must come from a source that prints them;
- the author of an article or a chapter: 52;
- the pinyin of a Chinese title the cites give in English alone: 8;
- the English of a title: 3.

The English of the other Chinese, Vietnamese and Russian titles is our own translation (`notes/works/second-hand-english.tsv`). The pinyin of a title the cites give in characters alone was made by script. The place is given on 62 cards and the publisher on 111.

**The links.** `tools/works/second_hand_links.py` turns the cites into links to these cards. It has been run dry only: it would link 1,621 cites of 735 works, in 1,386 entries, and leave 211. `notes/works/second-hand-links-sample.md` shows 40 of the changes.

**The 20 cited most.**

1. *Chongqing wudou dashiji* 重慶武鬥大事記: 74
2. He Shu, *Wei Mao zhuxi er zhan* 為毛主席而戰: 74
3. *Wu Faxian huiyilu* 吳法憲回憶錄: 37
4. Whitehead, *Attack on Terror*: 26
5. Gerold Frank, *An American Death*: 25
6. Raines, *My Soul Is Rested*: 24
7. Sun Yancheng, 「血統論」和大興「八三一事件」 (article): 22
8. Liang Zhiyuan, "Guanyu 'tezhong anjian' de huibao" 關於「特種案件」的彙報 (article): 20
9. Wang Youqin, 恐怖的紅八月 (article): 18
10. *CQ Almanac*, 1967: 18
11. Charles Fager, *Selma 1965*: 18
12. Bu Weihua, 清華附中紅衛兵成立的前前後後 (article): 14
13. Li Xuefeng, 我所知道的文革發動內情 (chapter): 14
14. Watters, *Down to Now*: 13
15. Sellers, *The River of No Return*: 13
16. Han Shangyu, ed., *Wenge xiyuan lu* 文革洗冤錄: 13
17. Ru Qi, "Zhizuo riji (1967–1968)" 支左日記 (article): 12
18. Joanne Grant, ed., *Black Protest*: 12
19. Stokes, *Report*: 12
20. Cheng Guang, *Xinling de duihua* 心靈的對話: 12

**Your six examples.** All six are in the list. The atlas of natural disasters seems to have a card already (`w.zhongguo-zhongda-ziran-zaihai`). Shuai Hao's piece on Moutai is an online post, so it has a row but is not counted as a work; 8 online posts have rows.

**What is not counted as a work.** Telegrams and letters (6,450 cites), speeches, memoranda and other records (3,702), archive files (3,687), newspaper and magazine items (3,648), interviews (1,361), papers of Congress, courts and government (523), telephone recordings (447) and smaller kinds.

**What the script cannot tell.** 152 rows are marked "?". Most are short cites with no year, or titled pieces with no journal named.

**How far to trust it.** The last 40 rows drawn at random and read by eye had 5 with a fault; four of the five were then corrected. Four earlier draws of 40 had 3, 7, 4 and 4, and the script was corrected after each. Expect about one row in ten to have a fault: a part missing, a wrong kind, or one work on two rows. Three rows carry a wrong title because the calendar's own cite is damaged (Goulden, Valenti, Wilmore).
