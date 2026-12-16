# Audit of Li Zhisui, reader 2k (Dec. 10, 2026; Opus)

The patch `inbox/2026-12-10-li-zhisui-2k.yaml` was corrected in place. `./bib patch-check` shows 0 errors and 4 warnings; the warnings are the two same-day flags named under "For the merger". Nothing was disregarded under R0. No op names an entry that reader 2j adds or edits, so nothing waited on the merge of 2j.

## What was checked

- The English edition, printed pp. 425–43, as text from the Drive copy (PDF page = printed page plus 52 here).
- The Chinese edition, pp. 412–27, as page images (PDF pages 237–44; two printed pages to a PDF page). Pp. 416–18 are the part title and blanks.
- Every entry the patch touches, and every entry the reader said already holds what these pages tell, as `./bib show` prints them; the ledger for Nov. 1965 to Jan. 1966; the calendar's cites of English 433–43 in every file.
- `tools/bib/loose.py` (`at_for`) for the `at:` of "Nov., early" and "Dec., end"; `tools/bib/dayorder.py` for the morning range of Jan. 1.

## The new entries

- **`cal.1966-01-01.china-hai-rui`, Li reads Yao's article at Shixi.** The event holds under R5 (the 2j audit's grounds). The bounds hold: after the printing of Nov. 10, 1965 (English 440; Chinese 426), and at Shixi, which Li left on the morning of Jan. 1, 1966 (437). "By Jan. 1" is R15's loose date written in R15a's form, as the 2j audit accepted for "By Nov. 13"; the Check now gives both bounds. The reader's note said Li left Shixi for Nanchang; he left it for Wang's village and went to Nanchang from there, so the wording is corrected. The line now opens with the place, Shixi 石溪, as the tree's Shixi entries do, and drops "It is" for the house's clipped form. The quotations in the note were cut to a few words each. The 1994 gloss holds (R19b): Li's puzzlement is his later account of his state of mind, not an act of the day. The gloss quotes Li's reason, that Mao "had promoted the traditional operas about Hai Rui"; 2j enters that promotion as an act of its own (`cal.1960-11-13.china-mao`). The new entry does not repeat it: 2j's entry is Mao's act, this one Li's reading. The note's link to the Peking reprint pointed to no entry; it now points to `cal.1965-11-29.china-leadership-2`.
- **`cal.1965-11.china-four-cleanups`, Wang Dongxing summoned.** The line holds against English 433. `at:` was `before 1965-11-11`; "Nov., early" takes `before 1965-11-01` by the house rule (`loose.at_for`, and the guide's "Loose dates"). Corrected. The variant from the Chinese edition (419, the end of November, by telephone from Peking) holds. The Check on Hangzhou holds and now says what the diary settles: Yang Shangkun's diary has Wang at Peking on the afternoon of Nov. 2, then Nov. 4 and 8, taking over the General Office's work. So the summons came by Nov. 2. That bears out the English's early November against the Chinese edition's end of November, and Peking against Li's Hangzhou for where Wang went first. The Chinese also has Wang expect to be back in a few days (419); its words are added to the note.
- **`cal.1965-12.china-leadership-28`, Wang shows Li the navy papers.** It is distinct from `-27` and from `-23` (R17). `-27` is Wang telling Li the news on his return (433–34). `-28` is a different act: Wang hands Li a paper to read (435–36; Chinese 421). Li does not put the two in one sitting; he tells of the papers two pages later, as the way he learned "more". `-23` is an acquaintance's visit to Luo at the Shanghai meeting, another act altogether. So the reader is right: after the merge, `./bib resolve cal.1965-12.china-leadership-28 --take keep`. The Chinese edition has one document, not several, and has Mao write his comment "on the report" (毛在報告上批) just after Ye Qun's report to him; that is added to the Check. The `follows` on `-27` holds; its basis now cites 435 and 433–34.
- **"Dec., end" with `at: before 1965-12-21`.** Both `-27` and `-28` are right. The house rule reads "end" as late in the month, and late is placed before the 21st (`loose.at_for` gives `before 1965-12-21` for "Dec., end"; `notes/briefs/loose-pass.md`, L3a). The reader's doubt, that "end" should sit after the 21st, is not the rule. Nothing changed.
- **`cal.1966-01-01.china-four-cleanups`, the New Year's walk.** The morning range is the band's own (`band_range`). The village is named in the Chinese edition, 後田村 (422) and 後田大隊 (423). Its Pinyin, Houtian, is the series' form for a Chinese place (R19a), so it is now in the line, and the reader's Check asking for its name in Latin letters is dropped. The note's parentheticals now say which edition bears out which words: the English gives no name, and the Chinese has no meat and flour.

## The `follows` the reader dropped, and the split of `cal.1966-01-01.china-mao`

- The reader was right not to put the 3 a.m. entry after the walk. A clock time places an entry (R25c), and 3 a.m. comes before the morning.
- The real fault was in the tree's entry. `cal.1966-01-01.china-mao` held several acts under one hour, 3 a.m.: the summons and the provincial committee's call (3 a.m.), the failed calls (two hours), and the officer's arrival at the village and the departure. Li has the officer arrive when the dumplings were almost made (437, "When we were almost done"), after the morning's walk. R25b says to split such an entry.
- It is split. `cal.1966-01-01.china-mao` keeps the id, the hour, the bibliography and the gloss, with the summons, the call and the failed calls. The edit is `kind: correct`; the note's new sentence names page 437 as the record that puts the arrival after the walk. The new entry `cal.1966-01-01.china-mao-2` (claimed in the ledger) has the officer's arrival and the departure, with no hour, and `follows` the walk. The day now reads: the call (3 a.m.), the walk (morning), the arrival and the departure.
- The Chinese edition (423) names the officer: Zhang Zhenhe 張鎮和, head of the Shangrao prefecture's public security office. He is the Zhang Zhenhe of `cal.1965-07.china-leadership-5`. The name is in the new line (R33a). It also has the provincial committee's office telephone Qianshan county a little after 3, where the English has the call go to the Shangrao public security. That is a variant on the old entry, and Chinese 423 is cited there.

## The ops on entries already in the tree

- **The add-words on `cal.1966-01-09.china-mao-cr`.** It holds: English 442 has Li promise to read the pamphlet again and Mao tell him to take another look and then say what he thinks, in the same talk, after "awfully tough". The Check holds: Chinese 427 goes straight from "they" to the sleeping pills.
- **The Check on `cal.1965-12-01.china-leadership`.** It holds for the Chinese (421: Ye Qun flies from Suzhou at the end of November; 毛贊同葉的說法). But the English says the same, "Mao sided with Ye Qun" (436), and both editions show his siding by the written comment, which may be the comment of Dec. 2 rather than a view given at the hearing. The Check is rewritten to say so, citing both editions. It stays a Check, not a variant, since it is not clear the two speak of the same act.
- **`cal.1965-12.china-leadership-27`.** The reader called it already in and cited; it cited the English only. Its line lacked what Wang told Li of his own appointment (433). Added: "Wang Dongxing named in his place." (English 433) and "Yang moved to Guangdong." (Chinese 419). Chinese 419–20 is cited for the whole line: the return at the end of December, the four men, the meetings, and Wang's wish to sit out the storm in the country (420).
- **`cal.1965.china-leadership-14`**, Luo's message to Ye Qun through Liu Yalou. English 436 and Chinese 422 bear on it, as Wu Faxian's charge, and it cited neither. Both are cited, each with a parenthetical that says so. The Chinese gives Luo's four points.
- **`cal.1965.china-army`**, Luo's outburst when Lin was too ill to see him. Its line says "as told to him". Both editions tell it inside Wu Faxian's charges (English 436; Chinese 421–22). A Check now says so, and the Chinese is cited for Luo's words.

## Passed over

The reader's list has no rows. It says nothing on English 437–43 or Chinese 419–27 is left, and that English 425–36 and Chinese 412–15 are in the calendar. That is mostly true; the cites of English 433–43 across the calendar bear it out. These items were missed, on no ground R18 gives:

- Chinese 422 (with English 436): Liu Yalou, gravely ill, tells Wu Faxian of Luo's four points for Ye Qun (Wu's charge as Li gives it). Liu died May 7, 1965, so it is dated, loosely. No entry holds Liu's telling; `cal.1965.china-leadership-14` is Luo's message, and `cal.1965-12.china-leadership-4` is Wu's charge of December.
- English 438, Chinese 423: the drive of Jan. 1 from Houtian to Nanchang: the mud road in the rain, a quick meal at the Shangrao guesthouse (專區招待所), then a gravel road. The arrival at midnight is `cal.1966-01-02.china-mao`; the stop is not entered (R16).
- Li's later judgments on these pages, which no gloss yet holds (R19b): on the mission's being wrong and absurd from the start (425); on the "four cleanups" at the team level and the class labels, a "tragic farce", and his alienation and growing dissatisfaction with the Party (427–29; Chinese 413–15); his boredom, anxiety and alienation through November and December (433; Chinese 419); his fear that a purge of Luo's and Yang's people might reach him (434; Chinese 420); Luo "never in any real sense disloyal" to Mao (435; Chinese 420); and his unease at Nanchang with all of Mao's staff replaced (438).

No row was passed over as out of the span, and no dated event was left as a lead (R50). The reader's one lead, the village's name in Latin letters, is not a lead: the Chinese names it, and the name is now in the line.

## For the merger

- `./bib merge --auto inbox/2026-12-10-li-zhisui-2k.yaml`.
- Then `./bib resolve cal.1965-12.china-leadership-28 --take keep`: Wang showing Li the navy paper, a different act from `-27` (Wang telling Li the news) and from `-23` (a visit to Luo in Shanghai).
- And `./bib resolve cal.1966-01-01.china-mao-2 --take keep`: the officer's arrival at the village and the departure, split from `cal.1966-01-01.china-mao` under R25b, the morning walk between them.
- There are no duplicates to combine.

## Persons with no name entry

- Zhang Zhenhe 張鎮和, head of the Shangrao prefecture's public security office (Chinese 423; English 425, 437, unnamed at 437). He is named in `cal.1966-01-01.china-mao-2` and `cal.1965-07.china-leadership-5`, and tagged in neither. The row for `sources/people.yaml`: `zhang-zhenhe: {name: Zhang Zhenhe, chars: 張鎮和, polity: prc}`. Once it is in, the tag `name:zhang-zhenhe` and "Zhang Zhenhe" in "Names:" go on both entries.

## What waits for a Sonnet reader

These were on the reader's pages and were not entered. Each goes to a Sonnet reader and then to an Opus audit.

- Chinese 422, English 436: Liu Yalou, gravely ill, tells Wu Faxian of Luo Ruiqing's four points for Ye Qun, by Wu's charge as Li gives it. Before May 7, 1965.
- English 438, Chinese 423: Jan. 1, 1966, the drive from Houtian to Nanchang, with the meal at the Shangrao guesthouse.
- The glosses (R19b) for Li's judgments on English 425–29, 433–35 and 438, and Chinese 413–15, 419–20, listed above under "Passed over", each on the entry it bears on.

## Scratch

The copies and page images were in a directory of the scratchpad, deleted before this report.
