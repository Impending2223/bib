# Audit of Li Zhisui, reader 2i (Dec. 10, 2026; Opus)

The patch `inbox/2026-12-10-li-zhisui-2i.yaml` was corrected in place. The ops held for the merge of 2h were audited with the rest and then moved into the patch (see "The held ops"). `./bib patch-check` shows 0 errors. Nothing was disregarded under R0.

## What was checked

- The English edition, as text and as page images: pp. 440–43, 462, 466, 477–79, and the notes on 647–48. The notes are Anne F. Thurston's (639, "Notes by Anne F. Thurston"). Page 71 was read for the date of Mao's advice to Li to study history.
- The Chinese edition, as page images: pp. 426–27, 447, 451, 457 (the notes to the chapter that holds 451), 462 and 465 (the note to 462).
- Pu Weihua (Bu Weihua) p. 78, and p. 77 for whose account it is (Zhang Chunqiao, the afternoon of May 6, 1966).
- Qian Xiangli pp. 276, 379 and 412.
- Every entry the patch touches, as `./bib show` prints it, and the ledger for the days of the new entries.

## The reader's question: 毛曾親自大力鼓倡海瑞的戲 (Chinese 426)

It means the play, not Hai Rui the man. 戲 is the head of the phrase: Mao himself had strongly promoted the Hai Rui play. The next sentence opens 這齣戲的編劇吳晗, "the writer of this play, Wu Han", so the Chinese takes it as the one play, Wu Han's. The English (440) has something else: Mao "had promoted the traditional operas about Hai Rui". The reader's Check cut the phrase to 毛曾親自大力鼓倡海瑞 and rendered it "urged Hai Rui strongly". That Check is replaced. The Chinese sentence on the play as Wu Han's answer to Mao's call (這新編的《海瑞罷官》一戲，是吳晗響應毛的號召) agrees with English 442, so it is now a cite of the reader's added words, not a Check. A shorter Check asks when Mao made the call, which neither edition dates.

## The reprint of November 1965

- Li's "that night" is the night of January 1966. The Chinese says so plainly: 毛那晚極為光火, Mao was very angry that night. So Li is no witness to Mao's displeasure in November. The two cites on `cal.1965-11-23.china-leadership` now hold only that the Peking papers would not print the article for nineteen days. The words 毛那晚極為光火 and "Mao furious" are out of them.
- On `cal.1965-11-29.china-leadership-2` the cites now hold only the nineteen days (nineteen days after Nov. 10 is Nov. 29). Mao's claim that his word brought the reprint stays in the variants on Nov. 26.
- Pu 78 is Zhang Chunqiao's account to the Politburo, May 6, 1966. It says Luo Ruiqing came to Shanghai on Nov. 25 or 26; Chen Pixian talked with him; Luo telephoned Peng Zhen; Chen also told the Premier; and the Peking papers began to reprint on Nov. 29, nineteen days on, "under the Premier's urging" (在總理的督促下). The reader read the page and cited it on neither entry. It is now cited on Nov. 29 for the day and the nineteen days, and on Nov. 26 for Zhou's urging. Its call is Luo's, not Zhou's, so it is also a variant on the Nov. 26 line.
- So three accounts stand on Nov. 26: Zhou calls Peng Zhen (MacFarquhar, Jian, Dikötter, Pu 18); Luo calls Peng Zhen and Zhou urges the reprint (Zhang Chunqiao, by Pu 78); Mao's word brought it (Li, both editions). The two Li variants are kept. The Chinese variant's words are now closer to the page: it was Mao who spoke, and only then, nineteen days on, did the article appear in Peking.
- `cal.1965-11-26.china-leadership-3` had Li 440–41, "cited by" Dikötter 49 n.16a, behind "To check:". Li has now been read there (442), and he does not bear out Zhou's call. An `edit` (base a79d8ea6) takes the item out of "To check:". The Check that says what Li gives, and the variants, stay.
- `cal.1965-11-25.china-leadership-3`: the parenthetical on Pu 78 said Luo "telephones Peng Zhen and tells the Premier". The page has Chen tell the Premier (陳又告訴了總理). An `edit` (base d8408432) corrects the parenthetical.
- Luo's call to Peng Zhen (Pu 78) stood only in that parenthetical. The reader read the page, so the call is entered: `cal.1965-11-25.china-luo-ruiqing`, Nov. 25 with a Check (Zhang gives the 25th or 26th), placed at Shanghai and Peking, after `cal.1965-11-25.china-leadership-3` by Zhang's words 陳丕顯先和羅談了 (Chen talked with Luo first). The page's other items are in the tree with Pu 78 cited: the pamphlet (`cal.1965-11-24.china-leadership-3`) and the scholars shown the article (`cal.1965-11-07.china-leadership-5`).

## The new entry, `cal.1966-01-09.china-mao-4`

- The line held. Wu Han's characters are now 吳晗, as the Chinese prints them, not 吴晗.
- The Check said Li puts the talks after Mao's encouragement "to him" to study history. The English does not say to whom. Li tells of that advice at their first talk (71). The Check now says so, and says the Chinese has no such words.
- The variant (Chinese 426, Li present "many times") is right.

## The letter of July 8, 1966

- `cal.1966-07.china-mao-cr-6`: the Chinese cite's parenthetical had the letter going first to Zhou and Kang Sheng. That bears on `cal.1966-07-08.china-leadership`, where 2h put it as a Check, not on this entry, so it is out. The Chinese has Mao forbid the letter's circulation, 禁止流佈. That is the entry's own act, so it is now in the line by `add-words` (R33b): "He forbids its circulation."
- `cal.1966-07.china-mao-cr`: the cite's parenthetical repeated the variant. It now points to it. The variant is right.
- The note to p. 462 (English 647, Thurston): by other sources Mao showed the letter to Zhou Enlai, who in turn told Lin Biao. The reader read it and did not enter it. That ground is not one R18 gives. It is now cited on `cal.1966-07-11.china-leadership-2`, on Mao's showing the letter and on Zhou's telling Lin. The same note names an English text of the letter in *Issues and Studies*, January 1973. That is now in the "To check:" of `cal.1966-07-08.china-leadership`, with the card `w.issues-and-studies-taipei`. The note's report that some in the West hold the letter a forgery, and that Li does not agree, is Thurston's later comment. It is now a gloss paragraph on `cal.1966-07-08.china-leadership`, dated 1994 (R19b).

## Mao's moves, July to December 1966

- English 477 ends a chapter. The Jade Spring move and Diaoyutai are both on 478 (the chapter's first page, which prints no folio). `cal.1966-07.china-mao` cited 477 and `cal.1966-07.china-mao-2` cited 477–78. Both now cite 478, by `edit`. The map row of `-mao-2` follows, with the line's new hash.
- `cal.1966-07.china-mao-2`: the line had Jiang Qing in "villa 1". The page image of 478 prints "villa number 11", and the Chinese 十一號樓 (462). The `edit` is `kind: correct`, and the note now says where the number is printed. The reader's Check for it is dropped.
- The Chinese (462) names Kang Sheng, Wang Li, Guan Feng and Qi Benyu as already moved in, with Jiang Qing and Chen Boda. The note to 478 (English 648) puts Kang Sheng in Building 8 and Chen Boda in Building 15. The Chinese has the same note (465 n.1, 康生住八號樓，陳伯達住十五號樓). The reader had these in a Check. They are the scene of the entry's act, so they are now in the line by `add-words`, with a `names` op for the four.
- The Chinese quotations were mended to the page: 毛懷疑 (the reader dropped 毛), 沒住幾天，毛說這裏有毒 (no 便; 裏, not 裡), 又沒有住多久, 這裏住得比較久.
- Chinese 462 also has the move to the indoor pool near the end of 1966, and calls it his last residence in Peking. The reader read it. It is now cited on `cal.1966-12.china-mao`, on the move and on the stay.

## Tao Zhu and Tian Jiaying (Chinese 451, 457; English 466, 647)

- The Chinese quotation on `cal.1966-07.china-leadership-42` joined two sentences that the page keeps apart. Wang arranges to go to meet Tao (汪約我次日與他一起去接陶), and Li tells Tao of Mao's words in the car from the airport (到飛機場接陶後，在去中南海的車上). The cite now quotes each as printed.
- Wang's word that Tao comes the next day from Guangzhou (陶鑄要第二天才由廣州到北京), and the rooms made ready for Tao in the West Building of Zhongnanhai (中南海的西樓), belong to the day before, `cal.1966-07.china-leadership-41`. They are now in its line by `add-words`, with the Chinese cite. The English (466) has neither Guangzhou nor the West Building.
- The note to p. 466 is on English 647, not 648, and in the Chinese on 457, as note 2. The Check on `-42` is rewritten with those pins, and without the Guangzhou words, which went to `-41`.
- The note dates three acts. The reader read it and entered none of them. Tao's appointment of May 23 is now cited on `cal.1966-05-23.china-leadership-2`, part 2. His leaving for Hangzhou on June 9 is cited on `cal.1966-06-09.china-leadership-5`. His arrival in Peking on June 4, missing from the tree, is entered: `cal.1966-06-04.china-leadership-11`, claimed in the ledger. Its note says the sources are not named, and that the tree has Tao in Peking by June 6.
- The note to p. 465 (English 647; Chinese 457 n.1) gives, from Chinese sources, Wang Dongxing sending Wang Li and Qi Benyu to seize Tian Jiaying's papers on the afternoon of May 22, the search running into the night, and Tian's suicide early on May 23. The reader read it and used none of it. It is now cited on `cal.1966-05-22.china-leadership-2` and `cal.1966-05-23.china-leadership-3`. Wang Dongxing's part and the night search are added to the May 22 line (R33b), with name tags for Wang Dongxing and Li Zhisui.

## The held ops

- The Jiajing likening, on 2h's `cal.1962-01.china-seven-thousand-8`. The reader's words ("They compare Mao with the Jiajing emperor who dismissed Hai Rui") are now closer to English 441: "They liken Mao's dismissal of Peng to the Jiajing emperor's dismissal and imprisonment of Hai Rui." They go after the first sentence, not after "By Li Zhisui's account." The Chinese (426) has something else: many cadres held that Mao, like Jiajing, lacked the grace to take criticism. That is now a variant on the new words, not a Check. The English gives that last thought ("Neither accepted criticism with grace", 441) as Li's own. The gloss of `cal.1966-01-09.china-mao-cr` now says the Chinese makes it the cadres' view.
- The four `src` placements on `cal.1962-07.china-leadership-11` hold. Pu 78 is Zhang Chunqiao's account: Jiang Qing saw the play in a theater in 1962 and criticized it; the Peking committee knew. Qian 379 has her see it on July 6, 1962, call it a grave political problem and report to Mao, who paid no heed. Qian 412 traces the criticism to July 1962: she slandered the play to Mao, who took no stand. Qian 276 has her tell Mao to his face before Aug. 5; he neither agreed nor refused. Each bears only part of part 1, as its parenthetical already says. They are moved in as the reader wrote them.

## For the merger

- Merge after 2h. This patch carries the ops that were held for it.
- After the merge, `./bib resolve ID --take keep` on `cal.1966-01-09.china-mao-4`, `cal.1966-06-04.china-leadership-11` and `cal.1965-11-25.china-luo-ruiqing`. Each is a distinct act. The first is Mao's talks with Wu Han, not his criticism of the book (`-mao`), the new title (`-mao-2`) or the night of Jan. 9 (`-mao-cr`). The second is Tao's arrival, not the Standing Committee meeting, the Peking committee's reorganization or the campus events of that day. The third is Luo's call, not Chen Pixian's talk with him (`-3`) or the navy and Xiao Xiangrong matters (`-10`, `-11`).
- Four `edit` ops change only `n` (Nov. 25, Nov. 26, `cal.1966-07.china-mao`) or `n` with the line (`cal.1966-07.china-mao-2`). Each takes something out or mends a pin, so patch-check's warning that they only add does not apply.

## Persons with no name entry

None. Kang Sheng, Wang Li, Guan Feng, Qi Benyu, Wang Dongxing and Tao Zhu all have keys.

## What waits for a Sonnet reader

This was seen in the audit and has not had a reader's first reading as an event: no Sonnet reader has read English 440, and reader 2i read Chinese 426 only for the question above. It goes to a Sonnet reader and then to an Opus audit.

- English 440 and Chinese 426: Mao himself had promoted the Hai Rui operas (English) or the Hai Rui play, Wu Han's (Chinese). It waits for a Sonnet reader, to set against `cal.1961.china-leadership-16` (Mao has Ma Lianliang to dinner and praises the play).
