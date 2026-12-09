# Audit of run v5-1964-65g (Qian Xiangli, *Lishi de bianju*, vol. 5)

Opus audit, Dec. 9, 2026. Patch: `inbox/2026-12-09-cuhk-v5-1964-65g.yaml`. `./bib patch-check`: 0 errors, 27 warnings (all same-month or same-year notices; see "For the merger").

## What was read

Every assigned page was read as a page image, footnotes included: Qian 419–422, 424–428, 430–432, 439, 441, 444, 446–449, 453, 455, 463–465, 468–470, 474–477. *Mao Zedong waijiao wenxuan* 470–476 (the Montgomery talks) and 505–509, 513–517. *Zhou Enlai waijiao huodong dashiji* 445–446, 456–457, the pages the reader cited. Run h's patch and run e's merged entries were checked against every op of g.

## What the audit changed

Entries taken out of the patch (their ledger claims dropped):

- `cal.1965-12.china-luo-ruiqing` (He Long told "Xiao's backer is Luo"). The tree has the event: `cal.1965-11-30.china-leadership-14`. Qian (421) says "the meeting's chairman" told He Long, after the Military Commission's offices criticized Xiao Xiangrong; the tree has Yang Chengwu chairing that meeting. The entry's place (Shanghai) and its source (n.28) were wrong: n.28 is Hao Zhiping on He Long's notice and maps. Qian 421–422 is now cited on the Nov. 30 entry, and He Long's answer added to its line.
- `cal.1964.china-third-front-3` (Mao on the enemy's routes, 465 n.61). Run h has the same item as `cal.1964.china-mao-7`.
- `cal.1962-08.china-nuclear-diplomacy` (the Soviet answer on non-proliferation). The tree has the event: `cal.1962-08.china` (Moscow tells Peking it has agreed to the American proposal). Qian 446 is cited there. The old note also named Rusk, who is not in the line.

Cites taken out as doubled or wrong:

- Already in the tree: 421 on `cal.1965-12-08.china-leadership`; Liu's "hard to believe" (the tree's `cal.1965-12.china-leadership-12`); 422 on `cal.1965-12-11.china-leadership-2`; 430 on `cal.1964-05.china-leadership-4` and `cal.1965-11-26.china-leadership-7`; 431 on `cal.1965-12.china-leadership-15`; 432 on `cal.1966-03-18.china-leadership-3`.
- Already merged from run e: 439 n.11 on `cal.1963-06-21.china`; 447 on `cal.1963-05-17.china`.
- On the wrong entry: 446 on `cal.1963-04.china`. The Joint Chiefs' report is `cal.1963-04.china-nuclear-diplomacy`, which already cites 446.
- On the wrong talk: 468 n.73 and 469 n.78 on July 10, 1964. Both notes cite *Waijiao wenxuan* 514 and 516, which print Mao's talk of Jan. 17, 1964 with Anna Louise Strong and others. They are moved to `cal.1964-01-17.china-leadership`.
- Not supported by the note: 455 n.37 on July 10 (the note cites 507–508; July 10 starts at the foot of 508); 453 n.33 on Bogor, Apr. 20 (the note cites 445 and 457 only).

Added or changed:

- `cal.1964-01-17.china-leadership`: cite *Waijiao wenxuan* 513–517; add the words "ten fingers on ten fleas" (514), with Qian 469 n.78; Qian 468 n.73 on "havoc in heaven"; a Check that the *Waijiao wenxuan* printed an extract in 1994, before the 2013 the note gives.
- `cal.1963-09-27.china-leadership`: add the two intermediate zones and "control and counter-control" from *Waijiao wenxuan* 506–507, with Qian 455 n.37. The date variant's witness is now the *Waijiao wenxuan* (507 prints Sept. 28, 1963 at the end of the extract). Qian gives no day; he says only "from the end of 1963". A Check on Made public (1994, before the 1997 in the note).
- `cal.1964-01-05.china-leadership`: cite *Waijiao wenxuan* 507–508 and Qian 455 n.37 on the zones; a Check on Made public (1994, before 2003).
- `cal.1964-07-10.china-leadership-3`: add the zones from *Waijiao wenxuan* 508–509.
- `cal.1961-09-24.china-leadership` (Mao to Montgomery): the reader's Check taken out. Qian 476 says only that Mao saw this "at the time"; n.88 cites *Waijiao wenxuan* 476, which is the talk of Sept. 24, 1961 (its heading is on 475). The cites stand: *Waijiao wenxuan* 475–476 and Qian 476 n.88, now placed on the nuclear sentence.
- The Dec. 10/11 variant on `cal.1965-12-11.china-leadership-2` is kept. Qian (422) has the Center call Luo on Dec. 10 and Luo fly at once; the tree has him fly on the 11th, as Pu Weihua (told on the 10th, in Shanghai on the 11th).
- `cal.1965-12-08.china-luo-ruiqing` (Liu and Wang Guangmei at He Long's): a single time replaced by the evening range of Peking time (`time_range` 11:00–14:00Z, `time_band: evening`, `time_zone: Asia/Shanghai`); `follows` the meeting's entry; Made public added (Qian, 2008).
- `cal.1965-12.china-luo-ruiqing-2` (Zhu De to Kang Keqing): Made public added.
- `cal.1963.china-center-3`: the pointer to run e's June 1963 calls is now a link, `[[cal.1963-06.china-center]]`.
- `cal.1963-07.china-nuclear-diplomacy-2` (Khrushchev to Harriman): a Check that the post-dinner talk of July 26 (FRUS 1961–63, V, doc. 339) has China, and a pointer to `cal.1963-07.testing-3`.
- `cal.1963-09.china-nuclear-diplomacy-3` (Robert Johnson's study): characters for his name taken out (they render the English name); tag `name:johnson-robert-h`; a pointer to his 1962 papers, `cal.1962-09.china`; a Check that he is Robert H. Johnson of the Policy Planning Council.
- `cal.1964.china-polemic-2`: the line keeps only the Center's estimate. Mao's questions to his guests (468 n.75) go to a Sonnet reader.
- `cal.1964.china-polemic-3` (the five coups): the Check now names the Central Work Conference of May 15 to June 17, 1964, and the talks of June 8 and June 16 as the likely occasions. Run e's merged Check on `cal.1964-06-08.china-leadership` already notes the five coups.
- Wu Lengxi's book is now cited by its card, `w.lengxi-shinian-lunzhan-1956-1966`, under "To check" in the four entries that rest on it.

The two summing-up entries, and run e's third doubled entry. Run e was merged while this audit ran, so all three are now in the tree. The patch deletes them, with bases:

- `cal.1963-12.china-polemic` ("several times, from the end of 1963", the intermediate zone). Qian's n.37 cites *Waijiao wenxuan* 507–508, which print Mao's speech of Sept. 28, 1963 and his talk of Jan. 5, 1964; 508–509 add the talk of July 10, 1964. All three talks are in the tree. A run of talks is not one event (R17; ruling 114).
- `cal.1965.china-foreign` (Zhou's four sentences, "on several occasions in 1965"). The talks are Karachi, Apr. 2 (dashiji 445), Bogor, Apr. 20, and Guangzhou, May 28 (dashiji 456–457). All three are in the tree, and the May 28 entry has Zhou repeat the four sentences of Bogor. Qian 453 n.33 is cited on Apr. 2 and May 28.
- `cal.1964.china-foreign` ("havoc in heaven", Qian 468 n.73). These are Mao's words of Jan. 17, 1964 (*Waijiao wenxuan* 516), already in `cal.1964-01-17.china-leadership`, unit 4.

No link in the tree points to any of the three.

## For the merger

- Keep every new entry. The 27 warnings are same-month and same-year notices; none is the same event. Answer each "duplicate?" with `./bib resolve ID --take keep`. Checked pairs: the Shanghai acquaintance against Wang Dongxing's report (`cal.1965-12.china-leadership-27`); Jiang Qing's uniform and Luo's thirteen posts against Lin's sick leave (`cal.1965.china-leadership-37`); Lin's notes against Li Fuchun's plan and Tian Jiaying (`cal.1963.china-center`, `-2`, `cal.1963.china-leadership-28`); Chiang's pressing of Kennedy against the 1962 entries on Taipei's plans and Chiang's public words; Khrushchev to Harriman against Kennedy's cabinet remark; Johnson's study against Chiang Ching-kuo and McCone; the leaders' weighing of war against Khrushchev's "sacred" border; the 1969 forces count against the other 1969 entries; the three 1964 polemic entries against each other; the Dec. 8 evening visit against the meeting (it `follows` the meeting).
- The three `delete` ops remove entries that carry `conflict:` blocks of kind duplicate from run e's merge. If the merge refuses a delete for that reason, settle the block with `./bib resolve ID --take keep` and then delete. `cal.1964.china-foreign-2` keeps its own duplicate block, which names `cal.1964.china-foreign` among others; resolve it with `--take keep` after the delete.
- Run h (still under audit) cites Qian 469 n.78 on `cal.1962-10-05.vietnam-hanoi` and adds a Check there. n.78 cites *Waijiao wenxuan* 514, which is the Jan. 17, 1964 talk. That cite belongs on `cal.1964-01-17.china-leadership`, where this patch puts it; h's auditor should take it out of h.

## Items for a Sonnet reader (first reading needed)

1. Qian 421 n.28: by Hao Zhiping's account, He Long did not know the meeting's subject and took maps, expecting military business (Luo Diandian, *Hongse jiazu dang'an*, 190). Compare `cal.1965-12-07.china-leadership-2` (Mao's notes summoning those to attend).
2. Qian 424: Mao's letter to Lin Biao copying Cao Cao's poem on the tortoise, against Lin's use of morphine, and Fu Lianzhang's report on page 424; the year and day to find.
3. Qian 431 n.33: Li Xuefeng's account of Mao's rule that no troops move without the Military Commission chairman's signature (Zhang Hua and Su Caiqing, eds., *Huishou "wenge"*, 605). The rule is an act; Li's words are its source.
4. Qian 447: which speech or paper carried Khrushchev's public word of June 1963 on an American envoy; the entry `cal.1963-06.china-nuclear-diplomacy` waits on it.
5. Qian 449: the second State Department report the page names in support of Johnson's study.
6. Qian 468 n.75: Mao's questions to foreign guests in 1964 on whether the Soviet Union will go to war (Wu Lengxi, 826).
7. Qian 469: Mao's words, with no note, that America will learn France's lesson after three years in Vietnam; the day and the talk.
8. Qian 425 (the Beidaihe item on ranks) and 444 (the 1961 American intelligence judgment): search the tree first; enter if absent.

## Persons with no name key

Seen in the entries of this patch: Donald Chamberlain (CIA). Form for `sources/people.yaml`: `chamberlain-donald: {name: Donald Chamberlain}`. The tree's Hao Zhiping 郝治平 (Luo's wife, in `cal.1966-03-18.china-leadership-3`) also has none: `hao-zhiping: {name: Hao Zhiping, chars: 郝治平, polity: prc}`. Zhai Yunying (run h) has a key. Kang Keqing, Wang Guangmei, Xiao Xiangrong, Li Jingquan and Robert H. Johnson have keys.

## Works without a card

Luo Diandian, *Hongse jiazu dang'an* (1999); Zhang Shaoshu, *Diyu? Youhu?*; Liao Hansheng, *Liao Hansheng huiyilu* (1993); Zhang Hua and Su Caiqing, eds., *Huishou "wenge"* (2000); Bo Yibo's article in *Dang de wenxian*, 1998, no. 4. No card was made.
