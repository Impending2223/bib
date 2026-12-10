# Audit of Li Zhisui, reader 2l (Dec. 10, 2026; Opus)

The patch `inbox/2026-12-10-li-zhisui-2l.yaml` was corrected in place. `./bib patch-check` shows 0 errors and 2 warnings; the warnings are one same-day flag, named under "For the merger". The held ops in `inbox/held/2026-12-10-li-zhisui-2l-after-2k.yaml` were audited and corrected in that file. Nothing in the brief was disregarded under R0. Two changes the owner made to the brief were followed: ruling 172 (a person with no row is added to `sources/people.yaml` by the auditor) and ruling 114 as amended Dec. 10 (a sitting is a parent entry, each speech a subentry).

## What was checked

- The English edition, printed pp. 425–29 and 433–38, from the text layer (PDF page = printed page plus 52), with p. 429 read as an image to settle a quotation.
- The Chinese edition, pp. 410–15 and 419–24, as page images (two printed pages to a PDF page).
- Every entry the patch and the held file touch, as `./bib show` prints them, and the 2k patch's ops on the same entries.
- The 1965 entries of the Luo Ruiqing thread, for a duplicate of the new entry; the calendar's entries for the Li Na items of Jan. 1962 and for the "father a hero" couplet of 1966.
- The held ops, by a scratch patch that joined them to the 2k ops: patch-check gave only the expected error (`cal.1966-01-01.china-mao-3` not yet claimed). The scratch file was deleted.

## The new entry, `cal.1965.china-luo-ruiqing`

- It holds. Chinese 421–22 has Wu Faxian charge, at Ye Qun's bidding, that Liu Yalou, gravely ill, told him Luo had him carry four points to Ye Qun. English 436 gives only the gist, as Wu's claim. It is a distinct act from Luo's message (`cal.1965.china-leadership-14`), from Wu's written charge of December (`cal.1965-12.china-leadership-4`), and from Wu's telling of it at the Shanghai meeting (`cal.1965-12-08.china-leadership`). None of the year's other Luo Ruiqing entries holds it.
- The first point was corrected. The Chinese has "a man must sooner or later leave the political stage, and Lin too" (422), not "Lin must leave". The line now reads "everyone leaves the political stage sooner or later, Lin Biao too". The third point now says "the army's affairs", as 部隊的事情 has it.
- The note was put in order (R21, R26). Sentences that stood after "Names:" now stand before it or in the Check. The Chinese, which bears out the whole line, is cited first; the English follows with a parenthetical that says what it bears out and what it lacks. The quotations were cut to a few words. The link forward to the Dec. 8 meeting now says what it is ("Wu's telling of it at the Shanghai meeting"), as the house style asks of a link to a later entry.
- The Check now says what the date rests on. Li dates the telling only by Liu's grave illness, before his death on May 7, 1965. So the year is open as well as the day.
- A `follows` was added: the new entry after `cal.1965.china-leadership-14`. Both stand at the same loose date, and the line's words ("had him carry") show that Liu's telling comes after Luo's message.

## The glosses

- `cal.1965-07.china-leadership-5` (English 425; Chinese 411). The English half holds. The Chinese half was loose: it is the sending of a privileged group from Peking to lead "class struggle" that only 荒謬 describes, and the waste of money and manpower is what the movement came to in the end. Reworded to say so.
- `cal.1965-07.china-four-cleanups-7` (427; Chinese 413), `-9` (427; Chinese 413–14), `-10` (427–28; Chinese 414–15): hold against the pages.
- `cal.1965-07.china-four-cleanups-12` (429; Chinese 415). The second paragraph misquoted Li. It had his disaffection "still remained silent". The page reads "My political disaffection grew, and still I remained silent." Corrected.
- `cal.1966-01-02.china-mao-3` (438; Chinese 423–24): holds. The first paragraph is the tree's own, kept whole.
- `cal.1965-12-08.china-leadership` (435–36; Chinese 420, 422). It holds. The English half now carries Li's words that Luo had "differences of opinion with Lin Biao" and so with Mao (435), the English for what the Chinese half already gave from 420.

## Other ops in the patch

- The `names` op adding Zhang Zhenhe to `cal.1965-07.china-leadership-5` holds. English 425 names him; Chinese 412 gives 張鎮和, head of the Shangrao prefecture's public security office.
- The register row `zhang-zhenhe: {name: Zhang Zhenhe, chars: 張鎮和, polity: prc}`, which the reader added to `sources/people.yaml` under ruling 172, holds against Chinese 412 and 423. It is the only person on these pages the entries name without a row. No row was added by this audit.
- A Check was added to `cal.1965-07.china-leadership-5`. The Chinese edition writes the county 鉛山縣 (412, 423); the English writes Qianshan (425), and so do the tree's entries from this book. The Pinyin of the place name is to be settled from a gazetteer before any entry is changed.
- Every base in the patch is the rev `./bib show` printed during this audit.

## The held ops

- **The drive of Jan. 1, 1966** (`cal.1966-01-01.china-mao-3`). The line holds against English 438 and Chinese 423, with three changes. It ended with the arrival at Nanchang near midnight, which is the act of `cal.1966-01-02.china-mao`; that clause is cut, and the note points to the arrival entry by name. The Chinese says the Shangrao staff were home for the holiday (都放假回家了), and that is now in the line, with its words in the note. The English parenthetical now says what the English lacks (the cooks called in). The two Checks stand: where the gravel road begins, and whether Zhang rode with the party.
- **The `follows`** on the drive, after `cal.1966-01-01.china-mao-2`, holds (438, "We never got to eat the dumplings"; "We set off in the rain").
- **The `names` op** adding Zhang Zhenhe to `cal.1966-01-01.china-mao-2` holds: 2k's line names him (Chinese 423).
- **The boredom gloss** on `cal.1965-11.china-four-cleanups` (433; Chinese 419) holds. Its Chinese half now gives both phrases of 419, 越形無聊 and 憂慮和疏離感加深.
- **The gloss on `cal.1965-12.china-leadership-27`** (434; Chinese 420), which the reader left as a YAML comment, is now an `edit` op. It sets the gloss to the tree's paragraph, unchanged, then the new one. The new paragraph holds against both pages.

## After the 2k merge

Do this once "Merge 2026-12-10-li-zhisui-2k" is in `git log`. If 2l has already merged by then, write the held ops as a new patch, `inbox/<that day>-li-zhisui-2l-held.yaml`, and claim the id in step 1 under that patch's name; the other steps are the same.

1. Claim the drive's id: `./bib ledger add 1966-01-01 china-mao cal.1966-01-01.china-mao-3 "Houtian to Nanchang: the drive, the meal at the Shangrao guesthouse" 2026-12-10-li-zhisui-2l`. If the ledger or the tree then holds that id, take the id `./bib new-id cal 1966-01-01 china-mao` gives and change it in the add and the `follows` op.
2. Run `./bib show cal.1965-11.china-four-cleanups cal.1965-12.china-leadership-27` and put each rev in place of `base: FRESH` in the two `edit` ops. Before writing the second, check that the gloss of `-27` still holds exactly the one paragraph the held op repeats; if it holds more, keep it all.
3. Move every op of the held file into `inbox/2026-12-10-li-zhisui-2l.yaml`, the `add` first: the add of `cal.1966-01-01.china-mao-3`, its `follows`, the `names` op on `cal.1966-01-01.china-mao-2`, and the two `edit` ops. Then delete the held file.
4. `./bib patch-check inbox/2026-12-10-li-zhisui-2l.yaml` until it shows 0 errors. Expect a same-day warning on `cal.1966-01-01.china-mao-3`.
5. At the merge: `./bib resolve cal.1966-01-01.china-mao-3 --take keep`. The drive is a distinct act from the 3 a.m. summons (`cal.1966-01-01.china-mao`) and from the officer's arrival at the village and the departure (`-2`).

## For the merger

- `./bib merge --auto inbox/2026-12-10-li-zhisui-2l.yaml`. It does not depend on 2k: no op in it names an entry 2k adds or edits.
- Then `./bib resolve cal.1965.china-luo-ruiqing --take keep`. It is Liu Yalou's telling of Wu Faxian, a different act from every 1965 entry of the thread, `cal.1965.china-leadership-14` (Luo's message) among them.
- There are no duplicates to combine.

## Persons with no name entry

None left. Zhang Zhenhe's row is in `sources/people.yaml` (above).

## What waits for a Sonnet reader

These are on the pages the reader read and were not entered or glossed, on no ground R18 gives. Each goes to a Sonnet reader, then an Opus audit.

- English 433, Chinese 419: Nov.–Dec. 1965, Qianshan county. Winter turns cold, with rain almost every day; the team cannot go to the fields and has almost nothing to do; it has almost no news from outside.
- Chinese 411 (English 424–25): 1965, before the team leaves in early July. Mao has Li Na go to the Four Cleanups with the team, to show that his children have no privilege; Wang Dongxing has to find someone to look after her. `cal.1965-07.china-leadership-5` says only that she went; Mao's decision waits for the reader.
- English 429, Chinese 415: 1966, at the start of the Cultural Revolution, the children of high cadres spread the slogan "Dragons beget dragons; phoenixes beget phoenixes; rats beget rats" (龍生龍，鳳生鳳，老鼠生兒會打洞, which the Chinese calls the 血統論). The tree has the "father a hero" couplet from July 1966; this is a cite and a variant there, or an entry of its own.
- Li's later judgments not yet in a gloss (R19b): on the two local officials, whom he liked, easygoing and later his friends (425; Chinese 412), for `cal.1965-07.china-leadership-5`; that hundreds of thousands of city people were sent to the villages at great expense (425; Chinese 411, 數十萬), for the same entry; that the team's life was luxurious beyond the peasants' imagining (426), for `cal.1965-07.china-four-cleanups-3`; "There was corruption" (427), for `-9`; that China had not progressed, the government was cruel, and under the Guomindang hard work had been rewarded (429), for `-12`; that the attack was no surprise, Mao never having trusted Yang Shangkun after the bugging, and his own malaise and wish to know the Center's plans (434; Chinese 420), for `cal.1965-12.china-leadership-27`; that he was happy to stay in the country, not knowing what Peking would bring (437; Chinese 422), for `cal.1965-12.china-zhou`.
- Ruling 114 as amended: `cal.1965-12-08.china-leadership` is one sitting with several speeches in its line (Mao's, Ye Qun's three, Wu Faxian's, Zhu De's, Lu Dingyi's and Deng Xiaoping's words). It is to be split into a parent entry and a subentry for each speech, `part_of` the sitting. The split rests on the entry's other sources (Bu Weihua, the Zhu De nianpu, Jian, Qian Xiangli), not on Li, so it is for the queued pass that finds such entries. The reader's statement that no record on these pages is a sitting with speeches does not hold for this entry.

## Scratch

The copies, page images and the scratch patch were in a directory of the scratchpad, deleted before this report.
