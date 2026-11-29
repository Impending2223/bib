# Audit of the notes pass, February 1960 (trial A)

Patch audited and corrected in place: `inbox/2026-11-29-notes-trial-A.yaml`. `./bib patch-check` ends at 0 errors and 5 warnings: the reader's `edit` of cal.1960-02-07.soviet-union sets only `n` (it moves a cite out to the new entry, which is right); two new entries share a day and thread with an entry they are not (cal.1960-02-24.china-famine beside cal.1960-02-24.china-leadership-4; cal.1960-02-26.vietnam-congress-2 beside cal.1960-02-26.vietnam-congress), each flagged twice. The merger should settle both with `./bib resolve ID --take keep`. Nothing merged, built or committed.

## How the audit was done

The reader read no page except FRUS 1958–60, X, pt. 1, doc. 146. Its own note says so: the words it added rest on what earlier readers' parentheticals said of their pages. So I read every page the ops cite, against the images or the text layer of the owner's copies, and the records online: *Deng Xiaoping nianpu*, III, 1527–1531 (images; printed page = PDF page + 1328); *Peng Zhen nianpu*, IV, 3–5 (images; PDF page − 4); *Yang Shangkun riji*, I, 478–479, 484 (images; PDF page − 6); *Chen Yi nianpu*, 803–805 (images; PDF page − 13); *Zhu De nianpu xinbian*, 1762–1763 (images; PDF page − 6); *Liu Shaoqi nianpu* (1996), II, 478–479 (images; PDF page − 5); *Mubei*, I, 201 and II, 1084 (images); *Zhonghua renmin gongheguo waijiao dashiji*, II, 132 (image); *Jianguo yilai zhongyao wenxian xuanbian*, XIII, 45 (image); Jian, *Zhou Enlai*, 442, 445; Fursenko and Naftali, *Khrushchev's Cold War*, 258 and 591 (n.2 to p. 324); *One Hell of a Gamble*, 38; Guan, 135, 140–141; Friedman, 47–48; Westad, ed., *Brothers in Arms*, 380 (EPUB); Schattenberg, 151–152; *Prezidium TsK KPSS*, I, 435–436 and 1072, III, 83–84; Ritchie, ed., *Minutes*, 573; Young, 125; Morris, 201; Branch, 280–281; Kallina, 88; *Mao Zedong zhuan*, V, ch. 65 (EPUB); FRUS 1958–60, I, doc. 107; III, doc. 88; III microfiche supp., doc. 239; X, pt. 1, doc. 146. Each copy was deleted after use.

## Ops held, corrected, struck

The reader's patch had 171 ops: 92 `add-words`, 75 `names`, 2 `check`, 1 `add`, 1 `edit`.

**Held: 142** (70 `add-words`, 71 `names`, the `edit`). These include all the Deng Xiaoping and Peng Zhen additions to the Yang Shangkun tour entries except the six corrected below. Every one of them matches its chronology's item for that day. Also held: the Chen Yi, Zhu De and Liu Shaoqi additions (Chen Yi and Huang Yanpei on Feb. 1; Tan Zhenlin, Feb. 7; Zhu De at the Politburo and his banquet speech, Feb. 11; the five leaders with Liu, Feb. 12; the posts in Liu's notes 1–3, Feb. 12; Zhu De and the four days, Feb. 13–18; Xi Zhongxun, Feb. 13; Chervonenko and Chen Yi, Feb. 14); Yang Shangkun missing the photograph, Feb. 12; Mao's mess-hall proposal as Li Jingquan gave it, Feb. 14; the 169th Secretariat meeting and Peng's question, Feb. 29; Deng's report on his tour, Feb. 28; Chertok's account; Johnson's account to the Conference; Castro at the airport; Guan's dates for Khrushchev's tour; Ivory at Rock Hill; Mao reading to Mar. 6. Also held: the Feb. 7 `edit`, which takes the Kremlin clause out of that note.

**Corrected: 21.**
- The new entry cal.1960-02-08.soviet-union. The telegram names Toumanoff and Thacher with Lodge; they are now in the line. Troyanovsky came out of "Names:" because he has no name entry. Christopher's visit is now Khrushchev's remark. `also: [berlin-and-vienna]` added for the Berlin and summit talk. The parenthetical no longer repeats the line. A Check added: the telegram (para. 3) does not say whether Khrushchev's message that the President may travel anywhere was given at the Bolshoi, Feb. 7, or at the Kremlin. Everything else in the line is borne out by doc. 146, and so is the hour (4 p.m. Moscow, 13:00 UTC).
- cal.1960-02.soviet-union-2: "his second visit to Burma" is in Fursenko's note, not on p. 324. The cite is now 324 n.2.
- cal.1960-02-01.soviet-union: P 262/I (III, 83–84, not 83–96) tells the Foreign and Defense Ministries to redraft, within a week, the directives for the delegation to the Ten-Nation Disarmament Committee. The reader had "to draft the directives".
- cal.1960-02-01.sit-ins: Young has "twenty-five more" the next day.
- cal.1960-02-03.china-leadership-2: Deng reaches Yangjiang at noon, then visits the pig farm. The reader had him at the pig farm at noon.
- cal.1960-02-04.soviet-union, waijiao dashiji 132: the book names "Liu Xiao, Wu Xiuquan and others" (等), not the observers alone. The statement is reworded to the page.
- cal.1960-02-04.soviet-union, Guan: the reader dropped Võ Nguyên Giáp (there by NCNA's report) and Kang Sheng's speech, though the parenthetical it worked from had both. Both are added, with name tags.
- cal.1960-02-05.soviet-union: "It is later named for Lumumba" is struck. The renaming is a later act, and the tag would put Lumumba into February 1960. The admissions sentence is held, pinned at 47.
- cal.1960-02-05.china-leadership: Jian has Nehru hold the boundaries "demarcated", so that he could not "negotiate" them. The reader's quotation, "negotiated", was not the page's word.
- cal.1960-02-09.soviet-union-leadership: note 2 (I, 1072) gives Jan. 20 to Feb. 6 as the delegation's stay in India, not the whole trip (India and Nepal). The cite is now 1072 n.2, not 435–36 and nn.1–5.
- cal.1960-02-11.china-leadership: the diary's hour is now in the line: Zhou is back by air at 10:30 a.m. The entry's `time` is set by an `edit`.
- cal.1960-02-15.china-leadership-4: Deng "talks with" (谈话) the Hubei and Wuhan leaders. He does not "hear" them.
- cal.1960-02-16.china-leadership-2: Peng's chronology dates the bridge "Feb. 15 and 16", not the 16th. The words now say so.
- cal.1960-02-17.defense, the check: Kallina's passage is on p. 88 of the owner's copy, not 89. It tells of the answer to Symington's charge and says nothing of the question. The Check now says both.
- cal.1960-02-21.china-leadership-3, both additions: Deng and Peng were at "the Hefei special steel works" (特殊钢厂), not "the steel works", since the line names two steel works.
- cal.1960-02-21.china-leadership-4 and cal.1960-02-27.china-leadership-3: the visits are in the chronology's text and the posts are in its notes. The cites are now "1530 and n.1" and "1530 and n.2".
- cal.1960-02-25.sit-ins: Branch has Patterson summon Trenholm and order him to expel the students. The words now say that, as Branch's account, beside the Check already in the note on *Dixon*'s other account.
- cal.1960-02-26.china-leadership-3: Jian's quotation is now given whole ("creative development of Marxism-Leninism"). The words now say the account is Jian's.

**Struck: 8.**
- cal.1960-02.soviet-union-3: the `add-words` and its `names` op. Deng's speech of 1963 says "Meanwhile". It does not date the oral presentation. Its account of the dating is no part of the act, and the tags would put Deng and Khrushchev into an act of February 1960 that they are not part of. The note's existing Check (the notice read on Feb. 6) already deals with the day.
- cal.1960-02-09.defense-soviet-forces: the Check. FRUS 1958–60, III, doc. 88 is NIE 11-8-59 of Feb. 9, 1960. The supplement's doc. 239 is a different estimate, NIE 11-4-59, of the same day. The note's numbers are right.
- cal.1960-02-24.china-leadership-4: both `add-words`. The Guizhou first secretaries' meeting of Feb. 16–18 is already an entry, cal.1960-02-16.china-leadership-4. Yang Jisheng's words on deaths from hunger (in the body of II, 1084, not in n.15) describe a condition on that date, not the report. Under the entries guide's rule for a gloss, that makes it an entry of its own: cal.1960-02-24.china-famine (new, claimed in the ledger).
- cal.1960-02-26.vietnam-congress: the `add-words` and its `names` op. Macomber spoke at the Acting Secretary's staff meeting, which is another act. It is now its own entry, cal.1960-02-26.vietnam-congress-2 (new, claimed). That entry has Saccio's briefing and Macomber's remark from doc. 107, `follows` the report and points back to it.

**Added by the audit: 8 ops**, each resting on what the reader had before it. The two new entries above, and the `follows` link from the staff meeting to the report. The `edit` setting the Feb. 11 hour. Deng at the Shushan commune, Feb. 22, with its `names` op (cal.1960-02-22.china-leadership-2; the -3 parenthetical the reader used names Shushan). `follows` from cal.1960-02-12.china-leadership to -2: the photograph, then the report, on Deng III, 1528–29, with the Zhou chronology's "after the reception". A Check on cal.1960-03-01.china-leadership-6: Dikötter (309) has Xi Daolong's arrest in February 1960.

A point of method for the next run: `add-words` cites the work again beside its old parenthetical, so each note now carries both, and the parenthetical still repeats the words. R33a would leave in the parenthetical only what is the source's alone. Trimming it takes an `edit` of each note, which neither the reader nor this audit wrote.

## Entries missed

These are entries of the rows that the reader left as they stood and should have changed.
- cal.1960-02-10.china-leadership (Feb. 10–11): two days and three acts in one entry. It should be split (R17, R25b). The report to Mao on Feb. 10 is one act. On Feb. 11 the meeting heard Kang Sheng after Zhou's return at 10:30 a.m. (Yang, I, 478; Deng, III, 1528). Mao's meeting at Jijingkeng, 4 to 8 p.m., is another act. The split was not made because the Feb. 10 report rests on Zhou's chronology (II, 287–88), which nobody has read for this pass.
- cal.1960-02-08.china-leadership-3 and cal.1960-02-09.china-leadership-6: the reader left the arrest of Xi Daolong as "no day; for a reader of Dikötter". A month is a date (R15, R50). The arrest is already in the calendar on Mar. 1 (cal.1960-03-01.china-leadership-6), so the audit added a Check there.
- cal.1960-02-12.china-leadership: the order after the reception was missing. The audit added it.
- cal.1960-02-13.sit-ins: the figures are not in the line: forty at Woolworth's (Southern Regional Council, 11) and five hundred (Branch, 274). The two disagree, and neither page has been read. Left for a reader.
- cal.1960-02-13.testing: the *Times* gives 7 a.m. at Reggane, and the entry has no `time`. Left for a reader of the paper.
- cal.1960-02-15.voting-rights: the bill (H.R. 8315) and the post (Fort Crowder) are in the parenthetical, not the line.
- cal.1960-02.voting-rights: Fulbright on Ellender's four speeches in 125 hours (Woods, 48; 302). This is a figure, and perhaps an act of its own. Left for a reader of Woods.
- Seen on pages read, outside the rows: Peng Zhen was with Deng on Hainan and at Zhanjiang, Jan. 29 to Feb. 4 (Peng, IV, 3), and the Feb. 1–4 tour entries do not name him. The other dated items on these pages (Chen Yi, Feb. 8, 10 and 13; Peng, Feb. 28–29; Deng's grain command, Feb. 15) are already in the calendar.

The rest of the 64 unchanged entries were rightly left: their parentheticals give only where a document is printed, a page's wording, or the source's dating.

## Errors of fact

1. Prezidium, I, 1072 n.2 dates the stay in India, not the whole trip.
2. P 262/I: the order is to redraft within a week, on III, 83–84.
3. Friedman: the Lumumba name is later, and the tag was wrong for the date.
4. Brothers in Arms, 380: Deng's speech does not set the presentation in February.
5. The NIE Check confused two estimates of the same day.
6. Jian, 445: the quotation was misquoted.
7. Waijiao dashiji, 132: the observers were Liu, Wu "and others".
8. The new Lodge entry left out two of those present and named a person with no name entry; the day of one remark is not in the telegram.
9. Kallina: the page is 88, and it gives no question.
10. Three acts were put into other entries' lines: the Guizhou meeting, already an entry; Macomber's remark; Yang Jisheng's condition of the province.
11. Smaller errors of wording or pinpoint: Young's "more"; Deng at noon; "talks with" for "hears"; Peng's two days; the special steel works; the page and its note (Fursenko, Deng nn.1–2, Mubei n.15).

**Disregarded under R0:** nothing in the audit brief narrowed the work.
