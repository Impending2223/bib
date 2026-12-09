# Audit of run v5-1964-65l (Qian Xiangli, *Lishi de bianju*)

Patch: `inbox/2026-12-09-cuhk-v5-1964-65l.yaml`. Audited Dec. 9, 2026, on Opus. `./bib patch-check` ends with 0 errors and 5 warnings, all same-year flags (below).

## What I checked

I read again, as page images, the six pages the reader read: printed 378, 379, 391, 414, 416 and 417. The PDF page is the printed page plus 10 on all six. None of them has a footnote. I read no other page of the book and no other work.

For each op I checked the date, the place, the words, the names, the tags, the pinpoint and the Checks against the page. I compared each new entry with the tree's entries of its day, month and year, with the ledger, and with the patches of runs g (merged), h, i, j, k and m. No new entry doubles anything in the tree or in those patches.

## Changes, by page

### p. 378

- Jiang Qing's remark that Liu Shaoqi and his people kept a dictatorship over her for ten-odd years. The page says only "in the Cultural Revolution" (文革中). The reader's `when: '1966'` stated a year the page does not give. It is now `when: 1966–76, the Cultural Revolution`, the tree's form for this phrase (`cal.1966.china-propaganda`), with `date: '1966'` and the Check that it may fall after Jan. 19, 1970. "Liu Shaoqi and the others" is now "Liu Shaoqi and his people" (劉少奇他們). The thread `india-and-china-cultural-revolution` is right: its slug is odd, but it is the thread named "Cultural Revolution" under China, with 122 entries.

### p. 379

- The Red Guard pamphlet *Wenhua geming de weida qishou*: dated the same way, `1966–76, the Cultural Revolution`, since the page says only that Red Guards printed it in the Cultural Revolution. Qian's word that the figure of 1,300 is an exaggeration is the author's judgment, not part of the event. It moved from the line to a Commentary gloss (R19b). The "Circulated in China:" sentence is gone: that sentence is for a private act first printed in such a pamphlet, and here the printing is the event itself. The pamphlet stays behind "To check:", with its imprint in the Check.
- Jiang Qing watching plays before the Tenth Plenum: Qian's reading of it as diversion, a "cultural therapy," and his doubt that she watched to review, are the author's judgment. They moved to a Commentary gloss. Peking and Hangzhou are where she watched the plays, so they are the scene, not a subject: `place: [peking, hangzhou]` is set and the `ok:fields-place` tag is gone. The note pointed forward to the 1966 pamphlet entry; that link is gone (a note points back). The Check now says the page gives no start, only "at least before the Tenth Plenum." The date, 1962 with `at: before 1962-09`, stands.
- `cal.1961-06.china-propaganda`, *Li Huiniang*: the page bears out the whole line (summer 1961, Peking, Meng Chao, the tour, the praise, Zhou Enlai). The cite's parenthetical only repeated the line, so it is now a plain cite to 379. The play's source, *Hong mei ji*, is no act of its own; it is detail of the work past the house's compression (R33a).

### p. 391

- The Ministry of Culture's new Party group "smashed" a year later: holds. The page says 一年以後 after the group's formation in May 1965, so 1966 is the year the page allows. The thread, Opera reform (whose scope names the ministry purged), with Organization, is right. The Check now quotes the page's words.

### p. 414

- `cal.1960-11-13.china-leadership-3`: the reader's one add-words put Cai Xitao's retitling before the line's own sentence on the drafts' titles. It is now two add-words: Ma Lianliang's invitation after the first sentence, and the friend named, Cai Xitao, with the reason the page gives for the new title, at the end of the line, after "at a friend's suggestion." The Check no longer says "(no name entry yet)", which is bookkeeping and would show on the site. It now asks whether Qian's Cai Xitao and Zhong Kan's director of the Yunnan Plant Research Institute are one man. The tree's `cal.1961-04-14.china-leadership` calls Cai Xitao a botanist working in Xishuangbanna; that is not a page read for this entry, so the Check stays.

### p. 416

- Mao, May 1967, on the papers and the pamphlet: holds, words and date. `also:` is now the subthread `china-mao-cr` (Mao in the Cultural Revolution) in place of `china-mao`. The Check now also asks whether the remark was said in public and printed before 2008, since "Made public" rests on Qian alone.

### p. 417

- Mao, 1967, the article "no more than the signal": holds. `also:` is now `china-mao-cr`. The Check asks the same about publicity.
- One remark or two: the page gives two different quotations, one dated May 1967 (p. 416) and one dated 1967 (p. 417), with no source for either. Nothing on the pages says they are one talk. They stay two entries. The 1967 entry's Check now says that if a source shows the same talk, the two are one entry: the 1967 entry is then combined into the May 1967 one.
- Lin Biao's words on *Hai Rui* in the political report to the Ninth Congress: the reader was right that they are not a cite on `cal.1969-04-01.china-leadership-3`, which is Mao's bold-type passage quoted in the report. But they are not an entry of their own either. The report is one act, read on Apr. 1, and the tree records it as part {7} of `cal.1969-04-01.china-leadership` ("Lin Biao reads the political report."). By R17, ruling 114 and R59 item 4, a report summed up in one entry is not split into one entry for each of its points. I dropped `cal.1969-04-01.china-ninth-congress`, released its ledger claim, and put the words into the opening entry as add-words after "Lin Biao reads the political report.", cited to 417. Liu Shaoqi is already in that entry's tags and Names line. No `follows` is needed, since no new entry is made on that day.

## The gloss run i set, and what the merger does with it

Run i's patch sets Commentary glosses on `cal.1965-11-10.china-leadership` (Mao 1967; Lin Biao's report; Jiang Qing's later remark) and `cal.1965-11-23.china-leadership` (Mao, May 1967). These stay. They are later commentary on the 1965 events (R19b). The new entries are the 1967 remarks as acts of their own day (R5). The two do not double each other: one is what the words say of 1965, the other is when they were said.

After run i and this patch are merged, the merger edits the gloss on `cal.1965-11-10.china-leadership` (with the base `./bib show` then prints):

- The Lin Biao paragraph links `[[cal.1969-04-01.china-leadership-3]]`. That entry is Mao's bold passage, not the report's words on *Hai Rui*. Point the link at `[[cal.1969-04-01.china-leadership]]`, where the words now are.
- The paragraph "Mao (1967)" may take a link to `[[cal.1967.china-hai-rui]]`, and the May 1967 paragraph on `cal.1965-11-23.china-leadership` a link to `[[cal.1967-05.china-hai-rui]]`, in the same way as the Lin Biao paragraph links the report.

## Jiang Qing's "one Wu Han dug out, then a heap" (p. 417)

The reader left this as a lead for want of a date. That is no ground. The page says 後來 ("later"), after Yao Wenyuan's article of Nov. 10, 1965, and Qian sets the remark among the "later words" (後話), between Mao's remark of 1967 and Lin Biao's report of April 1969. The coarsest date the page allows is "Nov. 1965, after the 10th, or later": `date: 1965-11`, `at: after 1965-11-10`, `when: 'Nov., after the 10th, or later'`, with a Check on the year and on whether it falls after Jan. 19, 1970. It is an entry, in the Hai Rui thread with `also: [india-and-china-cultural-revolution]`, and its run i gloss paragraph stays. It waits for a Sonnet reader (below), since the brief has an audit list such an item, not enter it.

## Passed over

The reader passed nothing over on R18. The reader's "seen and not entered" list: the remark above (now waiting); the "it is said" that Mao received Ma Lianliang, which is already cited on `cal.1961.china-leadership-16`; the 1959 items on p. 414, before the span (R1). Those two grounds hold.

## What the merger must do

- The five patch-check warnings are distinct acts. Each takes `--take keep`:
  - 1966, Opera reform: the pamphlet (`cal.1966.china-opera`) and the ministry's Party group smashed (`cal.1966.china-opera-2`).
  - 1962, Propaganda and culture: Jiang Qing watching plays (`cal.1962.china-propaganda-5`) against Kang Sheng's warning to Meng Chao (`cal.1962.china-leadership-30`), the *Renmin ribao* letters (`cal.1962.china-propaganda`) and run 1962f's pending -2, -3 and -4 (Nie Rongzhen on the universities, the Propaganda Department on Zhou's account, Ke Qingshi's slogan).
- No combine.
- The gloss links above, after run i merges.

## Waiting for a Sonnet reader (an audit makes no first reading)

- p. 417: Jiang Qing's later remark, "one Wu Han dug out, then a heap" (一個吳晗挖出來，以後就是一堆啊). An entry dated Nov. 1965, after the 10th, or later, as set out above, with a Check on the year and the span.

## Persons named with no name key (for `sources/people.yaml` at the merge)

- Cai Xitao 蔡希陶 (p. 414): `cai-xitao: {name: Cai Xitao, chars: 蔡希陶, polity: prc}`. Once the row is in, tag him on `cal.1960-11-13.china-leadership-3` and on `cal.1961-04-14.china-leadership`, and add him to both Names lines.

## Works cited with no card

- The Red Guard pamphlet *Wenhua geming de weida qishou* 《文化革命的偉大旗手》 (Qian 379). No card found under its title. It stands behind "To check:" on `cal.1966.china-opera` as text until it is carded.

## Rulings and R0

R0 governed. The reader's lead for Jiang Qing's later remark rested on want of a date, which is no ground; it now waits as an entry. Ruling 114 and R59 item 4: Lin Biao's words are part of the one report, so they went into the report's entry rather than an entry of their own.
