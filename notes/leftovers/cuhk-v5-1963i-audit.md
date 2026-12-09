# Audit of run v5-1963i (Opus, Dec. 9, 2026)

Patch `inbox/2026-12-09-cuhk-v5-1963i.yaml`, corrected in place; `patch-check` 0 errors, 4 warnings. Reader's account: `notes/book-checks/qian-xiangli-lishi-de-bianju.md`, "Run v5-1963i". Nothing merged, built or committed. Done between 6:00 and 6:20 a.m. Pacific.

## What was read

Only the reader's own pages, read again: Qian 424 (PDF = printed + 10, held), as a page image with its note; *Jianguo yilai Mao Zedong wengao* XVI, 435–436 (PDF = printed + 25, held), as page images with nn.1–3; *Mao Zedong waijiao wenxuan* 473 and 503 (PDF = printed + 17, held), as page images; the *Mao Zedong zhuan* epub, vol. V ch. 71 (part 0089), as text, for the Cambodian passage and n.25, the n.44 passage, Deng's remarks and n.49, and the book's judgments on the third, seventh and ninth commentaries, the reply of July 1964 and the closing paragraph. No other page or record was read (step 2a). The tree's entries of each day touched, the ledger, and runs v5-1963e to h and v5-1964-65g to o (queued and merged) were searched for doubles.

## Changes, each with its page

- **The Cambodian comment: re-dated and split (Mao zhuan, V, ch. 71 and n.25).** The reader's `cal.1963-08-01.china-polemic` ("By Aug. 1") is now `cal.1963-07-31.china-polemic` ("By July 31"). The tree's `cal.1963-07-31.china-leadership-2` (from the Wengao, XVII, 24, read by an earlier run) already reports the same words, a compromise hoped for and the hope gone with Khrushchev's approach to the West a fact, carried from a Cambodian source in Xinhua's *Cankao ziliao* of July 31 and printed in the *Renmin ribao* Aug. 1. The Mao zhuan's n.25 cites the same *Renmin ribao* of Aug. 1. So the two books tell one item, and its earliest report in hand is July 31 (R15a: dated by the report). The ledger claim for Aug. 1 is dropped and July 31 claimed (`./bib ledger drop|add`).
- The new entry's line holds only the comment. The *Renmin ribao*'s printing of Aug. 1 is a separate act (R17) and is already a sentence of the July 31 entry, so it is not repeated. "Neutral in the dispute" is the book's description, not part of the event, and is cut. The Pinyin "Jianpuzhai Dianxunbao" is cut: it is not the paper's name in any script it used. The line gives the characters as printed, with "Check: the name". Two Checks state the clash: the book calls it a paper's comment, the Wengao a news-agency dispatch; the day rests on the *Cankao ziliao*. "To check" now names the *Cankao ziliao* of July 31 beside the *Renmin ribao* of Aug. 1.
- A `follows`: Mao's note on the dispatch (`cal.1963-07-31.china-leadership-2`) comes after the comment, by that entry's own words (a reception after its transmission, R25c).
- The cite on `cal.1963-07-31.china-leadership-2`: the parenthetical now says what the book bears (the compromise hoped for, the hope gone) and what it does not (the opening of the talks, the dispatch, Mao's note, Wu Lengxi). The `on:` words stay as the reader wrote them, since `patch-check` requires them to begin at a clause.
- **Luo Ruiqing with He Long (`cal.1962.china-army`, Qian 424).** Kept as an entry. The page dates the press coverage, "after that, to 1964", and R18 gives no ground to take it out; the guide on glosses says a condition a source dates is an entry, not gloss. On the span: the record gives no single day, so the entry is dated by its start, fall 1962, the same `at` as the fall entries beside it. `when` is now "1962, fall", and the line says "From this fall to 1964 the papers often report ...". Each report in the papers is its own entry once a reader has the papers (a Check says so, beside the reader's "To check"). The characters are dropped, because the tree gives both men's names in characters in `cal.1962.china-leadership-65`, in the simplified form, and the page's traditional forms would differ. "Made public: at the time, in the papers" is struck: "Made public" is for private acts (R27), and press reports are public.
- **Wu Lengxi's account (Mao zhuan, V, ch. 71 and n.44).** The add-words on `cal.1964-07-05.china-leadership` now open "By Wu Lengxi's account" (R24). It is his later recollection of what Mao said at the meeting, so it is the meeting's record, not gloss (R19b), and it is named as his.
- **Nov. 18, 1962 (Wengao XVI, 435–436).** Run h has merged since the reading. Both entries are in the tree, so this patch now drops run h's Checks that the Wengao answers, by `edit` with `settles:` (bases 4e97fb1e and 98299f14), before the add-words. On `cal.1962-11-18.south-asia`: dropped "Check: the occasion and the words: not in the book." On `cal.1962-11-18.south-asia-2`: dropped "Check: the name: the book says only "the President" ..." (n.2 names 拉达克里希南, Radhakrishnan) and "Check: the occasion and the words: not in the book." The merger has nothing left to drop. Two wording fixes: Nehru's quoted words are given as "by the *Cankao ziliao*'s quotation", not "report"; Radhakrishnan presides at the opening of the term at the university (主持...开学典礼), not over the university.
- **Montgomery (Waijiao wenxuan 473).** The add-words on `cal.1961-09-22.china-leadership-3` are now "Montgomery speaks." Mao's having read the speech is said the next day, in the talk at Wuchang. Run o (pending) already adds it to `cal.1961-09-23.china-leadership`, from the same page. Kept here, it would put the next day's act into the banquet's entry and double run o.
- **Aug. 29, 1963 (Waijiao wenxuan 503).** The add-words were checked against the page and are held. A `names` op adds Hồ Chí Minh, whom the new words name. Run o's patch adds him too, but it is not merged.
- **Deng's remarks (n.49).** The gloss is now dated "by 1993", the year of *Deng Xiaoping wenxuan*, III, which the book cites. The book's "twenty-odd years later" is kept, and the gloss says the book gives no day (R19b). The talk is after R1's span, so it is gloss, not an entry.

## Held as the reader wrote them

- The six glosses each give the book's own later judgment (R19b), checked against the ch. 71 text: the third commentary, the seventh (Mao's added sentence), the ninth (the fifteen points), the reply of July 1964, and the closing paragraph. Each is on the entry the judgment is about. The reply's gloss stays on `cal.1964-07-28.china-leadership`, where the reply is adopted and sent. The closing lesson stays on the Zhenbao entry, `cal.1969-03-02.china-leadership-5`: the book ends its sequence there ("直至...珍宝岛"). None of the six entries had a gloss, and no other queued patch sets one on them.
- The add-words on Aug. 29, 1963 (503) and the Check on the university's name.

## For the merger

- `./bib resolve cal.1962.china-army --take keep`: the press coverage is not Ye Qun's report, Mao's arrangement, Lin's telephone call, his proposal of He Long or the marshals' answer (`cal.1962.china-leadership-65`, `-62`, `-69`, `-70`).
- The two `edit` warnings ("sets only n") are expected: they drop answered Checks, and both list them in `settles:`.
- No duplicates to combine.
- Persons with no name key: none. Every name tagged (Khrushchev, Dulles, Luo Ruiqing, He Long, Hồ Chí Minh, Nehru, Radhakrishnan) has one.
- Works with no card (none made): *Deng Xiaoping wenxuan*, vol. 3 (Renmin chubanshe, 1993), cited by the Mao zhuan, V, ch. 71 n.49. Wu Lengxi, *Shinian lunzhan* (n.44) has a card, `w.lengxi-shinian-lunzhan-1956-1966`, and `cal.1964-07-05.china-leadership` already cites it at 779–784. Whether those pages give Mao's words on successors was not checked here (no first reading); the new words cite the Mao zhuan only.

## For the session

- `cal.1963-07-31.china-leadership-2` puts the *Renmin ribao*'s printing of Aug. 1 into a July 31 entry (R17). Whether it becomes its own Aug. 1 entry is for the session; this audit did not change a tree entry's words.
- The Cambodian paper's name in Latin letters: a reader with the *Renmin ribao* of Aug. 1, 1963 or the *Cankao ziliao* of July 31 should settle it. That may be a French-language Phnom Penh daily, but that is a guess from memory, not read, and is not in the entry.

## Waiting for a Sonnet reader (an audit makes no first reading)

- Wengao XVI, 436 n.3: the Cairo paper *al-Gumhuriya*'s call for an unconditional China-India cease-fire, carried in *Cankao ziliao* no. 5406 of Nov. 19, 1962 (by Nov. 19, R15a). The reader read the page and neither entered it nor passed it over. The tree has it only as the object of Mao's note in `cal.1962-11-19.south-asia`. It is a dated event of its own (R5).
- *Deng Xiaoping wenxuan*, III, 291, 294–95: the day of Deng's remarks, for the gloss on `cal.1963-09.china-leadership`.
- The *Renmin ribao* of Aug. 1, 1963 and Xinhua's *Cankao ziliao* of July 31, 1963: the Cambodian comment, its source and its day.
- The papers of fall 1962 to 1964: the reports of Luo Ruiqing with He Long, each its own entry.

## Passed over

The reader listed none. No item on the reader's pages was passed over on any ground. One item was missed: the *al-Gumhuriya* call, above, which waits for a reader. Qian 424's line that Lin Biao's discontent with Luo began here is Qian's judgment. Run o's audit (pending) put it in the gloss of `cal.1962.china-leadership-65`, so it is not missing.

## R0

Nothing in the brief narrowed what is an entry; nothing was disregarded.
