# Small readings, part B: the audit

Audit (Opus) of the reader's patch `inbox/2026-12-09-small-readings-b.yaml` and its note `notes/leftovers/small-readings-b.md`. I corrected the patch in place. It now passes `./bib patch-check` with 0 errors and 0 warnings. Every base was read again from `./bib show` on Dec. 9, and none had changed.

## What I read

- The Chen Yi nianpu, read as page images: pp. 822, 843, 866, 927, 977, 1079, 1096, 1192. The PDF page is the printed page plus 13.
- The Zhou Enlai waijiao huodong dashiji, read as page images: pp. 331, 505. The PDF page is the printed page plus 13.
- The Yang Shangkun diary, vol. II, read as page images: pp. 61, 232, 310, 332. The PDF page is the printed page plus 5.
- The house rules for these names: the reader's brief, R19a, R20, R21 and R22; the entries guide, "Characters" and "Vietnamese names". The guide holds the owner's rulings of Nov. 21 and Nov. 23, 2026, on foreign persons given only in characters.

## Each item

- `cal.1960-06-21.china-leadership-5` (p. 822). The readings Zhang Jihui and Wu Shengkai hold. The page also names three more men the line did not give: the pilot Li Shiying 李世英, the regiment commander Li Shiying 李世英, and the company commander Li Baocheng 李保成. It also gives each man's rank: Zhang a first-class hero, Wu a second-class hero, the rest holders of first- and second-class merit citations. Under R33b I put all of this in the line. The edit is now `kind: expand`, since it adds persons from the record the note cites first. The page prints 李世英 for both the pilot and the regiment commander, so I added a Check on whether they are two men or a misprint.
- `cal.1962-07-31.china-leadership-9` (p. 927). The page prints 郅顺义, not the line's 郭顺义. The correction holds (`kind: correct`). I made the note's sentence plainer: "The nianpu prints 郅顺义".
- `cal.1963-07-24.china-leadership-4` (p. 977). The page prints 张毓芬, not 张统芬. The correction holds. The reader's note said Mei Wengang, Lu Peixin, Wang Yaotong and Yao Yi had been given their readings, but the patch left them as characters alone. I added the four readings. From the same page I also added who Huang Zhensheng and Zhang Yufen were: the head of Xinhua's Prague bureau and a reporter, both also reporting for *Renmin ribao*. I also added that Liu Daoyu was a graduate student in the Soviet Union.
- `cal.1962-05-22.china-leadership-2` (p. 331). The page prints 易卜拉欣·扈利. The reader wrote "Ibrahim Huri", a guessed Arabic form that no source gives. The owner ruled on Nov. 21, 2026 that a foreign person no evidence identifies takes the Pinyin of the characters in italics, then the characters. I changed the line to *Yibulaxin Huli* 易卜拉欣·扈利. I dropped the reader's rewording of the note, so the original "Check: the ambassador's name in Roman letters" stays as it was and nothing is listed in `settles:`. I added a Check: `cal.1962-04-17.china-leadership-8` gives the Syrian Ambassador as 易卜拉欣·雇利, from the Chen Yi nianpu, p. 914, so the two may be one man.
- `cal.1963-08-29.china-leadership-6` and `cal.1963-12-06.china-leadership-3` (II, 310 and 332). The diary prints 柯生同志 on both days, and no note on either page says who he was. Ke Sheng 柯生 holds, and the Checks already in the notes stay. If he turns out to be a foreigner, the owner's form for an unidentified foreign name would apply instead.
- `cal.1965-01-10.china-leadership-2` (p. 1079). All six readings hold. The page calls the four the relatives' representatives (家属代表), and the line already reads that way.
- `cal.1967-07-03.china-leadership-2` (p. 1192). The page prints 遭达林, so "Zao Dalin 遭达林 (so printed)" holds. Zhang Ruilian 张瑞琏 also holds.
- `cal.1966-09-30.china-leadership-4` (p. 505). The page prints 谢氏娇. The reader said this person had no name entry. That is wrong: the register has `ta-thi-kieu`, Tạ Thị Kiều, and `cal.1962-11.vietnam-hanoi` names her as a guerrilla praised at the Nam Bộ conference. The 1966 page calls this person a South Vietnamese woman combat hero, and 谢氏娇 reads Tạ Thị Kiều in Sino-Vietnamese. That is the evidence the owner's rule asks for, so the line now gives her romanized name alone, as that rule says. I tagged `name:ta-thi-kieu` and added her to "Names:". I dropped the tag `ok:name-untagged`. The note keeps the characters and a Check that says how she was identified.
- `cal.1960-11-12.china-leadership-7` (p. 843). The page prints 幼瓦底—杜钦纽. A Burmese name is a phonetic transliteration, so it takes the Pinyin in italics with no quotation marks: *Youwadi Duqinniu*. The reader had used quotation marks, which the owner keeps for Japanese, Korean and Vietnamese names. The reader's Check stays, worded more plainly.
- `cal.1961-04-08.china-leadership-10` (p. 866). The page has 州长欧根. Ou Gen 欧根 holds; he was a Chinese citizen, so the plain Pinyin is right.
- `cal.1962-12-12.china-leadership` (II, 232). Page and note 1 confirm the characters and that all four were Central Committee members. I struck the reader's edit. The line already had the owner's form for unidentified Japanese names: the Mandarin reading in quotation marks, then the characters ("Shengu Jin" 深谷进, "Xiguan Ren" 西馆仁, "Gangben Bozhi" 冈本博之, "Pingwei Xinxing" 平苇信行). The reader replaced three of these with Hepburn readings (Fukaya Susumu, Nishidate Hitoshi, Okamoto Hiroyuki) that come from no source it read; its note says a web search found nothing. The owner's rule says a Japanese name takes the reading a source or the tree gives, and the tree has none of the four. In place of the edit, I added a Check saying that their Hepburn readings wait on a Japanese source.
- The brief's examples Lin Shaonan 林少南 (p. 1096) and Xiao'er 小二 (diary II, 61) were already read. Both pages bear them out.

## The rule I did not follow from the batch brief

The batch brief asks for "Japanese names in Hepburn". The owner's ruling of Nov. 21, 2026 (the entries guide, "Characters") says a Japanese name takes the reading a source or the tree gives. With no such source, it takes the Mandarin reading in quotation marks. Under R0 the owner's words win, so the four Japanese names stay in that form.

## What the merger must do

- Merge the patch as it stands. It has no combine or resolve to settle.
- Owed under R20 (the owner, Dec. 3, 2026): every person an entry names gets a `name:` tag and, if needed, a row in `sources/people.yaml`. The reader added none. I was told to change no file but this patch and this note. These persons still need rows and tags: Zhang Jihui, Wu Shengkai, Li Weibin, the two Li Shiying, Li Baocheng (1960-06-21); Zhi Shunyi, Dong Cunrui, Zhang Jihui (1962-07-31); Huang Zhensheng, Zhang Yufen, Lu Haoqing, Mei Wengang, Lu Peixin, Wang Yaotong, Liu Daoyu, Yao Yi (1963-07-24); *Yibulaxin Huli* (1962-05-22); Ke Sheng (1963-08-29, 1963-12-06); Yu Ling, Geng Shufang, Han Siguang, Shi Juying, Wang Min, Yi Chengxin (1965-01-10); Liu Yi, Zao Dalin, Zhang Ruilian (1967-07-03); *Youwadi Duqinniu* (1960-11-12); Ou Gen (1961-04-08); the four Japanese Central Committee members (1962-12-12); Lin Shaonan (1965-04-12); Xiao'er (1961-08-22).

## Left, waiting for a Sonnet reader first

Under the owner's rule of Nov. 28, 2026, an audit makes no first reading. These lines name persons by characters alone, and the reader did not read them. Each waits for a Sonnet reader, then an Opus audit.

- The January 1960 lines from *Renmin ribao* and *Cankao xiaoxi*, which the reader listed: `cal.1960-01-06.testing-4` (安德逊), `cal.1960-01-06.south-asia` (the Ceylonese ministers, and 梅迪瓦克), `cal.1960-01-06.soviet-union-9` (吴千吞昂), `cal.1960-01-07.jewish-diaspora` (巴兰), `cal.1960-01-07.laos-6` (冯非特), `cal.1960-01-08.china-propaganda` (the two East German writers).
- January 1960 lines the reader missed: `cal.1960-01-07.space` (让格洛维奇) and `cal.1960-01-08.comecon-3` (哈里托), both from *Renmin ribao*.
- Lines from the Chen Yi nianpu the reader missed: `cal.1961-04-11.china-leadership-9` (普贵忠, head of the Chuxiong prefecture); `cal.1966-06-11.china-leadership-6` (寒峰, acting mayor of Baotou); `cal.1967-07-05.china-leadership-3` (傅体广, chargé d'affaires in the GDR). The last is on p. 1192, the same page as the July 3 entry.
- The Hepburn readings of the four Japanese members of 1962-12-12 need a Japanese source.
- I found the missed lines by scanning every calendar line for a run of characters not preceded by a romanized name, then reading the hits that follow a role word or name a person. Terms such as 哨兵 (sentry) and 护士长 (head nurse) are not names.
