# Audit of the notes pass, May 1962, trial A2, parts p3, p4 and g7

This audit covers three patches: `inbox/2026-11-29-notes-trial-A2-p3.yaml` (May 10 to 17), `-p4.yaml` (May 18 to 31) and `-g7.yaml` (14 China entries across the month). I corrected all three in place. Each now passes `./bib patch-check` with 0 errors and 0 warnings. I read every page any op rests on, as page images from the owner's Drive: the Deng Xiaoping nianpu, III, 1704 to 1708; the Peng Zhen nianpu, IV, 195 to 197; the Chen Yi nianpu, 916 to 919; the Zhu De nianpu (xinbian), III, 1836 to 1837; the Jianguo yilai Mao Zedong wengao, XVI, 290 to 292; and the Chen Yun nianpu (xiuding), III, 133. I also read Fursenko and Naftali, *Khrushchev's Cold War*, 434 to 437, in its text layer. The readers' page offsets held.

## A fault in every part: the Names sentence

In all three patches, every `names` op added the tag but gave no `add:` list, so the note's "Names:" sentence was never updated. Where the person was already tagged, the readers added no op at all. Either way, the people now written into the lines were missing from "Names:". I gave every `names` op its `add:` list and added the missing ops. Those are Chen Yi (May 1, 4, 8, 10, 28), Mao Zedong, Liu Shaoqi, Zhu De and Zhou Enlai (May 1), Chen Shutong (May 4), Zhu De (May 6, 13, 14), Peng Zhen (May 12, 17, 21, 22, 23, 26, 28, 29), Li Fuchun and Li Xiannian (May 12), Xie Fuzhi (May 17), Zhou Enlai and Ma Wenrui (May 21, 22), Wang Jiaxiang, Liu Ningyi, Wu Xiuquan and Luo Shigao (May 29), and Malinovsky and Gromyko (May 21, Soviet).

## Ops held

- p3: May 10 Xilou meeting, Deng Xiaoping attends. May 12, Deng presides and the meeting discusses the line for handling the flight. May 14, Zhu De presides and the session also decides appointments and removals. May 15, Deng presides, with his remarks on the state farms and the supply and marketing cooperatives.
- p4: May 19, Mao's earlier agreement and the telephone message to Yang Shangkun (Wengao XVI, 292 n.2). May 20, Khrushchev tells Gromyko on the flight and Mikoyan objects (Fursenko, 435). May 26, the Group revised the report and Mao approved it (Chen Yun, III, 133). May 27, the figures 10.56 to 10.72 million and 20 million.
- g7: May 1, Mao, Liu, Zhu and Zhou at the evening gala. May 1, Chen Yi with them when Quinim Pholsena is received. May 4, Chen Yi at the station, with the deputy heads named. May 6, Zhu De and Ulanhu at the Western Suburb airport. May 8 and May 9, Deng attends. May 8, Chen Yi with the nationalities groups. May 9, Chen Yi's praise of Czechoslovakia. May 23, Peng Zhen's remarks. May 25, Deng attends. May 28, Chen Yi speaks at the Afghan reception.

## Ops corrected

- p3, May 10, Han Ik-su's banquet: the words reworked to "Chen Yi 陈毅, invited, is there. At the Peking Hotel 北京饭店."
- p3, May 11, Deng's speech: the page says that seeing the difficulties, the cadres find no remedy and do not decide at once. The reader's "and not acting" was looser than the page, so I closed it up to the page's words.
- p3, May 12: "Peng Zhen there" added, from the Peng Zhen nianpu. For 处长 I wrote "section head" in place of "division head".
- p3, May 13: on Zhu De's page, the meeting is a joint meeting of the Politburo Standing Committee and the Secretariat, with Liu presiding. I added that.
- p3, May 17: the line already says that Zhou and Deng stress how long-term united front work is, so I took the repeat of "long-term" out of Deng's points. Two of the reader's phrases were not what the page says: "kept at their pay" (the page: placed, their pay and living kept) and "the two bodies perhaps 3,000" (the page: the two bodies' seats may be enlarged, Deng leaning to 3,000). I corrected both. I also added "Peng Zhen there" and "with the departments concerned" for Xie Fuzhi.
- p4, May 18: "Lunch follows." is now "Chen Yi and his guest lunch together after." The page says host and guest ate together.
- p4, May 22, 26, 28 and 29: "Deng presides" was the first mention of Deng in each line, so it now reads "Deng Xiaoping 邓小平 presides".
- p4, May 24, Mao's note: the reader wrote that the work conference "agreed fully" with the report. That is an error of fact. The draft says the Center (中央) fully agrees with the report, which the conference had discussed. I corrected it and tightened the rest of the passage. The figures (95 to 88 billion yuan, 45 to 42 billion) are right.
- p4, May 26, state farms: the reader had put "(the nianpu gives the two days together)" inside the line. I moved it out to a `check` op, which also covers Peng Zhen's remarks. I compressed Deng's points and kept their substance.
- p4, May 21, Soviet (Fursenko, *Khrushchev's Cold War*): I struck "After long debate Khrushchev calls a recess", and also "Mikoyan leads the opposition", which the line already states. The line, on *One Hell of a Gamble*, says "the majority for" and "the protocol signed by all". The later book has a Presidium session that recessed, with a unanimous vote only on May 24. Writing both into one line would make it contradict itself. That difference now stands as a Check. Kept: who was present, Khrushchev's words, the secrecy, the Soviet command, the timetable, the defense agreement, and Mikoyan's opposition to sending troops.
- g7, May 7: I struck "Li Xiannian also reports on readjusting the 1962 plan". Li Xiannian's report is already its own entry, `cal.1962-05-07.china-leadership-5`. I kept "Deng Xiaoping attends" and gave the same words, with the same page, to `-5`, since the page has Deng hearing both reports.
- g7, May 21, Secretariat: the reader cited all of this to the Deng nianpu, but "Peng Zhen and Zhou Enlai there" and Peng's remarks come from the Peng Zhen nianpu, IV, 196. I split them into two add-words ops, each cited to its own page. The reader had Deng saying teachers' quality is "the main point"; the page calls it an important aspect, so I corrected it. From the same Peng page, I added the Propaganda Department's charge to draft the points for rural cadres and peasants.
- g7, May 23 and May 28: I dropped the characters from the added names, because those lines carry none.

## Ops struck

- g7, May 7: "Li Xiannian also reports on readjusting the 1962 plan" (an entry of its own already).
- p4, May 21, Soviet: "Mikoyan leads the opposition" and "After long debate Khrushchev calls a recess" (both now in the Check).

## Rows the readers left, and what they should have done

These changes rest on pages a reader of this pass read. The Peng Zhen nianpu, IV, 196 to 197, was read by part g7.

- May 22 Secretariat (p4 read only Deng): from Peng, IV, 196 to 197, I added that Peng Zhen was there and Zhou attending, that the decision was adopted with Ma Wenrui to revise it and Zhou to settle the text, and the exchange between Peng and Zhou on teachers' years of service.
- May 26 and May 28, the state farms (p4): from Peng, IV, 197, I added Peng Zhen's remarks (May 26) and "Peng Zhen there" (May 28).
- May 12 and May 17 (p3): "Peng Zhen there", from pages the reader read.

The other rows left in these parts need no change. In the Yang diary rows (May 18, 21, 23, 26, 30, 31), the marked words are the notes' glosses of names, or the editors' marker for the work notes. In the Zhou Enlai waijiao huodong rows (May 20, 22), the marked words are hours already in `time`. On May 15, the parentheticals of the Maryland and Pennsylvania primaries and of the Hong Kong flight add nothing the line lacks. The May 10 and May 14 Church report rows, the May 10 Guan and Bird rows, the May 13 Reeves row, the May 11 Salinger row, and the Hanoi rows of May 17 and 30 have parentheticals that are witnesses or dates only. On May 11, Séguy (`cal.1962-05-11.china-leadership-4`), the Chen Yi nianpu calls him "general secretary" of the railway workers' union, where the line says "secretary". That is a candidate for a variant (R41), not a change, since the line has its own source. No row in these parts is missed for a change of substance on pages this pass read.

Rows in these parts that this pass did not read, and that wait for a first reading by a Sonnet reader: none whose parenthetical holds substance the line lacks.

## Errors of fact

- p4, May 24: the reader gave the full agreement with the report to the work conference; the Center gives it (Wengao XVI, 290 n.1).
- g7, May 21: the reader had Deng calling teachers' quality "the main point"; the page says an important aspect (Deng, III, 1706).
- g7, May 21: words from the Peng Zhen nianpu were cited to the Deng nianpu.
- g7, May 7: the reader added an act that is already its own entry (Li Xiannian's report).
- p4, May 21, Soviet: the reader's words would have made the line contradict itself (a recess, against "the majority for" and "the protocol signed by all").
