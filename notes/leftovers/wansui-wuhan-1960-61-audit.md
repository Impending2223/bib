# Audit: Mao Zedong sixiang wansui (Wuhan, 1968), vol. 4 for 1960 and vol. 5 for 1961

Patch: `inbox/2026-12-02-wansui-wuhan-1960-61.yaml`, corrected in place. patch-check: 0 errors, 4 warnings (two duplicate flags, both distinct: see below).

## What was read

The Drive file of all five volumes, fetched whole with curl, 1,592 pages. The offsets hold: vol. 4 printed page = PDF page less 880 (checked at 263, 291, 335, 352), vol. 5 printed page = PDF page less 1245 (checked at 1 and 12). Every page of the part was read from the page image: vol. 4, 263–97, 335–41 and 351–52; vol. 5, 1–12. The textbook notes (vol. 4, 297–334) were searched by OCR and read from the image at 297, 326–27 and 329. The contents of both volumes were checked against the reader's list: 28 items of 1960 in vol. 4 and 13 of 1961 in vol. 5. None was skipped.

## Counts

- Ops read in: 77 (32 add-words, 30 cites, 7 names, 5 checks, 3 adds).
- Held as written: 29.
- Corrected: 43 (most add-words cut to fit about 100 words a line, some with errors fixed; 9 cites given a narrower `on:` or the right page; 3 checks reworded; 2 names ops; 1 add).
- Struck: 5 (2 adds, 2 cites, 1 names op).
- Added: 20 (2 new entries, 5 cites, 4 add-words, 7 checks, 1 variant, 1 to-check).
- Ops in the patch now: 92.

## Main corrections

- The textbook notes (vol. 4, 297–334) were added as a new entry dated only "1960". That entry is struck. The notes are the record of the reading that the calendar already has as one event, finished on Feb. 9, 1960 (`cal.1960-02-09.china-leadership`). The volume is now cited there for the last talk's points (326–27, 329), with the notes' closing verdict added (327). A Check says the volume prints the notes undated, after an item of June 21, 1960. The ledger claim on `cal.1960.china-leadership-122` was dropped.
- The Apr. 28, 1961 add was a duplicate of `cal.1961-04-27.china-leadership-4`. That entry is the same talk with the same guests, 11 p.m. to 12:30 a.m. at Hangzhou, and it ran past midnight. The add is now a cite there, with the "right line" passage added and a Check on the date. The ledger claim on `cal.1961-04-28.china-leadership-12` was dropped.
- May 27, 1960 (Montgomery): the Korea and coronation passage is on p. 291, not on 284–90. The add-words now hold Mao's terms on Taiwan, which the reader left out: no war with America over it, and no force against Chiang unless Chiang uses force. They also say what keeps Britain from exchanging ambassadors (Gyalo Thondup is named) and that Montgomery is to return "next year", which the reader also left out. A cite for "cold-war coexistence" (282) was added.
- Mar. 24, 1960 (Tianjin): the reader added about 120 words to a line that already had 119. They are cut to about 40. Mao's report of what he had told a German visitor about the communes is a separate, earlier act, so it is now an entry of its own (`cal.1960-03-24.china-leadership-14`, "By Mar. 24", with a Check on the day).
- Dec. 24, 1960: after the reception, Mao gave Chu Tunan an instruction on art learning from abroad. That is a separate act and is now its own entry (`cal.1960-12-24.china-leadership-13`), which follows the reception. Chu Tunan is now named as present at the reception.
- March 1961 (Guangzhou): the volume dates the first part of the extract only "March". It is about the two egalitarianisms, so it is moved from the Mar. 23 entry to Mao's Three South speech (`cal.1961-03-13.china-leadership-2`), with a Check on the day. The part dated Mar. 23 stays on the Mar. 23 entry.
- Wrong words fixed. May 7: China was "a semi-colony", not "a colony in all but name". Nov. 15: "a few months", not "about a month". Apr. 19, 1961: Mao "wishes the Cuban people victory", not "greets them on their victory". May 8: the passage the reader wrote as "abroad he would not take the name" is Mao's advice that friends abroad give their communes another name. Mar. 30: the cite is pinned to 263–64 alone. The second printing, at 352, which has 595 returns, is entered as a variant.
- Cites that claimed more than the page holds were narrowed with `on:`. Mar. 18: the page does not mention Jishan, so a Check was added on which document of Feb. 2 is meant. The other entries narrowed: Mar. 22 (Anshan), Mar. 25 (Nie), June 15, June 18, Sept. 6 and Sept. 29, 1961.
- Two cites were struck. The cite on the Mar. 23, 1961 letter: the volume prints only its passage on philosophy, so that passage stays as add-words. The second cite on May 30, 1961: the volume's heading does not show who gave the paper its title.
- New Checks: Oct. 27, 1960 (the volume prints among Mao's texts a comment the Wengao says Deng Zihui drafted); July 18, 1960 (the second part of the extract, after a row of crosses, may be from another session); Aug. 1, 1961 (the letter is signed July 30); Mar. 23, 1961 (whether the letter as printed in full holds the volume's passage).

## The card

`w.mao-zedong-sixiang-wansui` is a work of its own. It is the Wuhan printing of 1967–68, in five volumes, each with its own page numbers. The Beijing 1967 card (`w.mao-zedong-sixiang-wansui-beijing-1967`) is the one-volume collection that Teiwes and Sun cite. One passage shows they differ: Mao's words on Lin Biao's inquiries at Guangzhou and Yangcun are on p. 365 of the Beijing volume and at V, 10 here. The card's note said its compilers were given "as the scan's own record has them", which describes the copy. It now reads "Compiled by 钢二司武汉大学总部 and others."

## Duplicate flags for the merge

- `cal.1960-01.china-leadership-21` against `cal.1960-01.china-leadership-3`: these are different acts (science prizes, and Mao's notes on *Taiwan Conditions*). Settle with `--take keep`.
- `cal.1960-12-24.china-leadership-13` against `cal.1960-12-24.china-leadership-11`: also different acts (Mao to Chu Tunan on art, and Chen Yun on storytelling). Settle with `--take keep`.
- No true duplicate remains. The one there was, Apr. 28, 1961, is now a cite.

## Lines still over about 100 words

Each of these lines was already long before this patch, from the nianpu, the diaries and other works. Additions from this volume were held to about 15 to 40 words each. Cutting the other sources' words would need `kind: reword` edits, which are outside this audit. The lines: Jan. 13, 1961 (about 205 words); June 12, 1961 (about 178); Jan. 18, 1961 (about 175); Mar. 24, 1960 (about 160); Mar. 30, 1960, Nov. 15, 1960 and Dec. 24, 1960 (about 130 each); May 27, 1960 (about 128, from a ten-page record); Mar. 23, 1960 (about 124). The agricultural documents patch also adds to the Nov. 15 and Mar. 23, 1960 lines.

## What waits

- The day of the science-prizes instruction (Jan. 1960), and the day and the person in the German conversation.
- Whether the Mar. 23, 1961 letter, as printed in full (Zhongyao wenxian XIV, 225–227), holds the volume's passage on philosophy.
- *Xinhua yuebao*, 1961, no. 11, the source the volume gives for Oct. 7, 1961. It is entered under To check.
- Made public: this volume is a Red Guard printing, so it is never "made public" (R27). The new entries carry "Circulated in China:" and no Made public year. An earlier open printing was not looked for.
