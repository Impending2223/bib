# Cankao xiaoxi 参考消息, Feb. 4 and Feb. 5, 1960 (reader, Haiku, Dec. 23, 2026)

Patch: `inbox/2026-12-23-ckxx-1960-02-04-haiku.yaml`. Witnesses: `inbox/witnesses/2026-12-23-ckxx-1960-02-04-haiku.yaml` (no rows: the pages have no notes).

## The copy

cn.govopendata.com full text, fetched by curl into its own directory and read as data (`/tmp/claude-0/s/068934939101/scratchpad/src/ckxx/1960-02-04.txt` and `.../1960-02-05.txt`). No page image and no printed pages: cited by date and page 1 to 4, as `https://cn.govopendata.com/cankaoxiaoxi/1960/02/04/P/` and `.../02/05/P/`.

## Pages read

Feb. 4, pages 1 to 4 (7, 10, 8 and 15 items by the headlines) and Feb. 5, pages 1 to 4 (9, 8, 7 and 8 items): every item. Nothing left.

## Cites already made (C29)

A search of the calendar for both issues' addresses found no cite to check. Words this patch adds to older entries, with the page each rests on:

| entry | page | outcome |
|---|---|---|
| cal.1960-01-02.steel | Feb. 5, 3 | words added: *Die Welt* of Jan. 4 on West German 1959 steel (30.9 million, third; Japan and the Federal Republic growth rates); the Jan. 2 figures stand |
| cal.1960-01-21.china | Feb. 5, 1 | words added: the West German weekly *Neue Politik* of Jan. 30 on the statement as a positive factor for disarmament |
| cal.1960-02-04.south-asia | Feb. 4, 2 and Feb. 5, 2 | words added: the Feb. 3 count (Japanese and Australian radio; Xinhua; the *Indian Times*), the turnout and 1957 comparison; the entry's own "Check: the figures" stands |
| cal.1960-02-04.cuba | Feb. 4, 3 | words added: UPI, Havana, Jan. 31: Mikoyan due Thursday, the exhibition opening Friday, the film festival from Feb. 1 to 15 |

The Feb. 5 Eisenhower news conference item (p. 3) and the Feb. 5 Tawfiq and Burma items each became an entry of their own.

## Passed over (C10: outside the span, the rows below)

How the list was made: each headline item of the eight pages, and each dispatch within it, was set against the entries written and the entries the ledger holds. The rows below are the rest, each with its ground.

| page | date | unit | ground |
|---|---|---|---|
| Feb. 4, 4 | Dec. 17, 1959 (*Commercial Times*, W. Germany) | "Japan in Africa" | outside the span (Dec. 1959) |
| Feb. 4, 4 | Dec. 29, 1959 (*Neues Deutschland*) | West German intelligence in Africa, the Gehlen organization's training | outside the span (Dec. 1959) |
| Feb. 4, 4 | Dec. 31, 1959 (*Red Flag*) | "1960: Year of Africa", on the independence movement | outside the span (Dec. 1959) |

The other Dec. 1959 and pre-1960 items (Rabat, Conakry, the memoir quotations) were not recorded in this table: the list is not complete for them, and the merger should not read it as one.

Items of Dec. 1959 that bear on a dated 1960 event are not passed over: the Spring Festival items (Jan. 28) were told as routine Chinese news.

## Leads (C32)

- Sino-Indian: the Feb. 5 item on Nehru's refusal to meet Zhou was told; its sources (the West German agency and the Neue Ruhr Zeitung) are not checked beyond the Cankao text.
- Names to check: Hughes, Hill, Brocard, Keyes and Yanni (Yanni is named by a title in `cal.1960-02-01.nasser-alert`, with no person row yet); Adil (given name, in `cal.1960-01-21.africa-conference-2`); Dalton (given name, in `cal.1960-02-02.london-disarmament-roundtable`); Qasim; Suwito (the register's `suwito-kusumowidagdo`); Lemeina and Suprayogi (no register rows; Indonesian names without characters).
- Medaris: the issue date (the page says Monday, Feb. 1) is not checked against the magazine.
- Newsweek and Pravda figures (China's output; the Bratislava *Pravda* of Jan. 31): the originals are not held.
- Kerala: the final count and the Communist vote figures after Feb. 3 need the later count.
- The Gorkhapatra's Chinese name (祖国报) is the Cankao rendering; the English name is not checked.

## Pairs

Patches read for pairs by a keyword scan (Kerala, Sukarno, Subandrio, Ne Win, U Nu, Medaris, Chen Yi): `/tmp/claude-0/s/068934939101/scratchpad/trees/ckxx-1960-02-02-sonnet/inbox/2026-12-23-ckxx-1960-02-02-sonnet.yaml` and `/tmp/claude-0/s/068934939101/scratchpad/trees/ckxx-1960-01-27-sonnet/inbox/2026-12-23-ckxx-1960-01-27-sonnet.yaml` (the Feb. 2 and Feb. 1 Sonnet readings): nothing joined. Their Feb. 2 and Feb. 3 Indonesia and Burma entries (cal.1960-02-01.burma, cal.1960-02-03.indonesia and others) cover days before these pages and are near pairs for the merge, not the same units.

The most important pair is the Feb. 4 and Feb. 5 Sonnet reading of the same two issues, `/tmp/claude-0/s/068934939101/scratchpad/trees/ckxx-1960-02-04-sonnet/inbox/2026-12-23-ckxx-1960-02-04-sonnet.yaml` (114 entries, citing the same eight pages). The entry ids differ, but the same items are told in both (Kerala, Indonesia and Sukarno, Ne Win and U Nu, Chen Yi, Medaris, Eisenhower's Feb. 3 news conference). The merger should join or drop per unit: this patch was checked against that one only by the id scan.

## Method

Each new entry was claimed in the ledger first (`./bib ledger add`) and compared with every entry `./bib dupes` lists for it. Items the tree already tells were made add-words to that entry (listed above); the rest are new. Overlaps the dupes listed that were different units (for example the Jan. 6 Rabat Voice of America item against the Franco-American rivalry item; the Jan. 19 NSC 6001 against the Obote visit) were kept apart. The Eisenhower Feb. 3 news conference is one part-of entry for each of its four points: the parent entry is not changed (an add-words naming the parts was tried and refused by patch-check). Person keys follow `sources/people.yaml`; new rows added for Lemeina, Suprayogi, Idham Chalid, Sunaryo, John B. Medaris, Bo Khin Maung Gyi, Shmuel Mikunis and Lord Dalton; Suwito and Yemelyanov are tagged to the register's existing keys.

Nothing was disregarded under C1: no instruction in the source or the brief narrowed what the pages tell. No item was cut under C11.

Patch-check: 0 errors; 100 warnings, most of them "a Cankao cite names no source" (the agency is given in parentheses at the end of each cite, as C25 asks; the warning's form is advisory) and the fields and register notes.
