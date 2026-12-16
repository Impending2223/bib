# Audit of run waiting-other-13 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-13.yaml`, corrected in place. `patch-check`: 0 errors, 107 warnings. The warnings are "one event?" and "a duplicate of ...?" notices; they are settled under "For the merger". The patch now holds 69 new entries: the reader's 67 and two made by splits (`cal.1963-10-06.algeria-2`, `cal.1963-10-07.china-foreign-15`, both claimed in the ledger). It also holds 2 `cite`, 1 `variant` and 1 `add-words` on tree entries. The held file `inbox/held/2026-12-10-cuhk-waiting-other-13-held.yaml` is rewritten: 15 ops, all on entries of runs 6, 10 and 12 or pointing at them.

## What was read

- Every *Renmin ribao* page the run cites, read again at cn.govopendata.com: Sept. 3, 1963, p. 6; Sept. 4, p. 3; Sept. 29, p. 3; Oct. 1, p. 4; Oct. 4, p. 1; Oct. 6, pp. 2, 5 and 6; Oct. 7, pp. 1 and 3; Oct. 8, pp. 1, 2 and 3. On Oct. 8, p. 3 the page was fetched whole, so the two items left to run waiting-other-15 came with it; nothing from them is used here or listed.
- The tree's entries the patch touches (`./bib show`): the special NSC session of Oct. 2 (`cal.1963-10-02.vietnam-force-levels`) and the White House statement after it (`-2`), the Honduran coup (`cal.1963-10-03.latin-america`), Chen Yi's dinner for the Algerians at Shanghai (`cal.1963-10-07.china-leadership-5`), Zhou and Chen Yi's talks with the Algerian delegation (`cal.1963-10-03.china-leadership-2`), the doctors received on Aug. 7 (`cal.1963-08-07.china-leadership-2`), the Secretariat's Party groups of Sept. 5 (`cal.1963-09-05.vietnam-hanoi`), and the tree's entries of Oct. 7.
- The patches of runs waiting-other-6 to -12 for the same entries and days.
- The reader's note, its dating file and the held ops.
- Rulings 77 as amended Dec. 10, 114 as amended Dec. 10, 156 and 172, and ruling 54 (Tibetan and Mongol names).

## Runs 6 to 12: bases and ids

- Run waiting-other-6 is now merged (commit 66b2d60a); the brief has it queued. Runs 7 to 12 are still in `inbox/`.
- The patch has no `edit` and takes no base.
- No added id is one runs 6 to 12 add. No op in the patch names an entry those runs add, as a link, a `part_of` or a `follows`; such links are in the held file.
- Run 10 adds a `cite` with `on:` ("Honduras. The army ousts Villeda Morales; López Arellano takes power.") on `cal.1963-10-03.latin-america`; this patch adds words after "López Arellano takes power." Both are additive, and the words of run 10's `on:` stay whole either way, so the order of merging does not matter. Run 10 also cites the same page twice on `cal.1963-10-02.vietnam-force-levels-2`; this patch does not touch that entry.
- The `add-words` on `cal.1963-10-03.china-leadership-2` (the Algerian delegation's three members) stays held: run 6 wrote the words it hangs on. With run 6 merged it can go in now (see "After the merges").

## The tree ops

- The special NSC session of Oct. 2 (`cal.1963-10-02.vietnam-force-levels`). The paper (Oct. 6, 1963, 5) says the statement Salinger read was adopted at a special session of the NSC on the afternoon of the 2nd (二日下午), called at short notice (临时决定召集), McNamara and Taylor having come back that morning (当天清晨). The tree has 6 p.m., from FRUS, the President's log and the tape, and keeps it. The reader's `check` is now a `variant` on the time (R41): the paper's afternoon, its words quoted. The reader's `cite` had `on:` the session itself ("The 519th NSC, the Cabinet Room."); the paper does not number the session or name the room. It now has `on:` "Kennedy approves the public statement of policy.", which the paper bears out.
- The Honduran coup (`cal.1963-10-03.latin-america`). The page (Oct. 6, 1963, 5) bears the words out: the officers say they will abolish the security force called the "political army" and end so-called "Communist infiltration". "Alleged" is now the plain quotation, and the words go in after "López Arellano takes power." rather than at the end, after Kennedy's words of Oct. 9.
- Chen Yi's dinner (`cal.1963-10-07.china-leadership-5`). The page (Oct. 8, 1963, 3) has Chen Yi give an informal dinner (便宴) at Shanghai that evening for Ouzegane's delegation. The `cite` holds.

## The citation form (ruling 156)

- The reader's notes were in ruling 156's form. The seed commentary (`cal.1963-10-08.china-agriculture`) now opens with its byline, Commentator 本报评论员.
- The State Council list's "Made public: the paper, Oct. 8, 1963, 2." is now "Made public: [[w.renmin-ribao]], Oct. 8, 1963, 2."

## Sittings under ruling 114 as amended

- Shukuya's press conference, Sept. 28 (`cal.1963-09-28.china-economy`): the parent's line held words of Sugu's speech, and Sugu's and "Yachuan"'s parts shared the words both spoke. The parent now says only who met and where; `-2` is Sugu's speech, the American pressure and the figures (over 1,000 bodies, over 600 firms) with it; `-3` is "Yachuan"'s, the pressure and the account of the exhibition. `-3` follows `-2` by the printed order alone; the reader's Check on that order is taken out, the link saying it.
- The GDR reception (`cal.1963-10-07.china-foreign`, `-2`, `-3`): right as the reader had it.
- Sanmugathasan at Colombo: one speech reported, so one entry. Right.
- The Shenyang rally: its two speeches are reported with no words and stay in its line (the -10 and -12 audits' default).

## Other splits (R17: one act an entry)

- The Algerian press (`cal.1963-10-06.algeria`): the picture magazine's issue and *El Moudjahid*'s article are two publications. The second is now `cal.1963-10-06.algeria-2`.
- The Shanghai arts evening for Lukman (`cal.1963-10-07.china-foreign-14`): Ke Qingshi met the guests of the various countries before it (晚会前，柯庆施市长和各国客人进行了亲切的会见). The meeting is now `cal.1963-10-07.china-foreign-15`, and the evening follows it.
- *The Young Generation* (`cal.1963-10-06.china-propaganda-8`, `-9`): the two stagings stay two entries, but their lines held Zhu Shulan's appraisal of each, which is the review's act, run 10's `cal.1963-10-06.china-propaganda`. The lines are now the stagings alone, dated "By Oct. 6" (最近在北京演出); the appraisals go to run 10's entry by a held `add-words`.
- The National Day telegrams (`cal.1963-10-07.china-foreign-6`): kept as one entry. The page prints them as one Xinhua item of what the Chinese bodies have received, with no sender's day; dozens of entries "By Oct. 7", each a line from the same list, would add nothing the one line does not hold. The reader's Check on the days and the senders stays.

## Errors corrected

- Algiers, Aug. 31: the reception before the opening (`cal.1963-08-31.china-foreign-5`) had an evening band and "evening" in its line, resting only on its coming before the evening opening. Both are out; the Check on the hour stays, and a held `follows` sets it before the opening. The talk in the lounge (`-7`) now carries the evening band, from the dispatch of the 31st (今晚). `-6` loses its Check on the order against run 12's entries; held `follows` ops carry it.
- Algerian acts (`cal.1963-08-29.china-foreign-2`, `cal.1963-08-31.china-foreign-5` to `-11`, `cal.1963-09-28.china-foreign-6` to `-13`): `polity:dz` added.
- The replant (`cal.1963-08-07.china-economy`): "with full success" is "successfully" (成功地); "The patient is not named in this report." is out of the line (R19).
- The Indonesian Communist Party's statement of June 3 (`cal.1963-06-03.indonesia`): the page gives it as the Party's (印度尼西亚共产党在六月三日的声明), not its Central Committee's. Corrected.
- The National Front's resolution of Sept. 6 (`cal.1963-09-06.indonesia`): the page gives the National Front's resolution, not its central committee's, and nothing more. The line is now that act alone; the Party's later call to carry it out moved to the Check, as the place the paper names it.
- The Liaoning Lei Feng decision (`cal.1963-10-07.china-propaganda-2`): the paper gives it as "now" (目前), so `when` is "By Oct. 7".
- The State Council list of Sept. 14 (`cal.1963-09-14.china-organization`): "presidents are named at nine colleges" was wrong. Presidents are named at four (Liu Shuzhou 刘述周 at Shanghai Jiaotong among them) and vice-presidents at seven, ten colleges in all. Liu Daifeng 刘岱峰 is also named a vice-chairman of the Price Commission, and Luo Jun 罗俊 moves from the Foreign Cultural Liaison Commission to the Foreign Languages Publishing and Distribution Bureau. The line is rewritten to about 100 words; the rest of the list stays behind a Check.
- The same entry tagged Liu Jiping as `liu-jiping`, who is Liu Jiping 刘冀平 of the State Council's office. The vice-minister of Education is 刘季平, another man: a new row `liu-jiping-2`, `apart: [liu-jiping]`.
- The Algerian magazine (`cal.1963-10-06.algeria`): the reader named it *Algérie Actualité*. The paper gives only 《阿尔及利亚阿特拉斯》, and nothing cited joins the two. The line now gives the paper's title with an English gloss, and a Check asks for the magazine's own title.
- The Moroccan Communist Party "writes"; the headline says it telegraphs (电贺). Corrected.
- The Buddhist delegation's welcome (`cal.1963-10-07.china-united-front`): the line left out Awang Jiacuo 阿旺嘉措, the first of the three vice-presidents named. Added. He and Galazang 噶喇藏 are Chinese, so their names are plain, not quoted (ruling 77; ruling 54 for Tibetan and Mongol names).
- Wu Lengxi's reception (`cal.1963-10-07.china-propaganda-6`): the note said a Xinhua reception was also in the paper of Oct. 7, p. 2. That item is the manager's arrival (run 12's entry). The sentence is out.
- `cal.1963-10-07.china-foreign-13`: Lukman's office added to the line, so that it gives Indonesia (the polity warning).

## Names

- Rows added to `sources/people.yaml` (ruling 172): `liu-jiping-2`, `li-chaobo`, `xie-beiyi`, `liu-shengbiao`, `deng-cunlun`, `tan-youming`, `liu-daifeng`, `qian-junrui`, `chen-kehan` (the State Council list); `bai-qian`, `huang-da`, `xiao-zuohan`, `he-qingji`, `tan-kaiyun` (the Shenyang rally); `song-jiwen`, `li-gancheng` (Shanghai); `shen-yuan` (the Aeronautical Society); `galazang`. No key is held by a FRUS person or another row; `patch-check`'s register rule passes.
- The reader's rows `josef-hegen`, `lei-runming`, `zhang-jizhong`, `wei-chuantong` and `yu-zhiying` hold: names, characters and polity agree with the pages.
- Tagged with existing keys: `njoto` (Thanat's remark), `abdul-rahman-kiwan` (the former head of the Algerian mission, "Jiwan" 基万; the tree's entries of May to July 1961 and Aug. 1962 name the same man in that office), `han-su-dong` ("Han Xiudong", the Shenyang rally), `yoshida-hosei` ("Jitian Faqing", among the telegrams), `pham-hong`, `li-zheren`, `luo-jun`, `liu-shuzhou`, `zhang-chengzong`, `awang-jiacuo`.
- Ruling 77: "Yachuan Junfu" 押川俊夫 was "Oshikawa" in a line and in the glosses of two notes; "Shukuya" stood in the Names lines, though the register row reads "Sugu Rongyi". Both are now the quoted Pinyin. "Gerald Long" 杰勒尔德·朗 is now "Jiele'erde Lang", with a Check (no Latin form on the page). Bernal 贝尔纳 and Montagu 蒙塔古 are now "Bei'erna" and "Mengtagu", with a Check. The Chilean's name was misread ("Malio Andelesi"); it is "Mali'ao Andeleisi Andelate".
- Vietnamese names in their own forms: Hồ Chí Minh, Hoàng Quốc Việt. The deputy head of the Committee for Cultural Relations with Foreign Countries, 范鸿, is Phạm Hồng, tagged `pham-hong`: the tree's `cal.1963-09-05.vietnam-hanoi`, from the Party's documents, makes Phạm Hồng secretary of that committee's Party group the month before. Run 11 tags a "Fan Hong" 范鸿 (row `fan-hong`), with the Vietnam–China Friendship Association's delegation in Peking in Sept. 1963, perhaps the same man (see "For the merger").
- `cal.1963-10-07.china-leadership-4`: Yu Zhiying 俞志英 is Chinese; the quotation marks are out.
- Left untagged, with `ok:name-untagged`: foreigners known only from characters, in quoted Pinyin with a Check (ruling 77), and the Warabiza troupe's head "Yuantailang" 原太郎, kept in the form runs 10 and 12 give him.

## Defaults taken (for `notes/minor-rulings.md`; the owner may overrule)

- The National Day telegrams that a Xinhua item lists as received are one entry, "By" the item's day, not one entry for each sender. Where it applies: `cal.1963-10-07.china-foreign-6`.
- A meeting with the guests before an arts evening is its own entry, which the evening follows (the -12 audit's default for an evening after a banquet, turned round). Where it applies: `cal.1963-10-07.china-foreign-15`.
- A man known only from characters but named in Latin letters by other entries of the tree, for the same office, is tagged with that row, and his line keeps the quoted Pinyin until a cited authority gives the Latin. Where it applies: "Jiwan" 基万 (`abdul-rahman-kiwan`), `cal.1963-09-28.china-foreign-6`.
- A Vietnamese named in characters by a Chinese source is written in his Vietnamese form where the tree's own sources give a man of that name in that office. Where it applies: Phạm Hồng 范鸿, `cal.1963-10-07.china-foreign-11`.
- Rows are added for Chinese persons named; foreigners known only in quoted Pinyin get no row until their Latin form is found (the reader's practice and the -12 audit's).
- A Chinese source's time that disagrees with the tree's record (FRUS, the President's log, the tape) goes in as a `variant`, not a Check. Where it applies: `cal.1963-10-02.vietnam-force-levels`.

## For the merger

- Merge after runs waiting-other-7 to -12, in any order with them; nothing in this patch depends on their order.
- Every "a duplicate of ...?" flag (48) is a distinct act: `./bib resolve ID --take keep` on each. The tree's entries flagged are those of Aug. 29 and 31, Sept. 28, Oct. 1, 2, 6 and 7 in the china-leadership and china-foreign threads; none is an act this patch adds (the Oct. 7 ones are Yang Shangkun's discussion and swim and Chen Yi's dinner). The flags among the patch's own entries are acts of one day in one thread. No `combine`.
- "One event?" notices (59): read against the page; each pair is two acts.
- Run 11's "Fan Hong" 范鸿 (`fan-hong`, with Tôn Quang Phiệt's delegation at Zhou's luncheon of Sept. 10, 1963) may be Phạm Hồng (`pham-hong`). Settling the two rows is for the session, not this merge.
- Run 12's spelling of the Reuters manager is "Jielerede Lang"; this patch writes "Jiele'erde Lang" (杰 jie, 勒 le, 尔 er, 德 de). One of the two is to be made the other's when both are in.

## After the merges

The held file holds 15 ops. The merger runs them after runs 10 and 12 are merged (run 6 is merged already):

- `cite` of Sept. 4, 1963, 3 on run 12's `cal.1963-08-31.china-foreign` (the opening): merge it. The dispatch of the 1st reports the opening.
- `check` on the same entry, Ben Bella's office: the dispatches of Aug. 31 call him prime minister (总理), the feature of Oct. 7 President. Merge it.
- `add-words` on the same entry, after the end: the 700 Algerians of note, the five ministers and officials named, the diplomats and the African nationalist parties. Merge it.
- `check` on the same entry, the Latin forms of the five names. Merge it.
- `follows` on the same entry, after `cal.1963-08-31.china-foreign-5` (the reception before the ceremony, 在开幕式之前). Merge it.
- `cite` of Sept. 4, 1963, 3 on run 12's `-2` (Ben Bella's speech): merge it.
- `follows` on `-2`, after `-4` (Xiao Fangzhou spoke before Ben Bella, 在本·贝拉讲话之前). Merge it.
- `cite` of Sept. 4, 1963, 3 on run 12's `-3` (Ben Bella's inscription), `on:` the words "Ben Bella 本·贝拉 writes in its guest book": merge it.
- `check` on `-3`: the dispatch of the 31st has him write it at the end of his tour, after the ceremony. Merge it. Then make an `edit` (kind: correct) on the merged `-3`: drop its `part_of` and "At the opening of the Chinese exhibition", since the inscription was not made at the sitting (the -12 audit's default made it a part on the feature's words alone).
- `follows` on `-3`, after this patch's `cal.1963-08-31.china-foreign-6` (the tour; 在参观完毕时). Merge it.
- `cite` of Sept. 4, 1963, 3 on run 12's `-4` (Xiao Fangzhou's speech): merge it.
- `follows` on this patch's `cal.1963-08-31.china-foreign-6` (the tour), after run 12's opening (开幕式结束后). Merge it.
- `add-words` on `cal.1963-10-03.china-leadership-2`, after "and the delegation's three members.": the three Algerians' names and posts from Oct. 4, 1963, 1, checked against the page. Run 6 wrote those words and is merged, so merge it now.
- `check` on the same entry, the three names in Latin letters. Merge it with the `add-words`.
- `add-words` on run 10's `cal.1963-10-06.china-propaganda` (Zhu Shulan's review), after the end: the review's appraisal of the two stagings. Merge it.
- Not in the held file: run 12's opening (`cal.1963-08-31.china-foreign`) has no time. The dispatches give the evening (昨晚, 今晚). After run 12 merges, an `edit` gives it `time_range` 1963-08-31T19:00Z to 22:00Z, `time_band: evening`, `time_zone: Africa/Algiers`, as this patch's entries of that evening have.

## Works with no card

None.

## Waiting for a Sonnet reader

- *Renmin ribao*, Oct. 6, 1963, p. 2, the reporters' visit to the Japanese exhibition: the commemorations in Japan of the 1,200th anniversary of Jianzhen's death, opened in May 1963 by the Zenshinza's play 《天平之甍》; the Japanese technicians' words to the reporters (中山好彦, 高桥康夫, 鲋子田, 松尾藤男) and their offer of their techniques.
- *Renmin ribao*, Oct. 6, 1963, p. 5: McNamara and Taylor's return to Washington early on Oct. 2 (当天清晨), as the paper gives it.
- *Renmin ribao*, Oct. 7, 1963, p. 3, Cheng Liangping's feature: another Algerian visitor's words that China is Algeria's true friend; a visitor's "Forward, great Chinese people!" in the guest book; a worker's family of six buying six copies of the fourth volume of Mao's works.
- *Renmin ribao*, Oct. 8, 1963, p. 3: Chen Yi and the Algerians on the roof of the Shanghai Mansions before the dinner (便宴前), and Cao Diqiu 曹荻秋 at the dinner (the tree's `cal.1963-10-07.china-leadership-5`); the senders named in the National Day telegrams item.
- The R26b passed-over log for the pages of this run (Oct. 7, 1963, p. 1; Oct. 8, 1963, pp. 1 and 2, the Liaoning report's items among them): the reader wrote none for Oct. 1963.
- The reader's list, less what run waiting-other-15 now holds (Oct. 8, 1963, pp. 4 to 6, and the two p. 3 items): Oct. 9 to 31, 1963; May and June 1964; July 14–15, 1964; Sept. 25 to Oct. 4, 1964; Nov. 16–18, 1964; the DRV trade unions' communique of Mar. 12, 1964; the *PLA Daily* editorial of Nov. 18, 1964; *Renmin ribao*, Mar. 12, 1964, p. 3.
