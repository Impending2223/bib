# Audit of run v5-1963c of Qian Xiangli, *Lishi de bianju* (vol. 5), Dec. 9, 2026

Patch: `inbox/2026-12-09-cuhk-v5-1963c.yaml`. The audit ran on Opus. It reread, by page image, every page the patch cites: printed pp. 289–291, 296–297, 299, 301–304, 306–309, 331–334, 361 and 515–516 (the PDF page is the printed page plus 10). `./bib patch-check` now gives 0 errors and 28 warnings, all of them "one event?" flags settled below.

## What was checked

For each new entry: the date, the position, the place, the words, the names, the tags and the characters. For each cite: the page and the part of the line the page bears out. Each Check was compared with the page. Each new entry's day was compared with the tree and the ledger. The "Passed over" rows were tested against R18 and R44.

The book prints traditional characters. The new text in the patch now carries them in that form (Mao Zedong 毛澤東, Liu Shunyuan 劉順元, *Xiangshan ji* 香山記, 反動別動隊 and the rest). Words quoted from tree entries, in `on:` and `after:`, keep the tree's form.

## Changes, by page

- 290–291: the new entry for Mao's estimate that "a third" of the communes and teams are out of the Party's hands, fall and winter 1960, was the same event as `cal.1960-11-15.china-leadership`. It is now a cite there, and the claim `cal.1960.china-leadership-124` is dropped from the ledger. The cite on `cal.1960-12-24.china-leadership` was narrowed to the opening of the rectification of communes 整風整社 at the end of 1960, with `on:` naming that part of the line.
- 296–297: `cal.1963-02.china-four-cleanups-2` (Jiang Weiqing and Liu Shunyuan relay the February conference in Jiangsu): pinpoint made 296–297; its Check now says "after returning to Nanjing". The add-words on `cal.1963-02.china-four-cleanups` were reworded to what the page says of the Jiangsu report. Jiang Weiqing's later self-criticism was taken out of them; it is not in the tree and waits for a reader (below). The `names` op for Jiang Weiqing on that entry went with it.
- 297: the cite and Check on `cal.1963-05-08.china-leadership-10` were removed. The matter of p.297 is already `cal.1963-05.china-four-cleanups-2`. A Check there asks whether it is Peng Zhen's report of the evening of May 8.
- 299: the opera title is now *Xiangshan ji* 香山記, without 《》, in the add-words on `cal.1963-05-11.china-leadership-7`. The new entry `cal.1963-05-10.china-four-cleanups` (Mao revises the final draft of the First Ten Points, May 10) was the same act as `cal.1963-05.china-leadership-6`. Its words are now add-words there (Chen Boda 陳伯達 redrafts on Mao's views; on May 10 Mao revises the final draft, with his comments on seven Zhejiang papers and the twenty papers he marked going with it), with a `names` op adding Chen Boda; the claim is dropped.
- 300: `cal.1963-05.china-four-cleanups-4` (Liu Shaoqi at Kunming reads the First Ten Points): "May, after the 16th", and it now points back to `cal.1963-05-19.china-leadership-2`.
- 301: the Check on `cal.1962-09-26.china-leadership` reworded: the page gives Liu's words on the "reactionary special units" 反動別動隊 with no day.
- 303: the new entry `cal.1963-09-27.china-four-cleanups` (Deng Xiaoping calls the draft of the Later Ten Points fairly good) was part of `cal.1963-09-27.china-leadership`, Deng's summing-up that day. It is now add-words there; the claim is dropped. The new entry `cal.1963-10-05.china-four-cleanups` was the same as `cal.1963-10-05.china-leadership-2`, which already cites 303; it is removed and the claim dropped, and `cal.1963-10.china-four-cleanups-3` now points back to that entry.
- 303: `cal.1963.china-four-cleanups-2` (Tian Jiaying's remark, "can class status be inherited?") was trimmed to the remark. The criticism of Tian for it is a later act, so it is a new entry, `cal.1963.china-four-cleanups-3` (claimed in the ledger).
- 303–304: `cal.1963-05.china-leadership-11` was rewritten to what the page says: after the Hangzhou meeting many local leaders take up Mao's estimate that a "third" of the units are usurped. Mao's own repeats of it (June 14, Aug. 4, Sept. 9, Oct. 2, on p.304) are each in the tree on their days; the entry points back to the first of them.
- 306: the one entry for Wu Lengxi and Tian Jiaying in August 1962 held two acts. It is now two: `cal.1962-08.china-leadership-15` (they call Xu Ming 許明 to ask to see Zhou Enlai; claimed in the ledger) and `cal.1962-08.china-leadership-14` (Zhou sees them and calms them late into the night).
- 307: `cal.1963-03.china-economy`: "*yuan*" made "yuan". `cal.1963-03.china-economy-2` trimmed to the localities' slogans; Zhou's tag and the State Planning Commission sentence came out, and a Check asks the day and the places. The cite on `cal.1963.china-leadership-20` was narrowed to the Commission's preliminary plan, and a Check notes that p.307 has the group around Zhou mean to give all five years to adjustment.
- 308: the cite on `cal.1963-09-07.china-leadership` was removed. P.308 does not treat Zhou's conference of Sept. 7. The floods are in `cal.1963.china-economy`, which already cites 308.
- 309: the new entry `cal.1963-11.china-leadership-6` (Liu Shaoqi's charge to Wang Guangmei before Taoyuan) was the same as `cal.1963.china-leadership-11`. It is now a cite and add-words there (by Qian's account she asks what to watch for, and he tells her to hold the Marxist-Leninist stand and the Center's policy and to have no frame); the claim is dropped. Wang Guangmei's words of 1980 are later recollection (R19b): they are now a Commentary gloss on `cal.1963-11.china-leadership-3`, by an edit on base 22e85e22.
- 332: the Ili Check on `cal.1962-04-16.china-leadership-4` was reread on both pages. P.332 has the flights from Apr. 22 to June, over 67,000, "said to". The book's own chronology, p.516, has Apr. 16 and over 60,000, as the entry does. The Check now says both.
- 332–333: the Check on `cal.1962-04-24.china` reworded: whether the aide-memoire is the note pp.332–333 give with no day.
- 333: add-words on `cal.1960-10-18.china-leadership` give Zhou's words, by Qian's account, that India wants Tibet as a buffer; the Check asks whether they are of this talk. `cal.1961.china-india-war` was stripped to what the page dates; the discovery of the Indian posts in 1962 waits for a reader.
- 334: the new entry `cal.1962-06-27.china-2` (Kennedy's news conference on the Formosa Strait) was the same as `cal.1962-06-27.court`. It is now a cite there, with `on:` naming the opening statement, and a Check that Qian has Kennedy also say the Nationalists will not attack the mainland without American consent; the claim is dropped.
- 361: the new entry `cal.1964-02-18.china-polemic` was the same as `cal.1964-02-18.china-leadership-8` (the Soviet ambassador called in). It is now a cite there, with a Check that Qian has Peng Zhen 彭真 call in Chervonenko 契爾沃年科; the claim is dropped. `cal.1963-12.soviet-union-2`: "Dec., late".
- 515: the new entry `cal.1962-02-16.china-propaganda-2` (the national science work conference at Guangzhou, Feb. 16–Mar. 8) was the same event as `cal.1962-02-16.china-propaganda`, entered by run v5-1962c (still in the inbox). The add is removed and the claim dropped. The 515 cite on `cal.1962-03-02.china-leadership` (Zhou's report there) stays.

The Oct. 25, 1963 Check (Wuhan against Changsha) was reread on p.303. The page has the instruction come "from Wuhan", late in October. The Check stands as the reader wrote it.

## The 34 warnings, one by one

The reader's 34 warnings were 17 pairs of flags and one place warning. Seven of the new entries were the same event as an entry already in the tree or in another patch: the five dropped above with no flag of their own, and these flagged ones. Dropped and cited on the entry already there: `cal.1960.china-leadership-124`, `cal.1963-05-10.china-four-cleanups`, `cal.1963-09-27.china-four-cleanups`, `cal.1963-10-05.china-four-cleanups`, `cal.1962-02-16.china-propaganda-2`. Dropped though not flagged: `cal.1963-11.china-leadership-6`, `cal.1962-06-27.china-2`, `cal.1964-02-18.china-polemic`.

Each of the rest is another act. The merger keeps each with `./bib resolve ID --take keep`:

- `cal.1963-02.china-four-cleanups-2` (Jiangsu relays the conference), against the February reports of Hebei, Hunan and Peng Zhen's speech.
- `cal.1963-05.china-four-cleanups-4` (Liu Shaoqi at Kunming), against the May drafting entries.
- `cal.1963-05.china-leadership-11` (local leaders echo the "third"), against Zhu De's orchids.
- `cal.1963.china-four-cleanups-2` and `-3` (Tian Jiaying's remark; his criticism for it), against the year's other entries.
- `cal.1963-10.china-four-cleanups-3` (word that the Later Ten Points lean right), against Mao's changes to the draft and his questions on the way south.
- `cal.1962-08.china-economy` and `cal.1962-08.china-economy-2`, against each other: two different reports.
- `cal.1962-08.china-leadership-14` and `-15`, against each other and against Ye Jianying's poem and Peng Dehuai's fish (`-11`, `-13`).
- `cal.1963.china-economy-2`, against the year's planning entries.
- `cal.1963-03.china-economy` and `cal.1963-03.china-economy-2`, against each other.
- `cal.1962-06.china-leadership-22`, against Tian Jiaying at Shaoshan (`-3`).
- `cal.1963-12.soviet-union-2` (the CPSU's internal paper), against Salinger's lunch.

## What the merger must do

- `--take keep` for each entry in the list above.
- After v5-1962c is merged, add Qian 515 to `cal.1962-02-16.china-propaganda`: "515 (大事記, Feb. 16–Mar. 8: the State Science Commission's national science work conference at Guangzhou; Zhou's report on the question of intellectuals; most intellectuals held to be of the laboring people, and the estimate of 1956 restored)".
- The tree's `cal.1960-12-24.china-leadership` lacks a space in "conference.Its". This audit did not make it; a one-character edit fixes it.
- Varna has no key in the gazetteer (`cal.1962-05-16.soviet-union` has no `place:`).

## Waiting for a Sonnet reader

Not entered. An audit makes no first reading.

- 297: Jiang Weiqing's self-criticism, after the Jiangsu report of February 1963.
- 301: Zhou Enlai at the Tenth Plenum: "do not run a movement".
- 303: Tian Jiaying not told of the Hangzhou drafting, May 1963.
- 309: the Taoyuan work team on its arrival: Wu Chen 吳臣 readies rice and meat to receive it; the team starts "rooting and linking" and back-to-back struggle.
- 333: the Chinese find the Indian posts in the first half of 1962, protest again and again, India will not withdraw, and China resumes its patrols.
- 333: the border treaties with Burma, Nepal, Mongolia, Pakistan and Afghanistan are named on the page; none is cited from it.
- 360: about half a year after early 1963, Khrushchev calls for an international meeting and the CCP refuses it. Search the tree first.
- 361: small "Communist Party (Marxist-Leninist)" groups appear in some parties, Dec. 1963–Feb. 1964.

## People rows owed

No row is added by this audit. Persons named with no key in `sources/people.yaml`: Liu Shunyuan 劉順元 (a secretary of the Jiangsu committee); Wu Chen 吳臣 (Taoyuan). Xu Ming has the key `xu-ming`.

## Works with no card

None. Wu Lengxi, *Shinian lunzhan*, is `w.lengxi-shinian-lunzhan-1956-1966`.

## The reader's "Passed over" rows

Two were wrong. Wang Guangmei's words of 1980 are not outside the span: they are later recollection and go in a gloss (R19b), now done. The floods of 1963 were not "cited on Sept. 7"; they are in `cal.1963.china-economy`.
