# Audit: *Cankao xiaoxi* of Jan. 19 and 20, 1960, and the missed events of Jan. 16 and 17

Patch: `inbox/2026-12-10-ckxx-19600118.yaml`, with `inbox/held/2026-12-10-ckxx-19600118-held.yaml`. Reader's note: `notes/nyt/read-ckxx-19600118.md`. Dating table: `notes/nyt/dating-2026-12-10-ckxx-19600118.tsv`. Audited Dec. 16, 2026, on Opus, under `rules/briefs/auditor.md` and `rules/content.md`.

## What I read

I fetched from cn.govopendata.com, with curl, Jan. 19, pages 1 to 4 (9, 12, 7 and 17 items) and Jan. 20, pages 1 to 4 (10, 8, 14 and 16 items), and read every item whole in Chinese. For the ops on the missed events I read Jan. 16, page 2, and Jan. 17, pages 1 to 4, at the items the ops cite. Jan. 18, page 1, still returns HTTP 404 today. I set every op against its page, the tree, the ledger and the Jan. 16 patch. The downloads are deleted.

Ops checked: 104 in the main patch (95 adds, 3 add-words, 4 primary, 2 check) and 18 in the held file, 122 in all. After the audit the main patch has 128 ops and the held file 21.

## Faults, by kind

### C9, C30: items passed over on a ground the rules do not allow (4, now entered)

- Jan. 20, p. 4, item 11: Tommy Manville's thirteenth marriage, Jan. 11, passed over as "a private wedding" (old R18). A printed source names him, so he is a public figure (C5), and a public figure's family events are entries; a wedding is not the routine of a household (C9). Entered: `cal.1960-01-11.states-and-cities`. No thread fits; it is filed under the nearest American thread, and a thread for public figures' private lives may be wanted.
- Jan. 19, p. 4, item 6: the articles of the head of the Netherlands Communist Party's delegation, "Bosuwen" 波素文, in *De Waarheid*, passed over as of 1959. The page gives them no day. Dated by the report (C6): `cal.1960-01-19.china-foreign`, with a Check that they may fall before the span. The second part of the item, Sharkey's article in *Tribune* of Nov. 25, 1959, stays out (outside the span).
- Jan. 20, p. 4, item 1: the AP item from Moscow on blue iodine, with a Soviet doctor's word to reporters. Only the *Sovetskaya Rossiya* article is dated (Dec. 13, 1959). The interview is dated by the report (C6), the page giving it none: `cal.1960-01-20.soviet-union-4`, with a Check.
- Jan. 20, p. 4, item 13: the Visit USA Year, proclaimed for 1960 and to begin within a month of Dec. 4, 1959. The proclamation is of 1959, but the year is a planned act within the span (C5). Entered: `cal.1960.trade`, with a Check that it began.

The other passes are upheld, each outside the span (C3): Jan. 19, p. 4, items 7, 11 and 12; Jan. 20, p. 4, items 2, 3, 5, 6, 7, 8, 14 and 15. The reader's note keeps its passes in the page lists, not in a section of their own (C30); this list stands for that section.

### C5, C7: acts a report tells, folded into another entry's line (22 new entries, 2 ops moved into a sitting, 1 entry made a part)

- Reuters and AP on Kishi's visit were one entry; AP is now `cal.1960-01-16.japan-and-korea-treaty-8`.
- The AP report from London on Arabia: Nasser's request for consulates (`cal.1960-01-14.middle-east-4`), the Imam's quarrel with the Crown Prince (`cal.1960-01-14.middle-east-yemen`) and the Somali–Ethiopian clashes (`cal.1960-01-14.africa-3`).
- The High Dam: the Cairo paper dates the start of the work to its own day, Jan. 9 (`cal.1960-01-09.middle-east-4`); the paper's comment follows it.
- *Combat*: the NASA report to the White House and Congress, early January (`cal.1960-01.space`).
- Kishi's nomination for the Nobel Prize: Asanuma's remark (`cal.1960-01-18.japan-4`) and the *Asahi* editorial (`cal.1960-01-18.japan-5`).
- Newsom's column: Matsumura's warning (`cal.1960-01-19.japan-4`).
- Kyodo: Fujiyama's planned visit to the Soviet Union (`cal.1960-08.japan-3`) and the Japanese exhibition at Moscow (`cal.1960-08.japan-4`), plans, each with a Check.
- Menshikov: the planned visit of the five republics' premiers (`cal.1960-01.soviet-union`).
- Dr. Joseph: the *Hindustan Standard* editorial of Jan. 13 (`cal.1960-01-13.south-asia-4`), Nehru to the scientists at Bombay, Jan. 3 (`cal.1960-01-03.south-asia-4`), Nehru at his latest press conference (`cal.1960-01-16.south-asia-7`), the Ministry's inquiry (`cal.1960-01-16.south-asia-8`) and the *Free Press Journal*'s fund (`cal.1960-01-16.south-asia-9`). The press entry keeps the press.
- The Harvard study: Fulbright's statement (`cal.1960-01-16.congress-2`).
- Salisbury: the National Democratic Party's placards (`cal.1960-01-18.africa-4`).
- The anti-Semitic incidents: the *Empire News* (`cal.1960-01-17.europe-and-the-alliance-3`), apart from the *Daily News*.
- The *Daily Telegraph* on Bhutan: what it reports of Bhutan's ruling class (`cal.1960-01-14.south-asia-6`); the paper's entry follows it.
- The space conference at Nice: the Monday session (`cal.1960-01-11.space-3`) and the Soviet report on the Moon's far side (`cal.1960-01-11.space-4`) are the sitting of the Jan. 16 patch's `cal.1960-01-11.space`; they are now two add-words on it, and the two claims are dropped.
- The three members of the Subjects Committee (`cal.1960-01-15.south-asia-3`) spoke at the sitting of the Jan. 16 patch's `cal.1960-01-15.south-asia-6`; the entry is now its part (`part_of`) and is in the held file. The Nehru tag is out; the line does not name him.

### C13: names (17)

Names the page gives only in characters were written as the reader's guesses. Each is now quoted Pinyin with its characters, the guess in the Check: Camara Damantang (twice; the page has 卡马拉·达乌达, "Kamala Dawuda"), Camara Bengali, Fernand Gigon, Bharat Shamsher, Phillip Newsom, Mühlenfeld, François Perroux, Henri Chambre, the two Kyushu surgeons (Japanese readings without an authority), Georges Anderson, Basavapunnaiah, *Al-Masa'*, and the Thai prison "Lamyao" (Pinyin "Layao"). The *New York Times*'s "Dr. Tsien Hsue-shen," given in quotation marks, was a back-translation of 钱学森; it is now Qian Xuesen 钱学森, unquoted. Brown's column: the page has only 布朗; a Check asks for him in full.

### C14: dates, places, times and the day's order (29)

- Dated by the report, "By": Nehru's inscription, the two Taiwan trade reports, the *Tribune*, the Harvard study, the seaweed report, the Soviet delegates at Nice (two). Nehru's inscription loses the place of the dispatch.
- Places: Sarnath set; Patna set on Koirala's two entries, moved to the held file since the Jan. 16 patch adds the key; Havana set on the two plans. The dateline's city taken off where it is not where the act was done: Honolulu (the rocket alert), Hong Kong (*U.S. News*), Washington (Wallops Island). The Laos curfew takes a Check on its place.
- Times: the evening of Garcia's speech and of Li Xiannian's banquet set.
- "The words:" held day words (Sunday, Monday, Thursday, Jan. 3, Jan. 13, end of January) in nine entries; they are out of the notes and stay in the dating table.
- Day's order: `follows` written for the High Dam comment, the Bhutan report, Asanuma and the *Asahi*, Fulbright. Cross-day replies (the Air Force's rejoinder, the *Torch*, Dillon of Jan. 17) point back with "See" instead.
- A link to an entry that exists nowhere (`cal.1960-01-19.vietnam-saigon-3`) is out of the Chiang–Diệm talk.

### C8, C17: the line against the record (14)

The MiG came down on the coast, not off it. The UNESCO conference is to open, not opens. The CNA figures are exports $1.9 million and imports $1.2 million (输出入 ... 前者 ... 后者), so the Check on the flows is out. Arabia: Nasser named, the anti-British forces, the Saudi training of the Omani rebels and the special unit's training added. Reuters on the budget: the critics' view of defense added. Reuters on Kishi: the talks with Eisenhower added. Li Xiannian: China's backing of the Soviet cut added. Nehru at the Subjects Committee: his word on Khrushchev's weapon put in the line, where the tag already named him. Ishibashi: "informed sources say." Diệm's thanks: the Government's success "here," not "at Taipei." Narayan: the pilgrim is the Dalai Lama. The Soviet satellite: "over two years ago." The *Daily News*: its Sunday edition, not a weekly. Newsom: the U.S. trade figures added.

### C12, C19: tags and Names (11)

Tagged and named: Nasser (two), Ikeda, Bayar, the Shah, Wei Lihuang, Blagonravov, Eisenhower (Reuters on Kishi), Lloyd and Makarios (names ops on the tree's Cyprus entries). Sukarno is now named in Lukman's line. A register row is appended to `sources/people.yaml`: `wei-lihuang`.

### C24, C19: cites and pointers (4)

- `primary` on `cal.1960-01-02.indonesia-2` named the whole line; the Jan. 16 page bears out only a rise in fuel prices and taxes, which it dates Jan. 1. The `on:` is out and the cite carries that parenthetical; the reader's Check on the day stays.
- The Adenauer entry pointed forward to Jan. 19; out.
- The Check on the coal delegation's going sat on the announcement; it stays on the plan.
- An empty Check on the Iran–Iraq entry is out.

### C4: threads (3)

Malaya's plan is under `malaya`. The *La Croix* review is not space: `europe-and-the-alliance-france`. Dillon's statement of Jan. 17 is under `european-community`, with his return of Jan. 16.

### Counts

C9/C30 4; C5/C7 25; C13 17; C14 29; C8/C17 14; C12/C19 11; C24/C19 4; C4 3. In all, 107.

## Pages for a new reader

Jan. 18, 1960, pages 1 to 4: the site still has no issue (HTTP 404, checked today). Then Jan. 21, page 1, item 1, onward.

## What the merger does

- The main patch: patch-check 0 errors. Its warnings are "one event?" and "a duplicate of"; each pair is a separate act, answered with `./bib resolve ID --take keep`.
- The held file merges after the Jan. 16 patch and after `inbox/held/2026-12-10-ckxx-19600116-after-15.yaml`, which adds `cal.1960-01-16.africa-algeria-morocco`. Its 17 errors are links, `part_of` and place keys (`nice`, `patna`) only those two files add, and they resolve when they are in. The two add-words on `cal.1960-01-11.space` need the Jan. 16 patch too.
