# Audit of R27 batch t (Nov. 28, 2026)

The patch audited: `inbox/2026-11-28-r27-t.yaml` (the reader's note: `notes/r27/rest-t.md`). An earlier audit of this batch was stopped part way; it left no note, and I audited the patch whole as it stood. Corrected in place. It now holds 58 edits: the reader's 57, of which 18 are changed, and 1 new edit on an entry the reader left as it stood. Every edit sets `n` only. `./bib patch-check` ends at 0 errors and 58 warnings; each warning is the standing notice that an edit sets only `n`. Not merged, built or committed.

## What I checked

- Every base against the tree on Nov. 28, after the nations' tags were renamed. All 57 bases were current. The new edit carries the rev `./bib show` printed. The patch sets `n` only, so the renamed tags are untouched.
- Every edit against R27, rulings 14, 19 and 76 to 89, and the cards of the works it names, and every year and kind of printing the reader wrote against the cards, `notes/r27/rest-works.tsv`, `notes/r27/copyright-pages.md` and the book-check files. Every "copyright page seen" the reader wrote (the Deng, Chen Yi, Chen Yun 2015 and Zhu De 2016 chronologies, Wu Lengxi, the 2001 *Waijiao dashiji*, Cong Jin) is borne out by `rest-works.tsv`. The 1984 economic chronology's 内部发行 is recorded there too.
- The scholars' notes on which the reader's "Made public" sentences rest, in the owner's copies (text layers):
  - MacFarquhar, *Origins* III: the text and notes of pp. 3 (n.14), 11 (n.3), 12 (nn.9, 10, 13), 16 (nn.38, 39), 22 (nn.61–65), 23 (n.9), 24 (nn.12, 15, 16), 27 (n.34), 39 (n.2), 40 (n.8), 91 (n.6), 103 (nn.79, 80), 125 (nn.33–36), 210 (n.12) and 403 (n.26).
  - Chen Jian, *Zhou Enlai*, 456–458 and nn.59, 65, 66 and 67.
  - Teiwes and Sun, *The Tragedy of Lin Biao*, 190–191 and nn.50, 52, and the bibliography's entry for Huang Yao's *Luo Ruiqing* (vol. 46 of the *Renwu zhuan*, 1991, as the card has it).
- I read no copyright page of my own. I did not open Zhang's chapter or Guan's book, which the reader did not open (see "What waits").

## What holds

The reader's handling holds for these entries:

- the three Yang Shangkun diary entries (2001, the first edition, marking not seen), with their settled Checks;
- the earlier chronologies named in `cal.1960-09-27.china-leadership`, `cal.1960-12-29.china-leadership` (Deng, 2009), `cal.1960-11-09.china-leadership-3`, `cal.1960-11-26.china-leadership-5` and `cal.1960-12-14.china-leadership` (Chen Yi, 1995);
- the three Chen Yun 2015 entries, with the 2000 edition behind "To check:" and a Check (ruling 89(3));
- the five Zhu De entries and the three pingtan entries, with the 1986 and 1983 editions as Checks (rulings 14(c), 89(3));
- `cal.1960-09-20.china` (abroad, Zhang, 1998; in China, the 2001 *Waijiao dashiji*);
- `cal.1960-09-30.china-leadership-2`: MacFarquhar's n.3 cites *Origins* II, 323 and the 1991 *Chronology* for the slogan's genesis and its first official use, which is the Center's comment of Sept. 30 on this report;
- `cal.1960-10.china-leadership-2`: Jian's n.59 cites the Zhou chronology and *Bujinde sinian*, 230 for Zhou's ruling on the Food Ministry's figures;
- `cal.1960-11-03.china-leadership`: MacFarquhar's n.9 (Xu Dixin, 1980, misdating it to December; the *Baike nianjian*, 1981) is the note for the Twelve Articles;
- `cal.1960-11-15.china-leadership-2`: n.10, the *Baike nianjian*, is the note for the "five winds" directive;
- `cal.1960-11-24.china-leadership`: n.6, the education chronology (1983), is the note for the conference;
- `cal.1960-12-24.china-leadership`: n.13 (the *Dashi nianbiao*, 1987; *Huainian*, 1980; the 1984 chronology) is the note for the conference's opening;
- `cal.1960-12-29.china-leadership-2` and `cal.1961-01-30.china-leadership`: nn.15 and 16 cite the commerce chronology (1990);
- `cal.1960-12-30.china-leadership`: Jian's n.65 cites the 2000 Chen Yun chronology (Jian's list of abbreviations gives the 2000 edition), and `-2`: n.66 cites Lei Renmin's piece in *Bujinde sinian*, 254;
- `cal.1961-01-19.china-leadership`: n.12 (Gu Mu in *Womende Zhou zongli*; the commerce chronology for the work conference);
- `cal.1961-01-20.china-leadership`: n.2 names the *Shuxin xuanji* (1983) as printing the letter in full;
- `cal.1961-01-20.china-leadership-2`: n.38's third item is the economic management chronology (1986), the earliest of the three;
- `cal.1961-02.china-leadership-2`: n.34, the grain work volume (1988);
- `cal.1961-02-05.china-leadership`: n.8 cites *Mao Zedong he tade mishu Tian Jiaying*, 45 (1989);
- `cal.1961-02-06.china-leadership-2`: n.12, Jiang Kunchi's article (1994);
- `cal.1960-12-05.china-leadership-6`, `cal.1960-12-30.china-leadership-3` (in Hong Kong, *Mubei*, 2008; in China, 2023: ruling 78), `cal.1961-01-01.china-leadership`, `cal.1960-12-29.china` (Dikötter, 2010: an act before villagers, ruling 78), `cal.1960-11-02.china-leadership` and `cal.1960-11-10.soviet-union` with their Checks.

Of the four entries left unchanged, three hold:

- `cal.1960-11.soviet-union`: the conference's holding and its statement were reported at the time; the tree cites the Soviet home service's report of Jan. 19, 1961.
- `cal.1960-12-05.china-leadership-5`: the two *Cankao ziliao* items are the pieces Mao's letter speaks of, not printings of the letter.
- `cal.1961-02.china-leadership-17`: rationing by coupon in a city is done before the public at large (like the queues of ruling 84(3)).

## What I changed

- `cal.1960-09-20.soviet-union`. The tree already ties *Dangdai Zhongguo waijiao*, 118 (1987) to this entry through Zhang's n.96. Under ruling 83(3) the work the note names is the printing. Now "Made public: *Dangdai Zhongguo waijiao*, 118 (1987; marking not seen)". A Chinese printing came first, so one year serves. The Check names the next in line: abroad, Zhang (1998); in China, Wu Lengxi (1999).
- `cal.1960-11-10.china-leadership-4` and `cal.1960-11-15.china-leadership-5`. Teiwes's n.52 is the one note for the paragraph on Lin's opposition and Mao's comment of Nov. 15. It cites *Luo Ronghuan zhuan*, 576 (1991). Now "Made public: *Luo Ronghuan zhuan*, 576 (1991; marking not seen)", with a Check that names the next in line (abroad, Teiwes, 1996; in China, the 2023 *Wengao*).
- `cal.1960-12-14.china-leadership-2`. Huang Yao (1991, in China) came before Teiwes (1996), so the "abroad" half is struck and one year serves. A Check names the next in line. The 2023 *Wengao* stays as the first open printing of the text.
- `cal.1961-01-08.china-leadership-2`. MacFarquhar's n.9 cites *Bujinde sinian*, 253–54 for the call from Kunming, and Li Ping (1994) for Lei Renmin's mission. Jian's n.67 cites Lei's own piece in *Bujinde sinian*, 254 for the mission and its report. Now "Made public: *Bujinde sinian*, 254 (1987), Lei Renmin's own account, cited by Jian, 458 n.67c", and that item is added to "To check:".
- `cal.1961-01-15.china-leadership`. The Check on *Origins* II, 142–44 is struck: n.39's "cf." compares the slogan of 1959, and *Origins* II ends in 1960. Added "Printed for internal circulation: the report as the Center approved and sent it down, Jan. 15, 1961" (rulings 80, 86(1)).
- `cal.1960-10-27.china-leadership-2`. Added "Printed for internal circulation: the directive as the provincial committee sent it, Oct. 27, 1960" (ruling 85).
- `cal.1960-09-30.china-leadership-2`. The report was printed "from the Center's document" with its comment of Sept. 30. Added "Printed for internal circulation: the report as the Center sent it down with its comment, Sept. 30, 1960" (ruling 80).
- `cal.1960-11-15.china-leadership`. The comment, too, is printed from the Center's document, so the Center's issue of November 1960 now stands before the 1996 *Wengao* under "Printed for internal circulation:". The reader's Check asked whether Cong Jin prints the comment or only reports it. A report counts as a printing (the owner, Nov. 21), so the Check now asks whether Cong Jin's pages name this comment, and names the next in line (1996).
- `cal.1960-10.china-leadership-12`. This entry is on the same page of *Mubei* (I, 332) as `cal.1960-08-28.china-leadership-6`, for which the audit of batch s found no note of its own and applied ruling 84(2). It now has the same form. "Made public:" names the Anhui article, 7 (1986), a source Yang names for the section. One Check gives the next in line (*Dangdai Zhongguo Anhui*, then *Mubei*, 2008), and a second asks for the year of *Dangdai Zhongguo Anhui*.
- `cal.1961-01-23.china-leadership-2`. The preface was printed in 1961 as He Qifang's. Nothing read shows that the printing marked Mao's part, so the act (the meeting and Mao's added paragraph) is first shown by *Huainian Mao Zedong tongzhi*, 218 (1980), which MacFarquhar's n.65 cites. This is the same rule the audit of batch s applied to Liu's unsigned note. The 1961 printings are now a sentence of their own. The reader's Check on whether the paragraph is in the printed preface is replaced, because MacFarquhar quotes it from *Peking Review* (n.65) and the *Wengao* prints it from the *Renmin ribao*. The new Check asks whether the 1961 printing showed the paragraph as Mao's.
- `cal.1961-02.china-leadership-5`. MacFarquhar's n.33 (Griffith, 73) follows Li's public praise of the Albanian leaders, not his counsel. Added "Made public (Li's counsel and his silence at Tirana): *The Artful Albanian*, 244 (1986)", from n.34. Griffith is now named for the speech. A Check asks which note covers the counsel.
- `cal.1960-12-09.china-leadership-11`. The reader split one meeting into two printings (the meeting, 1997; Peng Zhen's presence, 2012). Ruling 86(3) says one year serves within one act, so the sentence now names the Zhou chronology (1997) alone. The cite's own parenthetical already says that the Zhou chronology does not name Peng.
- `cal.1961-01-24.china-leadership-2`. The reader named the Chen Yi chronology for a banquet that the line does not hold. The batch s audit struck "the dinner" from a sentence for the same reason. The sentence now names the Chen Yi chronology (1995) as the work that names Zhou's banquet for the Panchen Lama that noon. A Check asks whether that banquet is the occasion of the talk. If it is not, the next in line is the Zhou chronology (1997).
- `cal.1960-11-26.china-leadership-10`, `cal.1961-02-06.china-leadership-8`, `cal.1961-02-06.laos-2`. The Wilson Center sentences now use the tree's form: "Made public: the cable (the transcript), in the Wilson Center Digital Archive (year posted not found; see Check)". The archive refused this machine again (the proxy gave 502; the umd.edu address gave 403).
- `cal.1961-01-19.china-leadership`. "Cited by n.12b" now names the work and page in full.

## What I added (an entry the reader left)

- `cal.1961-01-15.china` (gambling in Hunan, known from a provincial archive file). The reader took it for an open act. But it was a crime under the law of the day, done before villagers and known only from a record, so it keeps "Made public:" (rulings 78, 84(3)). Added "Made public: Dikötter, 204 (2010, the first edition)".

## Struck

Nothing was struck from any line. These sentences or parts that the reader wrote were taken out: the Check on *Origins* II (Jan. 15); the "abroad" half (Dec. 14); the Peng Zhen half (Dec. 9); "the banquet" as a part of the act (Jan. 24); Griffith as the source of Li's counsel (Feb. 1961); the reader's Check on the printed preface (Jan. 23).

## What waits (for a Sonnet reader, then an Opus audit)

- Zhang's chapter in *Brothers in Arms*, 214–215 and nn.95–96, and Guan, *Vietnamese Communists' Relations with China*, 167–168 and nn.56–59. The reader wrote that neither is on the Drive. Both are, by the inventory of Nov. 25 (the EPUB of *Brothers in Arms*, and Guan's PDF; their book-check files are `westad-brothers-in-arms.md` and `ang-vietnamese-communists-relations.md`). They bear on `cal.1960-09-20.soviet-union`, `cal.1960-09-20.china`, `cal.1960-11-02.china-leadership` and `cal.1960-11-10.soviet-union`.
- *Dangdai Zhongguo waijiao*, 118 (1987), and its kind of printing (`cal.1960-09-20.soviet-union`).
- *Luo Ronghuan zhuan*, 576 (two entries) and Huang Yao's *Luo Ruiqing*, 210–212 (`cal.1960-12-14.china-leadership-2`): whether their pages name the acts.
- Floyd, 286–295; Penkovsky, 242; Whiting, 518–519 (`cal.1960-11-10.soviet-union`).
- The NCNA report of Nov. 2, 1960 (BBC SWB, FE/480): whether it reported the banquet for Hồ. If it did, the act was open (`cal.1960-11-02.china-leadership`).
- Cong Jin, 534–536 (`cal.1960-11-15.china-leadership`); *Huainian Mao Zedong tongzhi*, 218, and the 1961 printings of the preface (`cal.1961-01-23.china-leadership-2`); *The Artful Albanian*, 244, and Liu Xiao, 106–109 (`cal.1961-02.china-leadership-5`); *Bujinde sinian*, 230 and 254 (three entries).
- The Anhui article, 1986 no. 1, p. 7, and the year of *Dangdai Zhongguo Anhui* (`cal.1960-10.china-leadership-12`).
- The Chen Yi chronology, 855, against the Zhou chronology, 386 (`cal.1961-01-24.china-leadership-2`).
- The 1986 Zhu De chronology (five entries), the 1983 pingtan collection (three), and the 2000 Chen Yun chronology (four). Also the copyright pages of the 2001 Yang Shangkun diary and the 1997 Zhou chronology, which are not on the Drive.
- The Wilson Center's posting years (three entries; the host refused this machine).

## For the owner (defaults taken)

- Ruling 83(3) is applied where the scholar's note names one work, not several. That work is named as the printing even though no one has read it, with a Check that names the next in line (`cal.1960-09-20.soviet-union`, `cal.1960-11-10.china-leadership-4`, `cal.1960-11-15.china-leadership-5`, `cal.1960-12-14.china-leadership-2`). To overrule: name only a work whose page has been read.
- Ruling 86(3) is applied to an entry whose line is one person's presence at a meeting (`cal.1960-12-09.china-leadership-11`). The meeting's first printing serves, though that work does not name him. To overrule: let the person's presence take its own year.
- Gambling known only from an archive file keeps "Made public:" (`cal.1961-01-15.china`). To overrule: treat it as an open act, like queues.

## Noticed in passing (outside R27)

- `cal.1960-11.soviet-union` has no tags at all: no `polity:` and no `vis:`.
- `cal.1960-11-03.china-leadership`: MacFarquhar's n.9 opens "Ibid., pp. 136–72". The tree reads the "Ibid." as Song Renqiong's memoirs, but it may be the *Guofang Daxue cankao ziliao*, vol. 23, which n.8 cites. If that volume prints the Twelve Articles, it is likely a printing for internal circulation.
- `cal.1960-12-24.china-leadership` notes the 1984 chronology's internal printing beside an open printing of 1980. The note is harmless, but the internal printing is not the earlier one.
- `cal.1960-12-14.china-leadership-2`: Mao's note sends the resolution to be printed for the Party, government and army. The Military Commission's circulation would be "Printed for internal circulation" (ruling 86(1)), but nothing read gives its date, so I added nothing.

## Disregarded under R0

Nothing in the brief narrowed what is an entry. I used the batch's fault codes only to find the entries.
