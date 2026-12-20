# Audit: `inbox/2026-12-17-short-list-checks.yaml` (Dec. 18, 2026; Opus)

This audit checked the reader's patch and book-check file (`notes/book-checks/short-list-checks-2026-12-17.md`) and mended the patch in place. `./bib patch-check` gives 0 errors. Tokens: about 150,000 (an estimate; this run has no counter).

## Pages opened

- Bu Weihua, *Zalan jiu shijie*: printed 100 (PDF 120, read as an image) and the copyright page (PDF 4: The Chinese University of Hong Kong, 2008, printed in Hong Kong, with no 內部發行).
- *Renmin ribao*, July 24 and 25, 1966, pp. 1–6 (cn.govopendata.com), as a spot check of the reader's search.
- Li Zhisui, *Private Life*, English: printed 528–31 (PDF 580–83) in the text layer, and 530 (PDF 582) checked against the page image.
- Li Zhisui, Chinese edition: 506, 507 and 508 (PDF 284–85), read as images. I opened 506 only for the Wu Xujun Check (the assignment's TSV cites it), and did not read 509.

## The owner's word that governs item (2)

On Dec. 15, 2026 (`rules/owner-words/2026-12.md`, item 1), the owner said: "Restore them to their proper date. For the purposes of this item alone, treat the calendar as open from 1960 to November 1970." The owner did not take the "Nov. 1970, continuing" or "by the 7th" form that minor ruling 159 offered to overrule it. The reader dated every act "By Nov. 7" (`date: '1970-11-07'`). That is the report-day form the owner did not choose, not the acts' proper date. Li gives each act a loose date: after Lushan (English 529 and Chinese 506 put the plenum in "August–September 1970"), "in this period" while Wang was suspended (這期間, 從這時開始), and done by Li's return of Nov. 7. Each act is now dated `'1970'` with `at: before 1970-11` (C6, the loose-date form). The `when` reads "1970, after Lushan, by Nov. 7". loose.py STYLE 5 shows such an entry just before November's heading. New ids were claimed. The struck ids `cal.1970.china-leadership` and `cal.1970.china-mao` to `-6` (Dec. 9) are not reused. The reader's twelve claims were released with `./bib ledger drop`.

The opening is for this item alone. The item covers the six acts of ruling 159 and the seven acts of Chinese 508 that the part 2d audit struck under the same ruling. Lushan itself and the early-1970 talk were struck under the span rule, not under 159, so they stay outside the span.

## Faults, by kind

**C6/C14, the date (12).** Eleven adds were dated "By Nov. 7" instead of to their proper loose date. They are re-dated as above, with these ids:

| Old id | New id |
|---|---|
| china-leadership-7 to -11 | `cal.1970.china-leadership-2` to `-6` |
| china-leadership-12 | `cal.1970.china-leadership-7` |
| china-mao-7, -8, -9 | `cal.1970.china-mao-7`, `-8`, `-9` |
| china-mao-11, -12 | `cal.1970.china-mao-10`, `-11` |

One more add, `cal.1970-11.china-mao-4` (the "unreliable" remark), had `place: peking`, which the record does not give. The place is struck.

**Id reuse (1).** The part 2d audit struck `cal.1970-11.china-mao-4` on Dec. 9 (`notes/leftovers/li-zhisui-2d-audit.md`). The remark now takes the id `cal.1970-11.china-mao-6`.

**C2 (11).** In every Li entry, the closing Check gave the plenum's dates as "Aug. 23 to Sept. 6". No page read gives those days: Li gives "August–September 1970". The Checks now say "Aug.–Sept. 1970".

**C7 (1).** `china-leadership-12` held two acts: Wang's report to Mao, and Mao's praise of him with the suspicion lifted. These are now two entries, `cal.1970.china-leadership-7` and `-8`. The `-8` entry is from the Chinese only (508).

**C25/C29, the page misreported in a Check or a cite (4).**
- `-9` (Kang Sheng and Wang Liangen): the Check put the difference in the name, but both editions give the same name. The real difference is that the Chinese does not say Kang acted for Zhou, and has Wang Liangen told to be ready to take over.
- `china-mao-9`: the Check said the Chinese "names Liu as a friend of the troupe". In fact the Chinese makes Liu Mao's woman friend (女友), and the troupe members are her two friends.
- `-7` (the suspension): the Check said the Chinese has the suspension "in this period". The Chinese has "now in effect suspended" (現在汪等於停職反省, 507), with no order from Mao. The Check now says so.
- `china-mao-7`: the patch said the English has Mao "only suspect" Wu Xujun. English 530 has Mao "accusing her of belonging to the Wang Dongxing camp". English 530 is now cited for that part.

**C17/C8, the substance a cite gives (2).**
- `china-mao-9` now takes in, from Chinese 508: no longer let into Zhongnanhai; Mao took all three to have been sent by Lin Liguo 林立果, then all-powerful in the air force; Liu as Mao's woman friend. A `lin-liguo` row was added to `sources/people.yaml`, and the entry is tagged.
- `china-mao-12` (now `cal.1970.china-mao-11`) now takes in, from 508: Wang Hairong and Tang Wensheng came every day or two, and Zhou reported to Mao through them.

**C29, a Check missing (1).** `china-mao-8` (Wu Xujun's duties cut) now has a Check: on Nov. 7 she is in the duty room and hands Li the X ray (Chinese 506), so the cut may fall later. The assignment's TSV had flagged this.

**C14, the day's order (1, 8 links).** The patch had no `follows:` where the words show the order. Links added:
- `cal.1970.china-leadership-3`, `-4` and `-7` follow `-2` (這期間, while Wang was suspended).
- `-5` follows `-3`.
- `-6` follows `-5`.
- `-8` follows `-7` (為此).
- `cal.1970.china-mao-8` follows `-7` (從此).
- `cal.1970.china-mao-10` follows `-9` ("instead").

**C18/C19, form (11).** Every Li note had "Check: the day" twice. Each note now has one Check for the day, and the differences between the editions are in a second Check.

**C12, tags (1).** `cal.1966.china-leadership-72` names Qin Tianzhen and Xu Jiansheng, but neither had a row or a tag. Rows `qin-tianzhen` 秦天真 and `xu-jiansheng` 徐健生 were added to `sources/people.yaml`. A `names` op tags them, and the note gets "Names:".

**C28, the form of "Made public:" (1).** The reader's "Made public:" was labelled for the naming, the criticism and the isolation, which did not cover Xu's part of the line. It now covers the whole line: "Made public: in Hong Kong, [[w.pu-weihua-zalan-jiu-shijie]], 100 (2008)". This is the form `cal.1966-05.china-leadership-18` uses for the same page.

**C6 (1).** The reader's "Check: the day" on a year-dated entry now reads "Check: the month". The Check adds what the page does give: Bu tells the naming in the paragraph on the committee's enlarged seventh plenum of its second term (二屆七次擴大會議), which the calendar dates to May (`cal.1966-05.china-leadership-18`), among items of June 1966. The reader's long quotation was cut to the words the line needs (C36).

**Not in the patch: the reader's book-check record (1).** The reader put Xu Jiansheng among the officials at the Guiyang rally of July 23, 1966 in *Renmin ribao* "July 24, p. 3". He is in fact on July 25, p. 3, in a Xinhua dispatch from Guiyang dated July 24. The July 24 pp. 1–6 name Guiyang only in a list of cities. The rest of the spot check agrees with the reader: no 秦天真 and no 汪小川 on either day.

**Counts:** C6/C14 date 12; id reuse 1; C2 11; C7 1; C25/C29 misread 4; C17/C8 2; C29 missing Check 1; C14 order 1 (8 links); C18/C19 form 11; C12 1; C28 form 1; C6 month 1; book-check record 1. Total 48.

## Checked and held

- Bu 100 supports the whole line of `cal.1966.china-leadership-72`. The copyright page bears no 內部發行.
- The reader's 852-page *Renmin ribao* search was not repeated. The two days I spot-checked agree with it.
- The *Guizhou ribao* stands as a Check and a lead: Yang Jisheng (cited on `cal.1966-06-06.china-leadership-7`) shows that the paper printed attacks on Guizhou cadres in June 1966.
- `./bib dupes`: every tree pair ranked 7 or over was read: `cal.1970-11.china-leadership` to `-4`, `cal.1970-11.china-mao` to `-3`, and `cal.1970-11-07.china-army-2`. None records any act of the patch. `cal.1970-11.china-leadership-4` has Wang's fury at Yang Dezhong and Wang Liangen as he told Li after Nov. 7. `cal.1970.china-leadership-6` has the hatred at the time of the tip, and points to `-4` with "See".
- The patch-check warnings are all distinct acts. At the merge, keep each with `./bib resolve ID --take keep`.
- Witnesses: none. English 530 has no note number, and neither edition names a witness for the passage.
- Tags, threads and places were checked on all 13 adds (none was set by script). Li is tagged on each entry, as the tree's other "By Li Zhisui's account" entries are.

## Passed over

The reader's four rows hold on C9 (outside the span): the early-1970 refusal, Wang's speech at Lushan, Mao's fury at Wang at Lushan, and the meeting of Aug. 25, 1970. The owner opened the calendar for item 1 alone, so they stay out.

The reader left these rows out (C31). They were read by me on pages the reader read, and are added here:

- English 529; Chinese 506–07 | Aug. 1970, before Lushan | Ye Qun asks Wang Dongxing to back a state chairmanship for Lin Biao | outside the span
- Chinese 507 | Aug. 1970, before Lushan | Lin's group (Ye Qun, Huang Yongsheng, Wu Faxian, Li Zuopeng, Qiu Huizuo, Chen Boda) agree to speak first for a state chairmanship in every group | outside the span
- English 529 | Aug.–Sept. 1970, Lushan | Wu Faxian, Li Zuopeng and Qiu Huizuo lobby for Lin in the small groups | outside the span
- English 529; Chinese 507 | Aug. 1970, Lushan | Chen Boda's material "On Genius", spread in the groups and printed in the North China group's Bulletin No. 2 | outside the span
- Chinese 507 | Aug. 1970, Lushan | the delegates, taking it to be Mao's wish, speak for a state chairmanship | outside the span
- English 531 | Aug.–Sept. 1970 | Mao falls ill with a cold during the plenum | outside the span
- English 531 | late Oct. 1970 | Zhou sends three physicians, who take an X ray and find pneumonia (cited in the note of `cal.1970-11.china-mao`) | outside the span
- English 531 | Aug.–Sept. 1970, Lushan | the bargain between Mao and Jiang Qing, by Wu Xujun's word to Li, that apparently became explicit | outside the span

Entered from "Passed over": none.

## Disregarded under C1

Nothing in the assignment. Like the reader, I did not take the TSV's "six acts" as a limit.

## Left unread, for the next batch

- The Mao nianpu, Aug.–Nov. 1970: the days of Wang's suspension, of his self-criticisms and of Mao's praise. It concerns `cal.1970.china-leadership-2`, `-7` and `-8`, each of which carries it under "To check:". The part 2d audit's note says the nianpu dates the self-criticisms to Aug. 27 and Sept. 15 and the praise to Sept. 16.
- *Guizhou ribao*, 1966: no copy online was found.
- *Renmin ribao*, Oct.–Dec. 1966, and any pp. 7–8 of May–Sept.
- Li, English 527 and earlier; Chinese 505 and earlier, and 509.
