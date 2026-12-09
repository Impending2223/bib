# Audit of run v5-1964-65k of Qian Xiangli, *Lishi de bianju* (vol. 5), Dec. 9, 2026

Patch: `inbox/2026-12-09-cuhk-v5-1964-65k.yaml`. The reader ran on Sonnet; this audit ran on Opus. It reread the reader's thirteen pages (430, 431, 483, 484, 485, 490, 491, 492, 495, 496, 497, 513, 514) from the page images, footnotes included. The PDF page is the printed page plus 10 on every page. The patch was corrected in place. After the corrections `./bib patch-check` shows 0 errors and 14 warnings.

## What was checked

Each new entry was checked for its date, place, words, names and tags. Each cite was checked for its page, its parenthetical and the part of the line it names. Each add-words was checked against the page and against the entry it joins. The "Passed over" rows were tested against R1 and R18. The leads were tested against R50 and against the tree. Every touched entry was read with `./bib show`, and the sibling patches (runs g, h, i, j) and the ledger were searched for the same events.

## Changes, by page

### P. 483, the industry entries

- The rule applied. R5 and R18 keep a dated figure or state as an entry; "a figure" and "a condition" are not grounds. The owner's ruling of Nov. 21, 2026 sends an author's own estimates and totals to the gloss of the most appropriate entry. Run h, whose audit is done, entered Qian's national figures for 1964 and 1965 as year-dated entries and put Qian's own reckonings in Estimates glosses. This audit follows the same line.
- `cal.1964.china-industry` (two-thirds of heavy industry's large and medium projects begun in 1958–60) stays an entry: it is a statistic for the nation to 1964 ("據統計"). The capacity shares counted to 1979 are a later total, so the gloss is now titled Estimates, not Commentary. The cite is now 483 alone: n.7 stands after the next sentence and its text is only a reference, so it is a To check, cited by 483 n.7. The Check now asks for the figure's source and keeps the misprint (煉鐵 printed for the first share).
- "Check: the day" was taken off the figure entries. A yearly figure has no day. Each now has a Check on its source, as Qian gives none.
- `cal.1964.china-industry-steel`: the alloy steels and the steels for the machine industry are "in this period" (這個時期), not "by 1964". The line now says so. "Steel and rolled steel" (鋼和鋼材) replaces "steel and steel products."
- The Wuhan and Baotou, Panzhihua and Anshan entries stay entries. They are events Qian dates loosely, and R18 gives no ground to take them out. But the reader's Checks said Qian dates them to "the readjustment years." The page does not: "this decade" and "this period" on p. 483 take in the Great Leap, which the next sentence puts in "this period." The lines now say "by 1965," and the Checks say the stretch is the decade to 1965. The Panzhihua entry now has `place: dukou` (the tree's form for the site) and `also: china-third-front`.
- `cal.1965.china-industry-4` (the ten big steelworks and the rest): "in the readjustment years" became "since 1957," the frame of Qian's comparison. The Check says Qian names none of the works.

### P. 484, Daqing

- Does "within a year" date Daqing to 1961? No. Qian writes that the field's area was proved and trial extraction made in one year (一年) after the Center's decision of 1960. That is a year's work from 1960, ending in 1960 or early 1961. The year 1961 is not on the page. R15 dates a stretch by its start.
- The entry was redated to `cal.1960.china-industry-oil`, "1960": "in the year after the Center's decision of 1960 to open the field." The ledger claim on `cal.1961.china-industry-oil` was released and the new id claimed. The "To check" line that named no work ("a field record") was folded into the Check.
- The add-words on `cal.1964.china-industry-machines` (the ten-odd branches) hold: same sentence as n.9.

### P. 485, the test of Oct. 16, 1964

- The cite holds, on the date. Its parenthetical "(the date)" was cut, since `on: date` says it.

### P. 431, Luo Ruiqing

- The add-words "The request is soon approved" on `cal.1965-12-17.china-leadership-2` was cut. The approval is a separate act (R17), and the tree already has it: `cal.1965-12.china-leadership-16`, "Dec., after the 17th," which cites Qian 431.
- The cite on `cal.1966-03-04.china-leadership`: the entry already cites Qian 431 for its third sentence (the forty-two face to face, Deng's going to the third front, Peng Zhen's absence, the fourth charge). The reader's cite added a second 431 item with a parenthetical that repeated the line. It is now the plain item 431, `on:` the first two sentences ("Peking." to "chairing jointly."). Merged, it joins the map's row for 431 and adds no text to the note.

### P. 514, Liu Shaoqi's remark

- Qian gives only the remark, "in his persecution" (在被難中), with no day, place or hearer. P. 514 does not bear out the tree's day, July 18, 1967, or the hearer, Wang Guangmei. The cite stands on the sentence, with the parenthetical "(the words only)."
- The reader's Check was cut. Qian does not disagree with the Liu nianpu; he says less. There is nothing to verify.

### Pp. 513–514, the April Fifth movement

- The gloss on `cal.1976-04-05.china-leadership-2` was reworded. Qian's point is about the writing of history. Research on the April Fifth movement is his valuable example of history that leaves room for society and the masses. The movement is "regarded as" (被認為) a model of the masses driving politics: that is others' view, which he reports. The reader's gloss had Qian himself hold up the movement as an example of a movement. The base `d506530f` is still current.
- R1: Apr. 5, 1976 falls in the primary season of 1976, and the tree holds the day. A gloss on the tree's entry is right; no new entry is needed.

### P. 491, the canal and Deng Jiaxian

- The add-words on the canal's first water (filmed; the peasants with basins and bowls) holds.
- Deng Jiaxian and Yang Zhenning, 1971: the row stands, out of the brief under R1. 1971 is outside Jan. 6, 1960 to Jan. 19, 1970, November 1970 and the primary seasons of 1972 and 1976. The page gives no month, so nothing puts it in a season that R1 names. The h audit's list called 1971 "within the span"; that was wrong. The 1999 medals and the 1959 oil find also stand as out of the brief.

### Pp. 430, 495–497, the army and Mao's works

- The cite of 430 on `cal.1961-04.china-leadership-25` was cut. Run g's patch cites the same page on the same entry (with a parenthetical), so the merged note would have printed 430 twice.
- The cite of 430 on `cal.1961-05-01.china-leadership-15` holds. Its parenthetical was cut short: Qian bears out the sorting by subject and one a day on Lin's instruction, not the matching of each day's pages, the man detailed, or the day.
- The date variant (1964, p. 496) on the same entry holds. Qian's p. 430 and p. 496 disagree with each other; p. 496 is the reading that differs from the tree.
- The Propaganda Department's report (`cal.1960-09-28.china-propaganda`): Qian bears out the report and its words, not the Center's approval of Sept. 28. The parenthetical says so. The add-words now says "The report asks" (the reader's "It asks" could be read as the Center), and gives the call to cadres and masses to study in earnest.
- The cite of 495 on the opening of the enlarged Military Commission meeting (`cal.1960-09-14.china-leadership-9`) was cut. Qian does not give Peking or the opening; he gives only the meeting's call, made "after" (隨後) Lin Biao's article of Oct. 1. The call now goes onto the tree's entry for the meeting's resolution of Oct. 20, `cal.1960-10-20.china-leadership-13`, by add-words, with a Check that Qian does not name the resolution. "All commanders" became "all officers and men" (全體指戰員); "the commander in all work" became "in command in all work" (掛帥).
- Zhang Aiping's *Zhongguo renmin jiefangjun*, 445 (n.21): the note's mark stands at the end of the Four Goods sentence on p. 496, not after the 1964 *Jiefangjun bao* sentence. The To check on `cal.1964-05.china-leadership-4` (*Mao Zhuxi yulu*) was cut. That entry already cites 430 and 496.
- The Four Goods lead was struck. The tree has the campaign: `cal.1961.china-leadership-84`, "1961, early," the army's campaign for "five-good soldiers" and "four-good companies." It now cites Qian 495–496 ("the campaign; not the date"). The mark of "good political thought" went into its line by add-words. Zhang Aiping, 445, went into its To check, and a Check asks when the mark was set. Want of a date was never a ground; the event was in the tree.

### Pp. 496–497, the song

- The entry holds. "Li Jiefu has no name entry" was taken out of the note, which the site prints. The "To check" line that named no work became part of the Check. The line now gives the lyric's order (Mao leads the ranks through thorns; the flood cannot be stopped). Mao stays tagged: the line names him.

### P. 490, the lead on Mao and Dazhai

- 首肯 means "endorsed," not "first affirmed." Qian gives the endorsement no date at all, not even by its place in the narrative, so it stays a lead (R50). The tree has dated acts of Mao's on Dazhai in 1964; a reader may find this one among them.

## What the merger must do

- Run h and the tree: `./bib combine cal.1965-04-05.china-models cal.1965-04-05.china-agriculture`. Keep the tree's `cal.1965-04-05.china-models`; drop run h's `cal.1965-04-05.china-agriculture`. Both are the Red Flag Canal's main canal passing water at Linxian, Apr. 5, 1965, from Qian 490–491. The kept entry should take h's `place: henan` and h's thread, china-agriculture, as `also:`. Its note keeps one cite of Qian (490–491; h's 491 falls within it). h's "To check: a county or provincial record" names no work and should go; the tree's "To check: the source for the day; the book cites none" stands. Run k's add-words (the filming) lands on the kept entry.
- Every "one event?" and "duplicate" warning patch-check prints for this patch is a distinct event: keep each (`./bib resolve ID --take keep`). The year-dated industry and steel entries are distinct figures and works, from one another and from run h's (h's `cal.1965.china-industry-steel` is the 1965 output; `cal.1965.china-industry` gas and cement; `-2` the pass rates). `cal.1964.china-industry` is not the Hunan figures of `cal.1964.china-leadership-38`. `cal.1964.china-industry-steel` is not the Silver Plant entries `cal.1964.china-leadership-22` and `-25`. The song `cal.1964.china-propaganda-5` is not any of the 1964 propaganda entries flagged.
- Run g and run k both cite Qian 430 on the quotations; run k now cites it only on `cal.1961-05-01.china-leadership-15`, and g's cite on `cal.1961-04.china-leadership-25` stands alone. No other double with runs f, g, h, i or j was found.
- The add-words on `cal.1964.china-industry-machines` waits on run h's add of that entry (the deferred ops).

## Persons for `sources/people.yaml`

- Li Jiefu 李劫夫, the composer: `li-jiefu: {name: Li Jiefu, chars: 李劫夫, polity: prc}`. Then tag `cal.1964.china-propaganda-5` with `name:li-jiefu` and add "Li Jiefu" to its Names line.

## Works with no card (for the session)

- Chen Wenbin and others, eds., *Zhongguo gongchandang zhizheng wushinian, 1949–1999* (Zhonggong dangshi chubanshe, 1999), 212 (Qian 496 n.22). In the patch as plain text, under To check.
- Zhang Aiping, ed., *Zhongguo renmin jiefangjun* (Dangdai Zhongguo chubanshe, 1994), 445 (Qian 496 n.21). In the patch as plain text, under To check.
- *Zhengzhi gongzuo xuexi wenjian* (1965), 88–90 (Qian 495 nn.19–20), and the statistical yearbooks of 1993 and 1984 (Qian 483 nn.4–6): run h's.

## Waiting for a Sonnet reader

These are on the reader's pages and were neither entered nor passed over, or need a page outside the run. An audit makes no first reading.

- P. 431 and n.33: Li Xuefeng's later account that during the Cultural Revolution no troops could be moved, a platoon included, without the Military Commission chairman's signature, that is Mao's (*Huishou "wenge"*, II, 605, `w.huishou-wenge-2-vols`). The h audit listed it for this run; the reader did not take it up.
- P. 430: after the *Yulu* was issued, the clamor for it in the localities and Mao's great interest (after May 1964); and the figures "by press report" for the Cultural Revolution years, over 500 editions in over 50 languages and over 5 billion copies, for an Estimates gloss.
- P. 490: "from then on" the campaign to learn from Dazhai in farming spreads over the country, after Zhou's report of Dec. 1964. The tree has no entry for it.
- P. 485: the new ten-year plan for science and technology (1963–72), drawn up early in 1963. The tree has the Secretariat's approval of Nov. 21, 1963 and Mao's hearing of Dec. 16, 1963; neither cites Qian 485.
- Pp. 489–490: Dazhai's 180-odd dams, 300 mu terraced, 4,700 plots made into 2,900. The sentence and its date begin on p. 489, outside this run.

## Leads

- P. 490: Mao's endorsement of Dazhai (首肯), no date.
- P. 484: the opening of the Shengli and Dagang oilfields, no year (run h's `cal.1965.china-industry-oil-2` holds Qian's sentence).
