# Audit of run v5-1962m (Opus, Dec. 9, 2026)

Patch `inbox/2026-12-09-cuhk-v5-1962m.yaml`. The reader's section: "## Run v5-1962m" in `notes/book-checks/qian-xiangli-lishi-de-bianju.md`. After the audit, `./bib patch-check` shows 0 errors and 6 warnings.

## What I read again

- Qian Xiangli, *Lishi de bianju*, p. 248 and p. 287 with n.2, from the page images (printed page + 10 = PDF page; it held).
- *Liu Shaoqi zhuan* (1998), II, 897–902, footnotes included, from the page images (printed page + 37 = PDF page; it held).
- The entries the patch touches, by `./bib show`, and patch f's entries on the same events.
- I did not read the *Chen Yun zhuan*, the *Chen Yun nianpu* or the *Mao Zedong zhuan* pages the reader names in the section. No op of this patch cites them.

## What holds as the reader wrote it

- The Shanghai prices of 1965 (Qian 287 and n.2): pork 0.96 yuan, eggs 0.78, hairtail 0.30, each a market jin. The note's citation of Wang Yanqian, p. 187, is right.
- The new entry for Liu's drafting of the instruction (Liu zhuan 900), apart from the two changes below.
- The cites on Mar. 12 (900), Mar. 17 (901), Mar. 18 (899, 901) and Mar. 21 (901–02). Their parentheticals match the pages.
- The variant on `cal.1962-04-19.china-leadership`: Liu zhuan 901 dates the notice naming Chen Yun head Apr. 18.

## Changes, each with its page

1. `cal.1961-02.china-foreign-2` (the delegation to Moscow, Qian 248). The tag `vis:only:prc` came out. That tag says only China knew of the act at the time. A delegation to Moscow's public celebration was known to the Soviet side and was not secret. `polity:ussr` added. `place: moscow` set, since the book places the celebration in Moscow; `ok:fields-place` dropped. "Names: none." dropped from the note.
2. `cal.1965.china-economy-4` (Qian 287). The characters 市斤 added after "market jin", as the page prints them.
3. `cal.1962-03.china-retreat-1962-4` (Liu zhuan 900). The page says Liu wanted the three reports sent out to the whole country (转发全国). The line said "to the whole Party"; it now says the whole country, and names the reports as those of Feb. 26. The book gives no date for the drafting. It comes after the speeches of Feb. 26 and before the meeting of Mar. 12–13. The Check now says so. `when` stays "Mar., by the 12th", because `check` refuses a `when` that opens with February on a March `date`.
4. Cite on `cal.1962-02-21.china-leadership` (Liu zhuan 897–99). The parenthetical said Liu wanted "spending cut". The page has Liu say that revenue is to be counted only where it is sure and that every outlay is to be counted in full (支出要打足). The parenthetical now says that.
5. Add-words on `cal.1962-02-26.china-leadership-3` (Liu zhuan 899–900). Page 899 gives the six measures in Chen Yun's speech at Xilou. Page 900 says that on Feb. 26 he restated what he had said there. The words now say the six measures were first given at Xilou and restated on Feb. 26. The words used to say "the economic plan"; the page has the ten-year plan (十年经济规划, with n.1: the plan for 1963–1972), so they now say that.
6. `cal.1962-03-13.china-leadership` (Liu zhuan 900–01). The reader's add-words put two acts into one line: the meeting of Mar. 13, and Chen Yun's later refusal with Liu's answer, which the book does not date. Patch f already adds the same meeting words to this entry, from Qian. Patch f also already has two entries of their own for the other acts: `cal.1962-03.china-retreat-1962` (Chen declines; Li Fuchun first named head) and `cal.1962-03.china-retreat-1962-2` (Chen declines again; Liu's answer). So the add-words became three cites. One is on the Mar. 13 entry, for the meeting. One is on each of patch f's two entries, from Liu zhuan 901. The cites on patch f's ids wait in `inbox/deferred.yaml` until patch f is merged.
7. Add-words on `cal.1962-04-16.china-leadership-2` (Liu zhuan 902). The page says Deng Liqun gathered Chen Yun's talks from after the socialist transformation was in the main complete. The words said only "since the socialist transformation"; they now give the page's limit. The characters for Deng Liqun moved from the words to a `check` op. A `names` op adds Deng Liqun with the tag `name:deng-liqun`.
8. A `check` op on the same entry. The line names "Deng Xiaoqun", from the *Liu Shaoqi nianpu*, II, 553. Liu zhuan 902 quotes the letter itself and has Deng Liqun 邓力群, as the *Mao Zedong zhuan* and the *Chen Yun nianpu*, III, 132, do. I tried to correct the line by an `edit` (`kind: correct`). Patch-check refused it, because that edit must also add a note sentence naming the record, and it raised a conflict on `c` at the merge. I left the line as it is and wrote the Check. The merger or the next pass should correct the name to Deng Liqun 邓力群 and leave the Liu nianpu's reading in the note as a variant.
9. Two `to-check` ops for records the Liu zhuan cites and nobody has read. On `cal.1962-02-21.china-leadership`: Bo Yibo, *Ruogan zhongda juece yu shijian de huigu*, II, 1048 (898 n.1), and Deng Liqun, *Xiang Chen Yun tongzhi xuexi zuo jingji gongzuo* (1981), 4–5 (899 n.2). On patch f's `cal.1962-03.china-retreat-1962-2`: Deng Liqun (1981), 6 (901 n.3).

## For the merger

- Merge after patch f (`2026-12-09-cuhk-v5-1962f`). Three ops here name patch f's entries: two cites and one to-check.
- Keep (`--take keep`) the duplicate warnings on all three adds. None of them is a duplicate. `cal.1961-02.china-foreign-2` is the delegation sent to Moscow. Patch f's `cal.1961-02.china-foreign` is the thirteen cities, and `cal.1961-02.china-leadership` and `-5` are other events. `cal.1962-03.china-retreat-1962-4` is Liu's drafting; it is not Tian Jiaying's team (`cal.1962-03.china-leadership-3`), Chen Yun at Hangzhou (`-11`) or patch f's entries. `cal.1965.china-economy-4` is the Shanghai prices, and the other 1965 entries are other figures.
- Patch f's `cal.1962-03.china-retreat-1962-2` gives "Made public: [[w.liu-shaoqi-zhuan]], II, 901 (1998)". Liu zhuan 901 n.3 takes Liu's answer from Deng Liqun's book of 1981, p. 6. Once that book is read, Made public may be 1981. Likewise, Liu's words to Chen Yun at Xilou on the Feb. 21 entry come from the same book, 4–5 (899 n.2). That entry gives Made public 1989.
- Patch f's `cal.1961-02.china-foreign` (the thirteen cities' gatherings) carries `vis:only:prc`. Those were public gatherings, so the tag looks wrong, the same as in change 1 above. That is patch f's, for its auditor or the merger.
- Liu zhuan 901 dates the flight of Liu, Zhou and Deng to Wuhan, and their report to Mao, Mar. 16. `cal.1962-03-17.china-leadership` has the meeting on the 17th, and `cal.1962-02-24.china-leadership` (from MacFarquhar) puts the visit on Feb. 24. The tree's notes already set the Zhou nianpu's Mar. 16 against MacFarquhar's Feb. 24. No op added.

## Passed over

The reader listed none. On the pages I read again, one event the book dates loosely has no entry. Liu zhuan 902: after Liu came back from Wuhan (Mar. 18), he had Deng Liqun get a few people to find Chen Yun's talks and papers and edit and print them. That is before the letter of Apr. 16. It is an act of its own. The Apr. 16 line now holds only what Deng had finished by then. It waits for a Sonnet reader, then an Opus audit.

The 1958 founding of the Central Finance and Economic Group (Liu zhuan 900–901) is before the span (R1, R18). Qian 248 and 287 hold other events: Mao's talk with Chervonenko, the rally of Feb. 13, the banquet of Feb. 14, the thirteen cities, and Mao's and Zhou's speeches of Sept. 24–25, 1962. They are in the tree or in patch f, or the run for 1962 has them.

## Waiting for a reader

- Liu's instruction to Deng Liqun, after Mar. 18, 1962 (Liu zhuan 902), as above.
- Deng Liqun, *Xiang Chen Yun tongzhi xuexi zuo jingji gongzuo* (1981), 4–6 (card `w.liqun-xiang-chen-yun-tongzhi`), and Bo Yibo, *Ruogan zhongda juece*, II, 1048: not read; written as To check.
- The reader's "not done" item: a *Chen Yun zhuan* (2015) cite, sec. 30, on `cal.1961-01-18.china-leadership-5` and `cal.1961-01-19.china-leadership-8`.
- The *Chen Yun zhuan* (2005) pages Qian cites (II, 1233, 1311, 1316, 1318–19). The 2015 printing has no page numbers, so they stay unchecked.

## Persons with no name key

None. Every person the patch names has a key. Deng Liqun is `deng-liqun`.

## Works with no card

Wang Yanqian 王延謙, ed., *Woguo jin qishi nian wujia jianshi (ziliao)* (Shanghai: Shanghai shi qiye guanli xiehui caimao fenhui, no date), cited by Qian, 287 n.2. The new entry's note writes it out in full.
