# Audit of the run waiting-jin-4

The run read *Chen Yun wenji* III, 271–338, 352–66, 372–74 and 380–406, and five pages of Jin, *Chen Yun zhuan* III, against the tree. This audit (Opus, Dec. 10, 2026) read again every page the run cites, corrected the patch in place, rewrote the held file, wrote one new held subentry and claimed its id, and added two register rows. R0 was read first. Rulings touched: 114 as amended Dec. 10 (a speech at a meeting is a part of it), with the owner's word of tonight (a sitting with only one speech reported is one entry, not a parent with one part); 172 (register rows).

## What I read again

- *Wenji* III, 271–338, 348–66, 372–74, 380–406, notes included, and the contents pages (PDF 6–10). The offset is right: printed page + 12.
- Jin III, 1245–47, 1258, 1267, 1272, 1280 (printed page − 1001 in the vol. III file).
- Bo Yibo: the Drive file titled "(上) -- 2011", front and back. It opens at p. 567 with chapter 22 and ends at p. 1298 with the afterword dated June 1, 1993. It is the 1993 second volume; "2011" is the date of the scan. The reader is right that the Drive holds the 1991–93 text.

## The patch after the audit

`./bib patch-check inbox/2026-12-10-cuhk-waiting-jin-4.yaml`: 0 errors, 0 warnings. No op takes a base on, or names, an entry that jin-2 or jin-3 adds, edits or adds words to. Those ops are in the held file. Ledger: claimed `cal.1961-12-06.china-economy` for the held file (below).

Two things that apply throughout:
- The cites' parentheticals described the page (its title, its archive, its notes). R26a allows a parenthetical only for scope or a variant. They are gone. The parentheticals left say what a cite does not cover.
- Where the page bears out only part of a line, the cite now names that part with `on:` or says what it leaves out.

## Changes, entry by entry

- **Oct. 3, 1960.** The page bears out the line. The added words now follow the page: he talked four half-days a week at Tianjin and Jinan; the half-day work for three months is the test of the heart. Jinan added.
- **Oct. 19.** *Wenji* 274–79 bear out the line except the Xinyang clause. The reader's Check was partly wrong. *Wenji* 283–84 (Oct. 21) have the Xinyang affair only as "why no prefectural or county committee reported it". The committee's grief is in the letter of Oct. 22 (290). The bad men and those who followed blindly are in neither. The Check now says so. The cite now names, with `on:`, everything after the Xinyang clause. In the added words, "the year's water works" now reads as the page has it: whether last year's water works were too many, and by how much.
- **Oct. 21.** *Wenji* 280–88 bear out the whole line. The Jin 1267 cite is kept on its clause, with the parenthetical "(the Henan tour of October 1960, not the day)". Jin gives the month, not the day.
- **Oct. 22.** The page bears out the line and the added words. Three corrections to the added words:
  - Chen had asked Ye Jizhuang before National Day.
  - Ye telephoned the household and answered his office.
  - Gu Mu's report was heard "on Monday".
  Shi Xiangsheng 史向生 of the Henan committee comes back from Peking that day; he is added, with a names op and a register row.
- **The Oct. 25 minute** (`cal.1960-10.china-leadership-19`). *Wenji* 291 n.3 prints Zhou's minute and dates it Oct. 25. An `edit` (`kind: correct`) makes these changes:
  - It dates the entry Oct. 25 and removes `at:`.
  - It writes the line from the minute: no export; Zhiyuan 志远 and Zhengren 正人 to settle the amount for handcarts and report to Bo Yibo and Zhou. The Soviet Union stays from the nianpu.
  - It changes "Made public: 2015" to 2005 (*Wenji* III, 291 n.3).
  - It adds a Check on who Zhiyuan and Zhengren are.
  - It tags Bo Yibo.
  The reader's Check on the day is dropped, since the page settles it.
- **Nov. 15.** *Wenji* 293 settles the reader's Check, so an `edit` (`kind: correct`) replaces it. "Alone" belongs to the one measure, not to the area: the province reckons that the 1,000 tractors alone are sure to add 100 to 200 million jin, working the 3 million mu and more of the low ground of Xuzhou–Huai. The tractors are standard units, as for northern Anhui; Jiangsu asked for 2,000. The note names the page. Liu Shunyuan 刘顺元 and Chen Guang 陈光 (294 n.1), whose reports he heard, are added, with a register row for Chen Guang.
- **Nov. 24.** Borne out.
- **Nov. 25.** The words "trade and finance by economic law, backed by administrative power" and "the home market neglected" are printed in the talk of Nov. 29 (305–06), not in that of Nov. 25. The cite says it does not cover them, and a Check says where they are.
- **Nov. 29; Dec. 31; Feb. 19, 1961.** Borne out.
- **Jan. 18, 1961.** Borne out except the words approving Liu Shaoqi's delegation at Moscow. The printed text is the speech's main parts only (320 n.1). The cite names, with `on:`, the rest of the line. The Check is now on the Moscow words only; the "two legs" half of the reader's Check matches 319 and is gone.
- **Apr. 22.** Borne out. Wang Daohan and Xu Jiatun, named in the line, take a names op.
- **May 25.** *Wenji* 328 has 20 billion yuan or 14 billion, "as much as it is", over several years, and 200 million yuan for the freight. The line's 15 to 20 billion, 2 billion a year and 40 billion are not there. The nianpu may draw on another record, so the page does not settle it. The Check stays, reworded; the cite leaves out the figures.
- **June 6.** Borne out, with the added words. Chen opens by saying Deng Xiaoping has just spoken (333), so the entry `follows` Deng's. Under ruling 114 both speeches were made at the plenary of the morning, `cal.1961-06-06.china-leadership-5` (Liu presiding, Zhou's report on the nine measures). That entry reports Zhou's report besides these two speeches, so it is not a sitting with one speech. Both Deng's entry (`-7`) and Chen's (`-13`) are now `part_of` it. Zhu De's speech (`-12`) is not made a part: no page I read places it at that sitting.
- **Sept. 27.** *Wenji* 373–74 bear out the first sentence but not the group's founding or head. They do not bear out the second sentence, Li Yu and the ministries. The cite is now on the first sentence, with the parenthetical "(not the group's founding or head)".
- **Nov. 10.** *Wenji* 382–86 bear out the line and the added words. 387 n.1 calls it the meeting with the bureaus' first secretaries. On 382 he weighs transfers of 12, 15 or 18 billion jin, Deng's three plans of the 4 to 7 p.m. sitting (`cal.1961-11-10.china-leadership`). That entry also reports Deng's plans, Ke Qingshi and Tao Zhu, so it is not a sitting with one speech, and `part_of` stands under the owner's word of tonight. The reader's `part_of` edit now settles the tree's Check ("whether this is the meeting of 4 to 7 p.m."). It also adds "Made public: 2005", which the note lacked. The reader's own Check on the same point is dropped.
- **Feb. 8, 1962, the work conference** (`-6`). Jin-2 only cites it and adds a Check, so the cite and Check stay in the patch. The cite leaves out Liu Shaoqi's answer, which *Wenji* does not print. The page settles the construction figure and jin-2's grain figure, but the edit that corrects them needs a base, so it is held.
- **June 4, 1962.** Borne out. The added words now follow the page: the workers taken from the villages; only fewer townspeople mean less grain bought.
- **July 27, 1961, gloss.** Kept on this entry, rewritten as a Commentary paragraph that opens with the speaker and the day (R19b; `notes/guide/entries.md`). The entry tells the Hebei heads about the Qingpu sows, so it is a fit home. The pig-forum entry, `cal.1961-06-27.china-leadership-8`, would be another, but jin-2 adds to it.

## Every dated text in these pages, and the entry that holds it

| *Wenji* | Date | Entry |
|---|---|---|
| 271 | Oct. 3, 1960 | `cal.1960-10-03.china-leadership-14` |
| 274 | Oct. 19 | `cal.1960-10-19.china-leadership-11` |
| 280 | Oct. 21 | `cal.1960-10-21.china-leadership-10` |
| 289 | Oct. 22 | `cal.1960-10-22.china-leadership-11` |
| 291 n.3 | Oct. 25 (Zhou's minute) | `cal.1960-10.china-leadership-19`, now dated |
| 292 | Nov. 15 | `cal.1960-11-15.china-leadership-13` |
| 295, 300, 304 | Nov. 24, 25, 29 | `cal.1960-11-24.china-leadership-10`, `-11-25…-8`, `-11-29…-12` |
| 308 | Dec. 31 | `cal.1960-12-31.china-leadership-3` |
| 309 | Jan. 18, 1961 | `cal.1961-01-18.china-leadership-5` |
| 322 | Feb. 19 | `cal.1961-02-19.china-leadership-9` |
| 325 | Apr. 22 | `cal.1961-04-22.china-leadership-10` |
| 328 | May 25 | `cal.1961-05-25.china-leadership-7` |
| 330 | June 3 | `cal.1961-06-03.china-leadership-11` (held) |
| 333 | June 6 | `cal.1961-06-06.china-leadership-13` |
| 337 | June 15 | `cal.1961-06-15.china-leadership-15` (held) |
| 339–51, 367 | July 12–26, Sept. 1 | jin-3's |
| 352–65 | July 26 (rest of the talk) | `cal.1961-07-26.china-leadership-12` (held) |
| 373 | Sept. 27 | `cal.1961-09-27.china-leadership-8` |
| 375–81 | Oct. 14–Nov. 3 | jin-3's coal subentries (held) |
| 382 | Nov. 10 | `cal.1961-11-10.china-leadership-5` |
| 388 | Dec. 6–8 | new held part `cal.1961-12-06.china-economy` |
| 391 | Feb. 8, 1962 | `cal.1962-02-08.china-leadership-6` |
| 400 | Feb. 8, 1962 | `cal.1962-02-08.china-leadership-3` (held) |
| 404 | June 4, 1962 | `cal.1962-06-04.china-leadership-6` |

The reader's finding holds for the volume's own items: each is an entry. It does not hold for the dated acts the texts and notes report. Those are listed below under "Waiting for a Sonnet reader".

**The contents after June 4, 1962.** The next items are:
- p. 407: two family letters (Dec. 14, 1970; Aug. 7, 1973);
- p. 411: a letter to Zhang Lingbin (Oct. 18, 1972);
- p. 412: a letter to Zhang Zihong (Feb. 12, 1973);
- then later years.

Nothing falls in 1963–65. None of those later items falls in the span (Jan. 6, 1960, to Jan. 19, 1970, with November 1970 and the primary seasons of 1972 and 1976). The reader's account named only the 1970 and 1973 letters; it left out the 1972 letter and the other 1973 items. Its conclusion stands.

## The seven Checks

- **Oct. 19, the Xinyang words.** Kept, rewritten (above). The page does not settle it: the words may come from another record.
- **Nov. 15.** Settled by the page; an edit replaces it.
- **Jan. 18.** Kept on the Moscow words only.
- **May 25.** Kept, reworded. The page does not settle it.
- **Dec. 6, 1961.** Replaced. The talk is a speech at Zhou's sitting. It becomes a held subentry, which carries the one difference left (the Seven-Year Plan, 1964–70 in *Wenji* 390 n.3, 1963–69 in the nianpu) as its Check.
- **Feb. 8, 1962, "held to 6 billion".** Settled by *Wenji* 392. The Check stays in the patch, and the held edit corrects the line and settles it, along with jin-2's 290-against-300 Check (393 gives 280, 290 or 300 billion, and 360 to 370 billion for 1957).
- **Feb. 8, 1962, one talk or two.** Settled: one. *Wenji* 403 n.1 calls the text part of his speech to the Shaanxi provincial cadres' meeting at the conference. In the other speech of that day he says he was at the Shaanxi group "this morning" (396). The nianpu's morning address to the whole Shaanxi delegation is that talk. The Check is dropped. The cite and the added words are held, since jin-2 adds words to this entry.

## The glosses

- Jin's pages bear out all four, but none was in the form `notes/guide/entries.md` asks for (title "Commentary"; each paragraph opening with its author and date). The reader wrote a `set_gloss` key, which the merge does not know. The ops now use `set: {gloss: …}`. I rewrote all four.
- **July 27 (Chen, Jan. 24, 1990).** In the patch.
- **Apr. 4 (Qin Zhongda, Apr. 19, 1995).** Held. Jin-2 adds words to the entry and jin-3 holds an edit of it. The reader's base would have been stale at the merge.
- **Dec. 6 (Yang Naizhi, 2000).** Held, and moved onto the new subentry, since it is about Chen's beans.
- **Aug. 8 (Chen, Jan. 16, 1987).** Held, as the reader had it, with the base taken fresh.

## Nov. 10 and Dec. 6–8

- Nov. 10: above. `part_of` stands under the owner's word of tonight, since the sitting reports other speakers.
- Dec. 6–8: *Wenji* 390 n.1 says the text is the main points of what he said while hearing, with Zhou and Li Fuchun, the Planning Commission's Party group on the 1962 plan, Dec. 6–8. That is a speech at Zhou's sitting `cal.1961-12-06.china-leadership-2`. The sitting also reports Zhou's words and the Commission's briefing, so it is not a sitting with one speech. Under ruling 114 the speech is a part.
- The held file adds the part `cal.1961-12-06.china-economy` (claimed in the ledger for `2026-12-10-cuhk-waiting-jin-4-held`), cited to *Wenji* 388–90 and Jin 1245–46.
- A held edit takes Chen's clause and jin-2's two added passages out of the parent, moving their map rows and items to the part.

## Held ops (`inbox/held/2026-12-10-cuhk-waiting-jin-4-held.yaml`)

The file has 18 ops. Changes from the reader's six:
- **July 26.** The cite is now on the ten-questions clause, "(the ten questions)". The reader's Check on the order of the ten points is dropped: the line gives no order, and the order on the page is right.
- **The coal closing subentry.** The cite is on its opening sentence only; the rest of the line is the wengao's. Added words give *Wenji*'s three closing points. The Check is reworded.
- **The coal interjections.** The reader's note named a Check on the mine-layout words, but it was missing from the file. It is now added words: the north first, as Zhang Linzhi had said a few days before (380), with a names op.
- **June 15.** The reader's Check on `cal.1961-06-15.china-sixty-articles` is dropped: jin-3's audit took that entry out of jin-3's patch and released its id. Instead, on `cal.1961-06-15.china-leadership-15`:
  - a cite of *Wenji* 337–38 that leaves out the names of the two comrades of 1927, which *Wenji* does not give;
  - added words: Chai Shufan passed the matter on the day before, in their talk on fertilizer; the viscose is Qian Zhiguang's; the 7:30 train;
  - a names op;
  - an edit that settles jin-3's "one letter or two" Check. *Wenji* prints one letter.
- **New, from the main patch:**
  - the June 3 cite;
  - the Feb. 8 Shaanxi cite and added words;
  - the Feb. 8 conference edit;
  - the Dec. 6 part and the edit of its parent;
  - the Apr. 4 gloss.

## After the jin-2 and jin-3 merges

When "Merge 2026-12-10-cuhk-waiting-jin-2" and "Merge 2026-12-10-cuhk-waiting-jin-3" are in git log and this patch is merged, the merger does this with the held file:

1. `add` `cal.1961-12-06.china-economy` as written (`part_of` jin-2's sitting entry).
2. `cal.1961-12-06.china-leadership-2`: an edit (`reword`, base fresh) that replaces clause {3} with "Chen Yun speaks (a part of the sitting)." It takes out jin-2's two added passages, and the "To check" of *Wenji*, and moves their map rows. Words of jin-2's passages that the part lacks go into the part by added words with jin-2's items (Jin 1245–46 and n.1; 1298–99 and n.2).
3. June 3: the cite, as written.
4. June 15:
   - the cite, the added words (at the end) and the names op, as written;
   - then an edit (`correct`, base fresh) that takes out jin-3's Check and lists it under `settles`. "Made public: 2005 ([[w.chen-yun-wenji]], III, 337–38)" may replace "where the nianpu says it is printed".
   No `combine` is needed. Jin-3 no longer adds `cal.1961-06-15.china-sixty-articles`. If that id appears again, it is the same letter: combine it into `-15`.
5. Feb. 8, Shaanxi (`-3`): the cite and the added words, as written.
6. Feb. 8, conference (`-6`): an edit (`correct`, base fresh) with three changes:
   - "construction held to 6 billion" becomes "not to break through the plan's 6 billion, and perhaps less";
   - 1957's grain becomes "360 to 370 billion";
   - the present grain becomes "280 to 300 billion".
   It settles this patch's construction Check and jin-2's 290 Check. Then the cite's parenthetical drops its second half.
7. July 26: the cite, as written.
8. Coal: the cite, the added words and the Check on `-coal-2`; the added words and the names op on `-coal`.
9. Aug. 8 and Apr. 4: the gloss edits, base fresh.

Run `./bib patch-check` on the new patch until 0 errors.

## `day_order.py`

It runs. It reads the tree, not the patch, so it shows the days as they stand before the merge. A run per day for all 19 days took minutes a day, so I stopped it and ran the three days whose order the patch changes:
- **Oct. 25, 1960.** Zhou's minute joins a day with Chen Yun at Luoyang and four Zhou entries, none timed against it. No `follows` is needed.
- **June 6, 1961.** Deng's (`-7`) and Chen's (`-13`) speeches have the morning band. Their new parent, the plenary (`-5`), has no time, though its note quotes Yang Shangkun's diary: 10 a.m. to 1:30. A time edit on `-5` (10:00 to 13:30, Peking) would place it. That is a lead for the next reader of the day, not made here. Chen's speech now `follows` Deng's.
- **Nov. 10, 1961.** The sitting is at 4 p.m.; Chen's speech, now its part, has no time of its own.

## Bo Yibo, 1997

- **The Drive.** It holds the two 1991–93 files and no other. The file titled "(上) -- 2011" is the 1993 second volume (pp. 567–1298, afterword dated June 1, 1993); "2011" is the scan date.
- **Online.** A web search found no copy of the 1997 revision.
- **Result.** Jin's II, 1085 and 1121 stay unchecked against the 1997 text. The card `w.yibo-ruogan-zhongda-juece-yu-1997` exists; the copy is wanting.

## Persons added to the register (ruling 172)

- `shi-xiangsheng`: Shi Xiangsheng 史向生 (*Wenji* 290; secretary of the Henan committee). He is also named in `lists/cal/196105.yaml` without a tag.
- `chen-guang`: Chen Guang 陈光 (*Wenji* 294 n.1; secretary of the Jiangsu committee). He is not the Chen Geng of the Mar. 25, 1961 note, whom the diary names Chen Geng.

Every other name tag in the patch and the held file has a key.

## Persons named with no name key

Two people are named in the patch with no key: Zhiyuan 志远 and Zhengren 正人, Zhou's minute of Oct. 25. The note gives only their given names, and a Check asks who they are.

On the pages but not entered, and with no key: Xu Daben 徐达本 (*Wenji* 372 n.3), as jin-3's audit found. Takasaki (320–21 n.4), Han Guang 韩光 (397) and Zhong Ziyun (372 n.4) have keys.

## Works with no card

Yao Yilin's "Baixi tan" (Jin 1245 n.2) has its card, `w.yao-yilin-baixi-tan`.


- *Mianhuai Chen Yun* 《缅怀陈云》 (Zhongyang wenxian, 2000), for Yang Naizhi's piece (Jin 1247 n.1).
- Qin Zhongda, 《倾心化肥为农业，唯实求是堪楷模》, *Zhongguo huagong bao*, Apr. 19, 1995 (Jin 1258 n.3).
- Xue Muqiao's piece in *Chen Yun yu xin Zhongguo jingji jianshe* (1991), 41 (Jin 1245 n.3).

## Waiting for a Sonnet reader

These are acts that the pages date and the tree does not hold, or holds on another day. An audit makes no first reading.

- *Wenji* 271–72:
  - Chen's stays at Tianjin, eight days, and Jinan, seven days, with the Hebei and Shandong committees, Sept. 1960 (his leaving Beidaihe on Sept. 12 is `cal.1960-09-12`).
  - His electrocardiograms of Aug. 23 (Beidaihe) and Sept. 15 (Tianjin).
- *Wenji* 289: Chen asks Ye Jizhuang about rubber before National Day, 1960. Ye telephones and answers his office, by Oct. 21.
- *Wenji* 289: Gu Mu's report at the Secretariat "on Monday" (Oct. 17, or Oct. 10). The tree has Gu Mu's reports at `cal.1960-10-10.china-leadership-2` (Oct. 10 and 15) and `cal.1960-10-21.china-leadership-2`. Which Monday is open.
- *Wenji* 293:
  - the Center's decision, "it is said", of 10,000 tractors each for Hebei, Shandong and Henan next year, by Nov. 15, 1960;
  - 1,000 standard tractors for northern Anhui.
- *Wenji* 295–306:
  - the national planning conference in groups, "recently", by Nov. 25, 1960;
  - Chen's words with Li Xiannian;
  - Tan Zhenlin's and Liao Luyan's words that he quotes.
- *Wenji* 309–21:
  - Chen's two visits to Zhongshan Park, by Jan. 18, 1961;
  - Takasaki's visit of 1960 (n.4).
- *Wenji* 325–27:
  - Chen's report of 12.25 million dollars at Mao's in Guangzhou, March 1961;
  - his medical examination at Shanghai, April 1961.
- *Wenji* 337: the talk on fertilizer with Chai Shufan, June 14, 1961.
- Jin 1268 n.2, as jin-3's audit has it: his leaving by the 7:30 train, June 16.
- *Wenji* 380: Zhang Linzhi's words on the mines a few days before the forum's end.
- *Wenji* 397: Liu Shaoqi's proposal to owe wages, before Feb. 8, 1962.
- *Wenji* 399 n.1: calls the meeting of Feb. 8, 1962 "the enlarged Central Work Conference". This bears on the Check of `cal.1962-02-08.china-leadership-4` (Liu's speech), which says the enlarged conference closed Feb. 7.
- Jin 1245 (Yao Yilin's account): high-priced sweets went on sale the same day at Shanghai, Tianjin, Peking and Shenyang. *Wenji* 317–18 gives different days for each city. A reader should place it and note the difference.
- Jin 1258: Chen's telephone call to Lin Haiyun during the Hangzhou forum (also on jin-3's list).

## For the session

- ~~**June 6 and Nov. 10.** Two of the three `part_of` changes are in the patch, and the owner's word of tonight was applied to them: each sitting reports other speakers, so `part_of` stands. If the owner meant that a sitting with only one part entry is one entry, the merger drops `part_of` from `cal.1961-11-10.china-leadership-5`; June 6 has two parts. This default is recorded here and for `notes/minor-rulings.md`.~~ (Dec. 18, merger: `part_of` stays on `cal.1961-11-10.china-leadership-5`; the parent reports other speakers and the part is about 190 words, past C7 [4eab]'s 100)
- ~~**Zhu De's June 6 speech** (`cal.1961-06-06.china-leadership-12`). It may be a third part of the June 6 plenary. Nothing I read places it there.~~ (Dec. 18, merger: left as it is; the nianpu cite (III, 1806–1807) gives the day and the conference, not the plenary or the morning, so no third part)
