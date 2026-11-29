# Audit of R27 batch x (Nov. 28, 2026)

The patch audited: `inbox/2026-11-28-r27-x.yaml` (the reader's note: `notes/r27/rest-x.md`). Corrected in place. It holds the reader's 61 edits, 34 of them changed in their notes; no edit added or struck. Every edit sets `n` only. `./bib patch-check` ends at 0 errors and 61 warnings; each warning is the standing notice that an edit sets only `n`. Not merged, built or committed. The bases are now written in quotes, since one of them (`42363876`) was read as a number.

## What I checked

- Every base against the tree on Nov. 28, after the renaming of the nations' tags: all 61 were current. The patch sets `n` only, so the renamed tags are untouched.
- Every edit against R27 and rulings 14, 19 and 76 to 89, sentence by sentence against the entry as it stands (a diff of each note), and every year and kind of printing against the cards, `notes/r27/rest-works.tsv`, `notes/r27/copyright-pages.md` and the book-check files.
- Each scholar's note the reader leaned on, in the owner's copies:
  - MacFarquhar, *Origins* III (text layer): 180 and n.205; 233 n.97; 263 n.14; 266–68 and nn.26–33, 37–38; 282 n.123; 300 nn.19–20; 305 n.48; 329; 336 n.14; and the Bibliography for the editions of Bo Yibo, Bian, Ma Qibin, Li Xiannian, the *Deng Zihui zhuan* and the *Liu Shaoqi xuanji*.
  - Chen Jian, *Zhou Enlai* (text layer; each call's page found): 467 n.10, 468 n.14, 473 n.34, 475 n.46, 480 n.77, 515 n.99, 516 n.103, and the list of abbreviations.
  - The *Mao Zedong zhuan* (the EPUB): ch. 70 nn.22–32 and ch. 71 on Oct. 17 and Nov. 20.
  - *Brothers in Arms* (the EPUB): 179–180 and n.42; 276 and n.152; Chen and Yang's bibliographical note, which gives *Dangdai Zhongguo waijiao* as 1987.
- One copyright question on the Drive: the *Zhong-Yin* war history (below). The other works the batch now leans on whose printing is not recorded are not on the Drive by the inventory and a Drive search: the *Li Xiannian lun caizheng*, the *Deng Zihui zhuan*, the *Liu Shaoqi xuanji*, the 2000 Chen Yun chronology, the *Junshi wengao*, *Dangdai Zhongguo waijiao*, Lei Yingfu, the *Luo Ruiqing zhuan*, the 1989 *Deng Xiaoping wenxuan*, the 1989 Ma Qibin and the 1989 Bian (only their later editions are there and recorded), the 1997 Zhou chronology and the 2001 Yang Shangkun diary. They keep "(marking not seen)".
- How each new "Made public:" sentence reads to the visibility tool (`tools/bib/vis.py`, `made_public`), on the patched notes.

## What holds

The reader's handling holds for these, unchanged:

- the left-alone entry `cal.1962-10-20.india-and-china`: the attack was an open act;
- the Zhu De entries (`cal.1962-07-06.china-leadership-8`, `cal.1963-01-08.china-leadership-12`, `cal.1963-02-11.china-leadership-9`, `-10`, `cal.1963-04-24.china-leadership-15`);
- `cal.1962-07-06.china-leadership` and `cal.1962-07-08.china-leadership`: MacFarquhar's nn.27 and 29 give Bian, 67–8, and his bibliography gives the 1989 edition. n.29's Kang Sheng item is for Mao's circle on Deng Zihui's report, as the reader's Check says;
- `cal.1962-07-12.china-leadership`: n.19 cites Maxwell for the Indian advance and the *Zhong-Yin* history for the Chinese reinforcement;
- `cal.1962-07-17.china-leadership`: the *Zhuan*'s n.31 is the *Deng Zihui zhuan*, Renmin, July 1996, 564, called at Deng's case to Mao;
- `cal.1962-07-26.china-leadership-3` and `cal.1962-07-31.china-leadership-6`: Jian's nn.46 and 14 are as the reader gives them, and Jian's list gives the *Junshi wengao* as 2009 and the Chen Yun chronology as 2000;
- `cal.1962-08.china` and `-2`: Jian's n.103 (516) cites *Dangdai Zhongguo waijiao*, 119–120. Jian elsewhere gives printings of 1988 and 1990; Chen and Yang give 1987, the card's year;
- `cal.1962-08.china-leadership-9`: Chen and Yang's n.152 is Cong Jin, 576–77, 579, called at Mao's charge;
- `cal.1962-09-03.china` and `cal.1962-10-20.china-3`: Westad's n.42 is the two Chinese notes in the Russian archive; the Chinese printing came in 2001;
- `cal.1962-09-23.china-leadership-2`: MacFarquhar, 329 gives the plenum's changes, not Mao's note;
- `cal.1962-10-20.china`, `cal.1962-11-03.china-2`, `cal.1962-11-17.china`, `cal.1962-11-20.south-asia` (the *Zhuan*'s ch. 71 names Nov. 20, but in 2003, later than the Zhou chronology), `cal.1962-11-30.china-leadership`, `cal.1963-01-08.china-leadership`, `cal.1963-01-17.china-leadership-2`, `cal.1962-07-31.china-leadership`;
- `cal.1963-02-11.china-leadership`: MacFarquhar's n.14 names the internal *Wengao* (1996), the 1991 history and Ma Qibin (1989) for the conference, and the *Jiaoyu nianjian* only for the texts of the school rules;
- the three Wilson Center entries (`cal.1962-09.china-2`, `cal.1962-11-17.vietnam-diplomacy`, `cal.1962-11-30.china-2`), in the tree's form. The site still refuses this machine (403);
- `cal.1962-10-30.china`, with a Check added (below);
- `cal.1963-02-15.china-leadership`: a banquet for a chief of state on a state visit is an occasion before the press, so only Mao's words take "Made public" (ruling 79(2)).

## What I changed

- **One act, one year (ruling 86(3)).** The reader split "Made public" between parts of one act: "the meeting" in one work and "Mao's words" in a later one; or a chronology's mention and the *Wengao*'s full text. Ruling 86(3) says that within one act, such as a meeting and the words said at it, one year serves. The sentence now names only the earliest printing in these 18 entries: June 21, Aug. 8, Aug. 12, Aug. 18, Sept. 1, Sept. 7, Sept. 23 (two), Sept. 25, Oct. 5, Oct. 10, Oct. 17 (two), Oct. 23 (south-asia-2), Nov. 29, Mar. 6, Apr. 24 (-6), and July 25. The cites keep every later work with its page.
- **Receptions.** Where the act is a reception of a foreign party or a talk with a visiting leader, a Check now asks whether the press reported it at the time. If it did, the reception was open, and "Made public (Mao's words)" names the later work the reader had named for the words (ruling 79(2)). This applies to June 21, Aug. 8, Sept. 7, Sept. 23, Oct. 5, Oct. 10, Mar. 6 and Apr. 24 (Liu's words).
- **The visibility tool's dates.** A Mao chronology item cited by its date ("V, July 31, 1962 (2013 ...)") is read by `vis.py` as public on that date, the day of the act. These items are now written "[[w.zedong-mao-zedong-nianpu]], V (2013; marking not seen)": July 31, Oct. 1, Jan. 5 and Feb. 15, and in the Checks. Two other items read wrongly: "by the 2017 edition's II, 241–242" read as 2017 (`cal.1963-01-08.china-leadership-8`), and "cited by [[w.deng-xiaoping-nianpu-1904]]" read as 1904 (`cal.1962-11-29.china-leadership-5`). Both are reworded.
- `cal.1962-07-06.china-leadership-2`: MacFarquhar's n.33 is called at Chen Yun's letter asking for sick leave, not at the interview. The note at the interview, n.32, points back to ch. 9, where n.97 cites Ma Qibin, 220 (1989) for Chen Yun's urging the household system on Mao in early July. "Made public" now names Ma Qibin (1989). A Check falls back to "abroad, MacFarquhar (1997); in China, the Chen Yun chronology, III, 120 (2000)", which Jian's n.10 cites for the talk. Bo Yibo, 1085–6 is taken out of this entry's "To check:".
- `cal.1962-09.south-asia-3`: the *Zhong-Yin* history is an internal edition (below). "Made public" now names MacFarquhar, III, 305 (1997), which is the only open printing cited, so one year serves. The history stands under "Printed for internal circulation:". On `cal.1962-07-22.china-leadership` the reader's Check about the same work now says "Printed for internal circulation" in place of "Made public".
- `cal.1962-09-03.china-leadership`: MacFarquhar, III, 180 (1997), already cited, says extracts of Peng's apologia were given out at the plenum. It is now the printing abroad, before Hong Kong (2008) and the mainland (2013). A Check says it names the extracts, not Mao's small meeting. The Check on n.205 now gives all three of its matters: the He Long–Peng feud (Wang Nianyi), the Standing Committee's meeting at Lushan (Li Rui) and the Volunteers' papers (Li Zhimin).
- `cal.1962-10-17.south-asia`: Jian's n.77 says Lei's Oct. 18 is wrong and his meeting is this one. The fallback is now the *Zhuan* (2003, ch. 71 names Mao's meeting of Oct. 17), not the Deng chronology (2009).
- `cal.1962-10-23.missile-crisis-2`: the reader's Check on whether Wu Lengxi "prints the reply or only describes it" is struck. Wu, 501, as cited, names the reply, and a note that names an act is a printing of it. "See" is moved after "Made public" (R26).
- `cal.1962-10-23.south-asia-2`: a Check asks whether the Zhou chronology's meetings after 11 p.m. include Mao's second meeting.
- `cal.1962-10-30.china`: a Check on the year of Huang Yao and Zhang Mingzhe's *Luo Ruiqing zhuan*. The card gives 1996; Jian, 473 n.34 gives Dangdai zhongguo, 1991.
- `cal.1962-11-29.china-leadership-5`: a Check. The Deng chronology puts the speech in the *Wenxuan*'s "vol. 1", which is the title of the 1994 edition, so it asks whether the 1989 volume prints it.
- `cal.1963-03-10.china-leadership`: the entry cites Yang Shangkun's diary (2017, II, 260) for the meeting, and its first edition is of 2001. "Made public" now names the diary (2001; marking not seen), in the tree's form, and a Check falls back to the Deng chronology (2009).
- `cal.1962-07-18.china-leadership-2`: the Check on the year of the *Xuanji*'s second volume now adds MacFarquhar's bibliography (xia, 1985).
- `cal.1962-07-22.china-leadership`: the protest of July 22 was the government's open act, so the sentence now reads "Made public (the report to Mao):".
- Earlier editions (rulings 14(c), 19, 89(3)): the 1986 Zhu De chronology is added behind "To check:", with its Check, on Sept. 3, Sept. 17, Sept. 25, Oct. 5 and Feb. 11, 1963. The 2000 Chen Yun chronology is added the same way on July 25.
- `cal.1962-07-22.china-leadership-15`: "See" is moved after "To check:" (R26).

## The *Zhong-Yin* war history is an internal edition

The Drive copy of *Zhong-Yin bianjing ziwei fanji zuozhan shi* (1994) has no copyright page. Its editors' 说明, dated Dec. 1993 and read on the page image, calls the book 《中印边境自卫反击作战史》（内部本）. The finding is in `notes/book-checks/zhongyin-bianjie-ziwei-fanji.md`. Outside this batch, the tree has "Made public: 1994" on entries that seem to rest on it: `cal.1962-07-09.china-leadership-9`, `cal.1962-07-10.china-leadership-10`, `cal.1962-07-22.china-leadership-13`, `cal.1962-10-06.china-leadership-3`. The rest-works table and those entries need the same change.

## Struck

Nothing struck from any line. Sentences or parts the reader wrote that were taken out:

- the later items of the split "Made public" sentences (above);
- the Check on Wu Lengxi's page;
- the Check on the *Zhuan* and Mao's words to Li (Sept. 25), which no longer matters;
- Bo Yibo's n.33 item in "To check:" on July 6.

## What waits (for a Sonnet reader, then an Opus audit)

- Ma Qibin (1989), 220, whether it names Chen Yun's talk with Mao (`cal.1962-07-06.china-leadership-2`); 221–2 and 230, as the reader's Checks ask.
- The *Li Xiannian lun caizheng*, xia, 21, 31, 35: whether it prints the speech of Sept. 25 (`cal.1962-09-25.china-leadership`).
- The *Deng Zihui zhuan*, 564; the *Junshi wengao*, III, 142; the 2000 Chen Yun chronology, III, 120–121; Lei Yingfu, 209–10; the *Luo Ruiqing zhuan*, 393–94, and its year; the 1989 *Deng Xiaoping wenxuan*: whether each prints its act, as the Checks ask.
- The 1986 Zhu De chronology (11 entries) and the 2000 Chen Yun chronology (one entry).
- The press of June 21, Aug. 8, Sept. 7, Sept. 23, Oct. 5 and Oct. 10, 1962, and of Mar. 6 and Apr. 24, 1963: whether it reported each reception or talk.
- Recalled, not read, so a lead and nothing more (R4): the Chinese government's statements of August and September 1963 against the test-ban treaty may have named the Soviet notice of August 1962 and China's notes of Sept. 3 and Oct. 20, 1962. If they did, those acts were made public in 1963 (`cal.1962-08.china`, `-2`, `cal.1962-09-03.china`, `cal.1962-10-20.china-3`).
- The first edition of the Yang Shangkun diary (2001) and the 1997 Zhou chronology: their copyright pages are not on the Drive.

## Noticed in passing (outside R27)

- Nine entries already in the tree write the Mao chronology with its date under "Made public:" (for example "V, Oct. 8, 1962 (2013 ...)"). `vis.py` reads them as public on the day of the act. Either they should be reworded, or `made_public` should prefer the year in parentheses to a date pinpoint.
- `vis.py` does not know "in Hong Kong" as a country (`local_polity`), so a Hong Kong item counts as public everywhere.
- Jian's list of abbreviations gives the Peng Zhen chronology as Renmin, 1998, but cites vol. 4. The card is the 2012 five-volume set.
- `cal.1963-02-11.china-leadership` repeats two cites at the end of its first sentence ("[[w.peng-zhen-nianpu-1902]], IV, 245; [[w.zhu-de-nianpu-xinbian]], III, 1865").

## Disregarded under R0

Nothing in the brief narrowed what is an entry. I used the batch's fault codes only to find the entries.
