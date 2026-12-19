# Li Zhisui, *The Private Life of Chairman Mao* (1994), English pp. 151–300: reader's book-check (Dec. 19, 2026; patch `inbox/2026-12-19-li-zhisui-151-b.yaml`)

Card `w.zhisui-private-life-of-chairman`. Assignment: English pp. 151–300 (the reader of the same pages in another tree is `2026-12-19-li-zhisui-151-a`).

**The copy.** Drive `1VRSvBL2jKk5Ts5p5Rh9RUJ3-NDsiLuYM`, 746 PDF pages by `pdfinfo`, with a text layer (`pdftotext -layout`). Downloaded with the curl line of `notes/guide/reading-a-copy.md` and checked with `file` (PDF document). Kept in a scratchpad directory, not the repository.

**The offset.** PDF page = printed page + 36 across the assignment: PDF 187 = printed 151, PDF 188 = printed 152, PDF 236 = printed 200, PDF 252 = printed 216, PDF 300 = printed 264, PDF 336 = printed 300 (each checked against the running head or the foot of the page).

**Why the reading stops (C25).** The first pages of the assignment show nothing within the span. Printed 151–160 are 1956 Guangzhou and the Pearl River swim (Jiang Qing's gift, the rivers, Han Qingyu and Sun Yong), and the Part heading reads "1949–1957" on the early pages (printed 151–215). The span starts Jan. 1, 1960 (C3). The only in-span text of the stretch by eye is at printed 216 (below). The rest of the stretch was searched by its years (1960–1970) across PDF 187–336, and the hits were read: printed 183 (1969; the Twelfth Plenum), 216 (1960), 235 (1966), and 217 (1959, outside the span). Printed 161–182, 184–214, 218–234 and 236–300 are not read by eye, and by C25 they are left for a mechanical survey (OCR, then a search for the span's years) or a reader of the rest of Part III. The pages after 300 are the other reader's (printed 300–430 are on the Dec. 9 patches).

**Pages read by eye.** Printed 151–160 (the first pages, text layer); 183; 215–217; 235–236. Read as text, not as page images; no garbling on these pages.

**Units told in this patch.**
- Printed 216 (1960): Chen Yi, China's foreign minister, tells Li that half a million people have been labeled rightists. New entry `cal.1960.china-leadership-128` (the id claimed in the ledger; `./bib dupes` run; no entry tells the remark; the nearest 1960 entries are Chen Yi's poems and a Dec. 1960 gift of tiger meat, not the same unit). Made public: 1994, the book. Names: Chen Yi, Li Zhisui. The Chen Yi name key: `sources/polities.yaml` holds `chen-yi`, so no row was added to `sources/people.yaml` (the register check refused a second row); the tag is `name:chen-yi`. The characters 陈毅 are those the calendar already prints (`cal.1960-01-18.china-leadership-12`), not from the page.

**Checks written (C30).**
- Printed 183: Li dates the Twelfth Plenum of the Eighth Central Committee to "1969", and says it "formally purged Liu Shaoqi and Deng Xiaoping". The plenum sat Oct. 13–31, 1968 (`cal.1968-10-31.china-leadership` gives the close: Liu expelled). Mao refused to expel Deng there (`cal.1968-10.china-ninth-congress`). A "Check:" on `cal.1968-10-31.china-leadership`. The line is not cited to Li; Li's date is wrong on the page's own terms, and the plenum is told by the Oct. 1968 entries.

**Cites already in the tree to pp. 151–300.** None. A grep of `lists/cal/*.yaml` for `w.zhisui-private-life-of-chairman` with a pinpoint between 150 and 318 finds nothing; the calendar's Li pinpoints run 3–149 and 319 on. So C30 has no cite to check in this stretch.

**Unit not yet told (in hand; C1; open).** Printed 235: "Years later, in 1966, when Mao launched the Cultural Revolution — calling upon the country's youth to rise up in criticism against their professors and the Communist party — would remember conversations like this." Li dates Mao's call to the youth to 1966 without a day. The calendar's May–Aug. 1966 entries on the call were looked for by words ("youth", "young", "students", "rise up", "professors") and none is a clear match, so no cite was written. This unit is open: the merger or the next reader must place it on the Mao entry of the call (its first entry, 1966) with `cite` (`[[w.zhisui-private-life-of-chairman]], 235`), or enter it.

## Passed over

Outside the span (C32, "outside the span", with the date as the source gives it):
- printed 154 | early summer 1956 (Guangzhou) | Jiang Qing's gift of cloth and the rumour that follows; Li's talk with Mao about it | outside the span
- printed 158–160 | 1956, Guangzhou (the stay begins in early summer 1956, printed 154; the swim is not dated closer) | Mao's swim in the Pearl River; the test swims and the Yangtze question; Han Qingyu and Sun Yong | outside the span (1956)
- printed 162 | June 1959 | Mao's unscheduled stop at an island, and the search of the island that followed | outside the span (1959)
- printed 181 | 1959 | the resignation of Mao from the presidency becomes public and takes effect (Li: "in 1959") | outside the span (1959)
- printed 183 | 1956 | the Eighth Party Congress, and the Liu and Deng views that Li describes | outside the span (1956)

Not passed over, but not read: every page of the stretch other than those listed above is unread by eye (C25; see "Why the reading stops"). The rows for those pages are the survey's, not this run's.

Not passed over on a ground C10 gives: printed 235 (above, "Unit not yet told").

## Leads

- The Twelfth Plenum date and the Deng expulsion: a Check is written (above). Li's "1969" is the only date in the stretch read by eye that the calendar contradicts.
- Printed 216: Li's own statement that most of the rightists were falsely accused is his judgment (C28), told as "Li writes", not as fact.
- Printed 217: the 1959 resignation is outside the span; the other reader's pages are at printed 300–430.
- Printed 217: Mao's figure of 30 million "enemies of the people", said to Li "one day"; the page gives no date (Li places it with the 1957 campaign by context). Not told: no day is dated by the source.
- Printed 233–235: the Chengdu passages (Mao's remarks on the young and on learning; the "greater, faster, better" slogan, which Li first hears there). The page gives "In Chengdu" and no year. Check: the Chengdu meeting's dates before any entry is made; if 1958, outside the span.
- The reader of pages 300–430 (Dec. 9 patches) and the remainder of 161–300 need the survey: `grep` on the PDF text (`pdftotext -layout -f 187 -l 336`) for `19(6[0-9]|70)` will find the in-span dates in this stretch, as it did here.

## Note on the copy's language

The English text layer is clean on the pages read. No page image was needed. Quotations are not reproduced beyond the words an entry needs.
