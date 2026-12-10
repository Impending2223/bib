# Li Zhisui, reader 2g (Dec. 10, 2026; Sonnet)

The patch `inbox/2026-12-10-li-zhisui-2g.yaml` has 37 ops: 34 `edit` ops that set a gloss, one `add-words`, and two corrections. `./bib patch-check` shows 0 errors and 1 warning (the Aug. 12, 1966 edit sets only `n`; it is a correction, not an addition). No entry is added. No work lacks a card. The ledger was not touched.

## The 34 judgments of the 2f audit

Each is now in the gloss of one entry, "Li Zhisui (1994): ...", as a paragraph after any paragraph the entry already held, with the page and a few of Li's words. All quoted phrases were checked against the page text by script. 2f's patch had merged, so every base was read again from `./bib show` at the time (the revs in the patch). The entries by page are in the book-check section "Reader 2g". The Chinese edition was read as page images at printed pp. 422–429, 436–439, 458–459 and 478–479; the other comments rest on the English pages (the Chinese pages are named in the book-check file as not read). Where the Chinese edition has no such word, the gloss says so: Xu Yefu's "opportunistic" (Chinese 423), the "aura of mystery, intrigue, and conspiracy" (437), "Zhou waffled" and Ye Qun's "foresight" (479). At 437 the Chinese has Li taking the matter "too simply" where the English has "naive enough to hope".

## The other tasks

- **Qu Qiyu.** Chinese 423 and 429 print 曲琪玉; at 423 his post is 警衛處處長, head of the guards section. Proposed row for `sources/people.yaml`: `qu-qiyu: {name: Qu Qiyu, chars: 曲琪玉, polity: prc}`. The entry `cal.1966-01.china-mao-4` then takes `name:qu-qiyu` and loses `ok:name-untagged`. `zhou-fuming` has a row with no `chars:`; Chinese 423–24 print 周福明.
- **`cal.1967-09.china-mao-4`.** The last sentence of the line, "He still makes no move to stop his wife," is Li's comment on Mao's inaction (493: "even though he was obviously perturbed, Mao still made no move to stop her"). It is out of the line (`kind: reword`) and in the gloss, with the Chinese 475 words. The map rows that named it are reset (`src` rows 493: 2, 4 and Chinese 475: 2) and the Chinese parenthetical in the note is now the A Jin remark. The merger should read `./bib claims show` on this entry after the merge.
- **`cal.1966-08-12.china-leadership`.** "Made public: 1996" is "Made public: 1994", citing the English edition, 471–72, and the Chinese edition, 456: both give Mao's words on parties, factions and mistakes. The note did not say where 1996 came from, so the merger may find a part of the entry (the vote, the lists) for which a later printing is the first; the entry's own rule (R27) is the earliest printing of the act.
- **A detail the tree lacked.** Mao has been reading a history of the Later Han, in bed, when Li comes in (440): `add-words` on `cal.1966-01-09.china-mao-cr`, after "Li passes the order on."; the words do not say it was before the pamphlet, which Li's order does.

## Not read, not entered

- The Chinese pages named above as not read.
- A lead: Li's report (441–42) of Mao's earlier criticism of Wu Han's biography of Zhu Yuanzhang and of Mao's remarks defending Chiang Kai-shek's role, and Wu Han's retitling at Mao's suggestion, has no date. It is in the book-check file under Leads.
- The English pages of 446–450, 469–473, 477–478, 480–485, 487–490, 492, 494–496, 499–501, 503–509, 511–517 and 519–529 were not read whole by this reader: the run took the audit's list (the pages with the judgments). The dated events on them were searched only by date mentions in the text, against the tree (Feb. 8 and 12, July 29, Aug. 10, July 13, 18 and 21, 1967, Nov. 10, 1966, Nov. 6, 1970 are in); 2f and its audit read them whole.

## R0

The brief and the message opened with R0 and set no other limit. Nothing was disregarded and nothing passed over on a ground R18 does not give.
