# Audit of names-checks-1 (Dec. 17, 2026)

The patch `inbox/2026-12-17-names-checks-1.yaml` settles Check notes on names for data rows 1-196 of `notes/names/check-notes-names.tsv`. Its left-list is `inbox/2026-12-17-names-checks-1-left.tsv`. Audited by Claude (Opus).

## What was checked

- All 4 ops. For each one I read the entry as it stands, the tree entries the new note cites, `sources/people.yaml`, `sources/name-table.tsv`, and the cited newspaper page, fetched again from cn.govopendata.com.
- Coverage. The 4 ops and the 192 left rows cover all 196 data rows, with nothing missing and nothing extra. Two ids each have two rows in the list.
- A sample of the left rows: every fifth row (left rows 3, 8, 13 ... 188), 38 rows in all.
- `./bib patch-check` on the mended patch gives 0 errors and 4 warnings. Each warning only says that an edit sets just `n`. An edit is the right op here, because each one removes a Check.

## The ops

- `cal.1960-01-04.laos`: borne out. The page (*Renmin ribao*, Jan. 6, 1960, 6) prints 老挝王国军队监察长富米·诺沙万 announcing the decision on the 4th. `cal.1960-01-04.laos-8` has Phoumi Nosavan, Inspector General of the Armed Forces, giving notice of the same decision on Jan. 4, from *Lao Presse*. So the same office and the same act identify him. No text is lost.
- `cal.1960-01-05.vietnam-hanoi-4`: borne out, with one wording fault, now mended. The page prints 政治局委员长征 giving the report and 黄国越 reading the telegrams. The note said both names are "as the register has them". But only Hoàng Quốc Việt is in the register (黄国越). Trường Chinh is held by his name entry in the Vietnam list (`vn.who.truong-chinh`, Politburo). The sentence now says so.
- `cal.1960-01-07.space-2`: borne out. The page (*Cankao xiaoxi*, Jan. 9, 1960, 1) prints 新闻官怀特 ("press officer White"). `cal.1960-01-04.laos-5` names the State Department spokesman of that week as Lincoln White, from the *Washington Post* of Jan. 5. The entry already carries the tag `name:white-lincoln-p`. The second Check, on the day, is kept.
- `cal.1960-01-13.south-asia-3`: borne out, with one wording fault, now mended. The page (*Cankao xiaoxi*, Jan. 16, 1960, 1) prints 英国协办联邦关系事务大臣奥耳波特. The note said both cited entries give Alport as Minister of State for Commonwealth Relations. Only `cal.1960-07-28.africa-4` does. `cal.1960-07-04.africa-2` calls him only "Minister of State", in the Commons debate on South Africa and the Commonwealth. The sentence now says what each entry gives, and it names the office the page prints.

## Faults by kind

- A reading guessed: 0.
- A Check dropped while unsettled: 0.
- A name tag on the wrong person: 0. No op changes a tag.
- Text lost: 0. Every new note keeps the old note's words, its characters and its other Checks.
- A note that misstates its evidence: 2 (vietnam-hanoi-4, south-asia-3). Both are mended in place.
- Ops struck: 0.

## The left rows (sample of 38)

All 38 rows were rightly left. Most ask for the Latin form of a foreign name, paper or body that the page gives only in Chinese. Where the tree has the same form elsewhere, it comes from another Chinese source, not from a source in Latin letters: Suska 苏斯卡 in 1961, Wandel 汪戴尔, Kawilarang. Several rows also hold a Check on the day, which nothing at hand settles. The Japanese and Korean rows (岩间正男, 丰田四郎, 伊关, 金英秀, the two surgeons) have no cited authority for a reading.

One row could have been settled in part: `cal.1960-01-10.china-foreign` (left row 133). FRUS's lists of persons hold "Winzer, Otto (SED)", and the entry is already tagged `name:winzer-otto`. But `cal.1960-01-05.china-foreign-2` writes the same 文策尔 as "Wenzel", First Deputy Foreign Minister, so the tree contradicts itself. Verner and Wandel have no source in Latin letters at hand. I left the row as it is. A reader should settle Winzer and Wenzel together.

## Other points

- The first pass's report says `cal.1960-01-04.soviet-union-2` is tagged Krishna Menon. It is not: the entry has no Menon tag, and the list's row shows none. The row was rightly left. The tree (`cal.1960-01-09.south-asia-7`, his arrival in New Delhi) gives the ambassador's full name only in characters, 西维桑卡尔·梅农, and nothing at hand prints it in Latin letters.
- The tree renders 印度新闻处 as "Indian News Service" in `cal.1960-01-14.south-asia-2`, while `cal.1960-01-09.south-asia` names a "Press Information Bureau, New Delhi". The left row `cal.1960-01-13.china-foreign` asks for this agency's name. A reader should settle all three together.
