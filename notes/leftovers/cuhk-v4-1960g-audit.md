# Audit of run v4-1960g: Lin Yunhui, *Wutuobang yundong*, pp. 534–537

Audited by Claude (Opus), Dec. 9, 2026. Patch `inbox/2026-12-09-cuhk-v4-1960g.yaml`. The reader's account is the section "Run v4-1960g" in `notes/book-checks/lin-yunhui-wutuobang-yundong.md`.

## What I read

I read printed pp. 534, 535, 536 and 537 again as page images, footnotes included. I also read p. 530, where the book says when the reading groups met. PDF page = printed page + 15 held on every page.

## The changes, with their pages

- `cal.1966.china-propaganda` (536). The page dates the event loosely: "during the Cultural Revolution", the selection spread widely in China and abroad. That is an event the page dates (R5). R18 has no ground for a later recollection; Deng Liqun's postscript is the record of the event, so the entry stays. I reworded the line. It now says what the selection was (Hu Sheng's selection of Mao's talks on the Soviet textbook, made for the State Council's ministries and the provinces in 1960). I struck "Made public" and "Circulated in China": R27 covers acts done in private, and wide circulation is public. I moved "the page gives no year" out of the parenthetical and into the Check. I added a Check asking whether the *Mao Zedong sixiang wansui*, IV, 297–334, which the tree already says prints the reading notes, prints this selection. The date stays '1966' with `when` "1966–76, the Cultural Revolution".
- `cal.1960-02-09.china-leadership` (535–36). The tree already cited Lin at "536 n.52". Note 52 is on p. 537, and it only names Deng Liqun's postscript of Jan. 1998 (R35a). The reader added a second cite to p. 536. I replaced both with one edit: the old item now reads 535–36, the postscript as the book quotes it. The Hangzhou part of the reading is on p. 535 and the train and Baiyun Shan parts are on p. 536. The map row now points to unit 2 instead of "?".
- The variant on the same entry (536). The book says Baiyun Shan. It does not say "not Jijingkeng", so I took those words out of the reading. I added a Check asking whether Jijingkeng lies on Baiyun Shan. If it does, the two readings agree.
- `cal.1960-01-07.china-leadership` (536). The tree cited Lin at "535–36 n.52". P. 535 says nothing of the meeting, and note 52 only names the postscript. I replaced the reader's cite with an edit to the old item: it now reads 536, and the map row points to unit 1 and the date. The page gives Shanghai and Jan. 7 to 17. It does not say that Mao presided or who attended, so unit 2 is not mapped.
- `cal.1960-02-09.china-mao` (534–35). The reader's words hold against the page. They are Mao's positions in the talks and notes, each tied to a page of the proof copy (nn.48, 50, 51), and not Lin's judgment. I added the passage the reader left out: Mao's case for the supply system from the base areas and the war years (534–35, n.47). I reworded the contradiction sentence to keep the page's "still" (還有). The item is now 534–35. The line is now long, but each sentence is a separate point Mao made in the reading.
- The "To check:" list of proof-copy pages (121, 283, 474–75, 800, from 535 nn.47–51) holds.

`./bib patch-check`: 0 errors, 2 warnings. Both warnings say that the two edits set only `n` and `src`. Those edits correct pinpoints; they do more than add, so additive ops would not do.

## Doubles against run v4-1960f

Run v4-1960f's patch has not merged (`cal.1960-01.china-propaganda-2` is not in the tree). Its ops touch none of this patch's ids. Its entries for the transmissions on p. 536 are distinct from this patch's ops. No same-day or duplicate warnings came up.

## The passed-over list

- The Hangzhou recording and notebook (before Jan. 4, 1960) and the acts of Jan. 4 and 5 (the departure from Hangzhou; the record handed to the Central Office on the train at Shanghai station): before Jan. 6, 1960 (R1). The ground holds.
- Liu Shaoqi's remarks on the textbook (535 n.49). The reader made this a lead for want of a date, and want of a date is not a ground. P. 535 gives the remarks no time of their own. But the book's only time for Liu's discussion of the textbook is his reading group at Yaxian 崖縣, Hainan, Nov. 2–22, 1959 (530). So the book places the remarks before the span (R1). I changed the ground and struck the lead. That rests on the book's narrative and not on a date given with the remarks, so a reader is to check it (below).
- P. 537: the items there (the Party School session, Tan Zhenlin's forum of Dec. 1959, the ownership history of 1958–59, Lin's judgment that the talks "fermented") were ruled by run v4-1960f and its audit. I found nothing more on the page.

## What the merger must do

- Merge v4-1960f before this patch, or in either order: they share no id.
- Once `cal.1960-01.china-propaganda-2` is in the tree, add "See [[cal.1960-01.china-propaganda-2]]." to `cal.1966.china-propaganda`, before "Names:". Patch-check refused it while that entry was unmerged.
- No `--take keep` and no combine: patch-check flagged no same-day duplicate.

## Persons and works

- Persons with no name key: none. Deng Liqun, Hu Sheng, Mao Zedong, Tao Zhu and Hu Qiaomu are all keyed.
- Works with no card (for the session): *Pipan ziliao: Zhongguo Heluxiaofu Liu Shaoqi fangeming xiuzhengzhuyi yanlun ji* 批判資料——中國赫魯曉夫劉少奇反革命修正主義言論集 (535 n.49, pp. 115, 123; the note gives no editor, place or year). I searched the catalogue by pinyin and by characters. `w.zhongguo-heluxiaofu-liu-shaoqi` is a different title.

## Waiting, for a Sonnet reader first

- Liu Shaoqi's remarks on the textbook (Lin, 535 n.49, from the Red Guard compilation above, pp. 115 and 123). Read the Liu Shaoqi *nianpu* (`w.shaoqi-liu-shaoqi-nianpu-chronology`, II) from Nov. 1959 to the spring of 1960, and the compilation itself if a copy can be found, for the date and place of the remarks. If they fall on or after Jan. 6, 1960, they are an entry under `china-leadership`, also `china-propaganda`, with an Opus audit after.
