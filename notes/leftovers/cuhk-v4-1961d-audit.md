# Audit of v4-1961d (Lin Yunhui, *Wutuobang yundong*, vol. 4)

The Opus audit of `inbox/2026-12-09-cuhk-v4-1961d.yaml`, the Sonnet reader's run on the items the audit of v4-1961c left for a first reading. Every op was checked against the reader's own pages, read again as page images: 644, 713, 714, 715, 718, 722, 723, 742, 747, 765 and 766, footnotes included (PDF page = printed page + 15; the offset held on every page). No page outside the run was read. The patch now passes `./bib patch-check` with 0 errors and 8 warnings, all of them "one event?" flags on distinct entries (below).

Rules applied: R0, R5, R15, R15a, R17, R18, R19b, R22, R24, R27, R33a, R33b, R35a, R49 and R59 of the reader's brief; ruling 114; the owner's rule of Nov. 21, 2026 on authors' figures (`notes/guide/entries.md`, *Estimates*).

## What has changed since the reader wrote

Run v4-1961c is no longer queued: it was merged (`inbox/merged/2026-12-09-cuhk-v4-1961c.yaml`). Three of the reader's new entries had been entered by it in the meantime, and one more is claimed by a pending patch of vol. 5. Those four adds were dropped and their ledger claims released.

## Figures as entries: decided

- The farm-support share of investment, 16.7 to 18.4 percent (714, n.4). Kept as an entry, `cal.1961.china-economy`. It is a figure for a dated year (the year after the Ninth Plenum, by Lin's paragraph), from an economic history's statistics, not Lin's own estimate. The owner's ruling of Nov. 21 sends an author's own estimates and totals to a gloss; a figure a source reports for a date is an entry (R18: "a figure" and "a condition" are no grounds; `entries.md`: a gloss is not for a condition a source reports for a date). The Check on the year stays: Lin does not name it.
- The staff cuts (722–23). Each tally is dated (by mid-March 1961, by the end of October 1961, by September 1962), so each is an entry. Two were already in the tree from v4-1961c: `cal.1961-03-15.china-leadership-12` (4.106 million by mid-March) and `cal.1962-09-30.china-leadership-18` (the 20 million plan basically done). The reader's `cal.1961-03.china-economy` and `cal.1962-09.china-economy-2` were duplicates and are dropped. `cal.1961-10-31.china-economy` (the 1961 plan done by the end of October) is not in the tree and stays; its pointer now goes to the Mar. 15 entry.
- Imports of 5 million tons a year to 1965 (718). It is Lin's own total over five years, which the owner's rule of Nov. 21 sends to the gloss of the most fitting entry. The reader put it as add-words on Li Xiannian's report of July 30, 1961, which is not that report's act (R33a). It is now an *Estimates* gloss on the Guangzhou decision of 5 million, `cal.1961-03-20.china-leadership`, by an `edit` (base 71431427).

## The import targets (718): re-dated

Lin writes that the Center then raised the imports step by step, from 1.5 and 2.5 million tons to 3.5 and 4 million, and puts this after Chen Yun's port visit of Feb. 7–11 and before the Guangzhou conference of March. The tree already holds three of the four steps, each by its own record: 1.5 million on Dec. 30, 1960 (`cal.1960-12-30.china-leadership-2`); 2.5 million on Dec. 31 (`cal.1960-12-31.china-leadership-7`); 4 million in the Finance and Trade Office's request of Jan. 18, 1961 (`cal.1961-01-18.china-leadership-2`, `cal.1961-01-18.china-economy-2`), approved by the Center on Feb. 7 (`cal.1961-02-07.china-leadership-10`). Zhou Enlai raised the year's imports from 4 to 5 million on Feb. 22 (`cal.1961-02-22.china-leadership-3`), before Guangzhou.

So the reader's "By Mar. 20" entry repeated three steps already in and misplaced the fourth. Only the 3.5 million step is new. It is now `cal.1961-01.china-famine-2`, "Jan., by the 18th" (`at: before 1961-01-18`): Lin's figures rise in order, and the record of Jan. 18 already asks for 4 million. Its Check gives Lin's own placing and the records that date it. Ledger: released `cal.1961-03-20.china-famine`, claimed `cal.1961-01.china-famine-2`.

## Mao's silence (765, 766 n.90): an event, and already claimed

Zhou Enlai asking Mao to state a position on the intellectuals, and Mao saying nothing, is an act on public business (R7), dated loosely by Bo Yibo's account: after the Guangzhou talks of March 1962 and before Aug. 9, 1962. It is the reader's brief's event, not later commentary: Bo's memoir is the record of the act, named as his account (R24). His reading of what the silence meant is commentary and is not carried. R18 does not take it out.

But the same act is claimed by the pending patch `inbox/2026-12-09-cuhk-v5-1962f.yaml` as `cal.1962-03.china-mao`, from Qian Xiangli, 242–43. By R49 it is not added again. The reader's `cal.1962.china-propaganda-5` is dropped (ledger released). In its place, additive ops on `cal.1962-03.china-mao`: a cite of Lin 765 on its two sentences of the act (Qian's reading of the silence is not Lin's); Bo Yibo, II, 1006–07, behind "To check"; a Check on the month; a Check that Bo's printing of 1993 comes before Qian (2008) for "Made public". These wait in `inbox/deferred.yaml` until v5-1962f lands. If that patch's audit renames or drops the id, these ops must follow it.

## The ministers' meetings (747 n.61): what the cut takes out

v4-1961c's add-words are already merged into `cal.1961-05.china-leadership-4` as part 3 of its line. This patch now cuts them there, by an `edit` with `kind: correct` (base 50ea2cc4). Exactly this is cut from the line: "and discussed many times at the Propaganda Department's ministers' office meeting. Xu Liqun 許立群, vice-minister, says "serve politics" is improper; Lin Mohan, serving production worse; Zhou Yang, to keep the old wording, "文以載道"." The sentence now ends "The first draft is revised and printed for comment.{3}". Xu Liqun leaves the line, so his name tag and his place in "Names:" go too. The note gains one sentence pointing to `cal.1961.china-propaganda-5`, the meetings' own entry. Every cite, Check and map row of the entry is kept; Lin 747 still stands for part 3. The merger needs to do nothing more for this.

`cal.1961.china-propaganda-5` itself was checked word by word and holds. The vice-ministers present, the slogan, and the three speakers are on 747. Changes: Zhou Yang's words now give their English, "literature conveys the Way" (文以載道), and "Made public:" Li Zhi in *Yi Zhou Yang* (1998; marking not seen) was added.

## Other changes, by page

- 644 (`cal.1960-11.china-agriculture-2`, Neixiang): "The restitution goes badly" became "Many problems arise", the page's own words (出現了許多問題). "Hold meetings to redeem" became "hold redemption meetings" (兌現大會). The memoir's title in characters added to "To check". The rest holds.
- 714 (`cal.1960-07.china-economy-2`, Chen Yun reads American material): the rain clause reworded to what the page says (more rain than China, and more evenly spread); "Made public: Lin (2008)" added, a private act with no earlier printing cited. The span "July–Sept." is Lin's (early July to early September); the Check on the day stays.
- 714 n.4: the editors' characters (柳隨年, 吳群敢) and the title's added to "To check".
- 715 (`cal.1961-03-04.china-leadership-9`): the reader's cite was dropped. The entry already cites Lin 715 ("early March"), and a second item of the same page would only repeat it. The to-check for the Chen Yun chronology is kept, now as the card's volume, III (Lin's 下卷 of the 2000 edition), 68–69.
- 715 (`cal.1961-03-06.china-leadership-10`): the reader's cite carried, in its parenthetical, words the line lacks (R33b). Those words are now add-words in the line, after "hear both sides": the trials of small and middle ammonia works to go on, chiefly by improving the plant; an academic discussion, with no caps put on anyone. The cite is pinned "715 (early March)" on the "hear both sides" clause. The same to-check added.
- 715 n.6: the slip is real. The note's second item gives *Jianguo yilai zhongyao wenxian xuanbian*, XIV, 234–237, the same pages as n.2, which are the grain-bonus directive of Apr. 3, 1961, not Chen Yun's talk. It is not cited. The first item, the Chen Yun chronology, is the one that bears on the talk.
- 718 (`cal.1961-02.china-leadership-18`, Tanggu): the reader's cite was dropped; the entry already cites Lin 718. The Check is kept, reworded: Lin has Tanggu port, grain, and the visit itself on Feb. 7–11; the chronology has the Xingang port, wheat, and Chen resting at Tianjin Feb. 7–11. Both are kept, as R41 asks; nothing settles which is right.
- 718 (`cal.1961-03-20.china-leadership`): the reader's cite was dropped. The entry already cites Lin 718 twice, from v4-1961c, for Li Xiannian's words. Note 14 is a bare reference to Zhao Fasheng's book, which the entry already carries.
- 722 (`cal.1960-11.china-economy-5`): the reader's cite was dropped. The entry already cites 722 for the same total.
- 742 (`cal.1962-04.china-propaganda`, the middle- and primary-school articles): the date is Lin's ("the next year's April", after the higher-school articles of 1961). A second Check was added: the tree has the Center's instruction on the draft rules of work for full-time primary and middle schools on Mar. 23, 1963 (`cal.1963-03-23.china-leadership-2`, the Zhou Enlai chronology). Whether Lin's documents of April 1962 are those rules, a year off, is for a reader with the documents.
- 765 (`cal.1962-03.china-leadership-2`, Ke Qingshi): the cite and its to-check hold. Note for the merger: the pending v5-1962f carries Qian Xiangli's note (242 n.5) calling that report unfounded; the two readings should end up on one entry, as a variant.

## The disagreements kept as Checks

- Chen Yun at the port: Tanggu and grain (Lin) or Xingang and wheat (the chronology). Kept.
- The import steps: Lin's placing after Feb. 7–11 against the records of Jan. 18, Feb. 7 and Feb. 22. Now the Check on `cal.1961-01.china-famine-2`.
- Beidaihe: Lin has early July to early September; the tree, July 5 to Aug. 10. Kept.
- The arts drafting: Lin puts the decision at the start of 1961; MacFarquhar's entry has the drafting begin in May. Kept on both entries.
- Lin's n.6: a slip, recorded here; not a Check, since nothing in the tree rests on it.
- New: the school articles, April 1962 (Lin) against Mar. 23, 1963 (the Zhou chronology's instruction on draft rules).

## The passed-over rows

The reader passed nothing over among the eight items. The reader's "Passed over" paragraph also named items on pages it had read and left "to the 1961 runs". That is no R18 ground. The tree was searched for each:

- 713: the grain procurement of 1961, 80.94 billion jin, 21.2 billion less than 1960's 102.1 billion, its share of output down from 35.6 to 27.6 percent. Not in the tree. Waits for a reader.
- 713: the agricultural tax rate lowered, from 11.6 percent in 1957 to 10 percent. The tree has the Finance Ministry's report of June 17, 1961 and the Center's forwarding of June 23 (`cal.1961-06-17.china-leadership-8`, `cal.1961-06-23.china-leadership-10`), both at 10 percent. Lin 713 is not cited there; a reader cites it, or enters the cut apart if it is another act.
- 713: by spring 1961, 29.13 million new farm workers. The tree has the same figure by Nov. 30, 1960 (`cal.1960-11-30.china-leadership-9`, Lin 722). Lin 713 dates it by spring 1961; a reader adds the cite and a Check on the date.
- 714: the January 1961 purchase-price rises: grain 20 percent, oil crops 13, pigs 26, poultry and eggs 37; in some areas flue-cured tobacco, hemp and tea 30 to 50 percent (n.1). The tree's `cal.1961-01-15.china-leadership-9` cites 714, but its line has the 20 percent for grain only and the rest "to follow by steps". The other rates are not in the tree. Waits for a reader.
- 747: the arts drafting of early 1961. In the tree: `cal.1961-05.china-leadership-4` carries the drafting, with Lin's early-1961 date as a Check. Not in the tree: the survey meetings held in Peking by kind of art, the survey groups sent out to the provinces, and the start of preparations for a national conference on literature and art (747). Waits for a reader.

## Waiting for a Sonnet reader (not entered; an audit makes no first reading)

The five items above, and these items on the reader's pages that the reader did not enter or list:

- 714: industry mobilized to support farming, 1961: more steel and timber allotted, handicrafts and some factories set to repair and make small and middle farm tools, more fertilizer and pesticide.
- 715: Chen Yun first pressed for small ammonia plants (the July 1960 words are `cal.1960-07-06.china-agriculture`); after trials showed the small plants unready and uneconomic, he turned to large plants of 25,000 or 50,000 tons a year. Lin gives no day for the turn ("later", before early March 1961).
- 747: from the start of 1961 Deng Xiaoping, Peng Zhen, Chen Yun and Chen Yi give the arts special attention (Lin names no act; a reader decides whether the tree holds their acts).
- 718: a reader with Lin's p. 718 and the records of Jan. 18 and Feb. 7 may add Lin's 4-million step as a cite, with its date as a variant.

## What the merger must do

1. Merge: `./bib merge --auto inbox/2026-12-09-cuhk-v4-1961d.yaml`. The ops on `cal.1962-03.china-mao` wait in `inbox/deferred.yaml` until `inbox/2026-12-09-cuhk-v5-1962f.yaml` is merged.
2. Keep each of these new entries; each "one event?" flag names entries that share only a month or year and a thread, with other people, places or acts: `./bib resolve cal.1960-11.china-agriculture-2 --take keep`, `./bib resolve cal.1960-07.china-economy-2 --take keep`, `./bib resolve cal.1961-01.china-famine-2 --take keep`, `./bib resolve cal.1961.china-propaganda-5 --take keep`.
3. No combine is wanted for this patch. Outside it: the pending `inbox/2026-12-09-cuhk-v5-1962c.yaml` adds `cal.1962-09.china-economy` (the cut of the urban population in the main complete, by September 1962, Qian 175). The tree already has `cal.1962-09-30.china-leadership-18` (the 20 million plan basically done by September 1962, Lin 723). Their audit or merger should decide whether they are one event.
4. The ledger: released `cal.1961-03.china-economy`, `cal.1962-09.china-economy-2`, `cal.1961-03-20.china-famine`, `cal.1962.china-propaganda-5`; claimed `cal.1961-01.china-famine-2`.

## The day's order (R25c)

The only full date the patch adds is Oct. 31, 1961 ("by the end of October"). The tree's entries of that day are other acts (Yang Shangkun's calls, the Stalin protests, the rotation training); the tally bears no order to them. No `follows` is wanted.

## Persons with no name key (for the session to add to `sources/people.yaml` at the merge)

Li Zhaojun 李兆鈞 (deputy Party secretary of Neixiang county, Henan, in 1960; named in the note only); Li Zhi 黎之 (named in the May entry's line; already listed by the v4-1961c audit). Bo Yibo, Zhang Ziyi, Yao Zhen and Xu Liqun have keys.

## Works the book cites with no card

Li Zhaojun, *Suiyue yisi lu* 《歲月憶思錄》 (Beijing: Zhonggong dangshi chubanshe, 1998); Liu Suinian 柳隨年 and Wu Qungan 吳群敢, eds., *Zhongguo shehuizhuyi jingji jianshi* 《中國社會主義經濟簡史》 (Harbin: Heilongjiang renmin chubanshe, 1985). The witness row for the second, in `sources/witnesses/1985.yaml`, misreads the second editor as "Wu Qunqun 吳敢群"; the page has 吳群敢. Cards exist and are used for the Chen Yun chronology of 2000, Bo Yibo, *Yi Zhou Yang* and *Dangdai Zhongguo de liangshi gongzuo*.
