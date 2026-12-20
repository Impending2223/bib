# Cankao xiaoxi 参考消息, Jan. 18 and Jan. 21-22, 1960 (reader, Sonnet, Dec. 17, 2026)

Patch: `inbox/2026-12-17-ckxx-1960-01-18.yaml`. Witnesses: `inbox/witnesses/2026-12-17-ckxx-1960-01-18.yaml`. People rows added to `sources/people.yaml`: none.

## The copy

cn.govopendata.com, `/cankaoxiaoxi/1960/01/DD/P/`, full text, fetched by `curl`-equivalent with a browser User-Agent, two seconds apart. No printed pages: the paper is cited by date and its page 1 to 4. No page image on the site; the text is the copy. The notes of a page are the dateline and source line each item carries; there are no numbered notes.

## Pages read

- Jan. 18, 1960, pages 1 to 4: HTTP 404 on all four ("该版面暂无参考消息数据"), tried once at the start of the run (Dec. 17). Still missing. Not read.
- Jan. 19 and 20: read by the Dec. 10 reader; not read again.
- Jan. 21, 1960, pages 1 to 4 (7, 11, 10 and 11 items by each page's own table of contents): read, every item.
- Jan. 22, 1960, page 1 (10 items): read, every item.
- Left unread: Jan. 22, pages 2, 3 and 4 (read for their contents only to plan; nothing from them is in the patch); Jan. 23 on. The next reader starts at Jan. 22, page 2, item 1 ("日本人民对中国抱真实的敬佩和同情").

## Orphan claims

The ledger holds 28 claims of a patch named `2026-12-10-ckxx-19600121` (Jan. 21 and 22 events: Subandrio's reply, the Diệm departure, Kishi at Honolulu and others). No such patch is in `inbox/`, `inbox/held/` or `inbox/merged/`, and the Dec. 10 reader's note says it entered nothing from Jan. 21. The same events are entered in this patch under fresh ids. `./bib dupes` lists the orphan claims as the possible duplicates. If the old patch turns up, fold one into the other; otherwise `./bib ledger drop 2026-12-10-ckxx-19600121 ID...` releases them.

## Cites already made (C29)

No entry in the tree cited a page of Jan. 21 or 22 before this run (grep for `cankaoxiaoxi/1960/01/21/` and `/22/` in `lists/cal` finds no line). The cites this patch makes to entries already in, by `primary`, `add-words` and `check`:

| entry | page | outcome |
|---|---|---|
| cal.1960-01-14.south-asia-2 (Mrs. Menon at Patna) | Jan. 21, 1 | supports part: the *National Herald* of Jan. 15 reports a students' meeting at Patna on the 14th, the entry a lecture at Patna College; words added (the buffer state, the Simla Convention); Check that they are one occasion |
| cal.1960-01-19.japan-and-korea (the signing) | Jan. 21, 2 | supports part: the signers' names and Eisenhower's remark; words added |
| cal.1960-01-20.south-asia (Voroshilov's arrival) | Jan. 21, 2 | supports part: the airport welcome planned by Nehru and Prasad; words added; names tagged |
| cal.1960-01-19.laos-2 (U.S. News & World Report) | Jan. 21, 2 | supports; the AP report with Parsons's London and Paris meetings |
| cal.1960-01-20.china-leadership-3 (the exchange of instruments at Peking, Jan. 20) | Jan. 22, 1 | the page gives another account: Subandrio says on Jan. 20 the exchange is likely put off to Jan. 25; Check |
| cal.1960-01-20.indonesia (the exchange "to be") | Jan. 22, 1 | same; Check |
| cal.1960-01-10.china-foreign-4 (the National Assembly's convocation) | Jan. 22, 1 | the page gives Feb. 20, the entry Jan. 20 (from NHK on the Jan. 12 page, which the editors' note on the Jan. 22 page calls a mistake); and May 20 for the end of the terms, March in the entry; words added, Check |

## Passed over (C31)

How the list was made: each item of every page read was set against C9 and C10; items that sit before the span or are the page's own reprint of a 1959 matter are listed, with the date as the page gives it. Each row names its ground; no other item was left out.

| page | date | event | ground |
|---|---|---|---|
| Jan. 21, 1 | Apr. 1959 (the article is *Le Figaro*, Dec. 22-25, 1959) | Bai Ren's two weeks in Guinea; the Nationalist ambassador's visit days before | outside the span |
| Jan. 21, 1 | Jan. 15-18, 1959 by the article's date (the page gives no year) | Conakry congress of the Black African workers' confederation, Ma Chungu's speech, Sékou Touré's reply | outside the span |
| Jan. 21, 1 | eve of Oct. 1, 1959 | Guinea's Education Minister Diawandou arrives at Peking | outside the span |
| Jan. 21, 4 | Nov. 21, 1959 | *Christian Science Monitor* on American universities' African programs | outside the span |
| Jan. 21, 4 | Dec. 10, 1959 | *The Times* on the Library of Congress African section and the Carnegie grant of $200,000 | outside the span |
| Jan. 21, 3 | 1954 and 1956 | Dulles and Eden on Indochina and Suez, as told in Eden's memoirs | outside the span (the printing of the memoirs, Jan. 1960, is entered) |
| Jan. 22, 1 | Dec. 1959 | forty-odd Chinese leave Bali by ship, Indonesians weeping at the quay | outside the span |

## Leads (C32)

- Jan. 21, 4: the Hong Kong paper's dispatch mentions Cameroon's independence and the inauguration of Liberia's President as past; the page does not date either. Both are calendar matters whichever source dates them; look in the Public Papers and the UN records for the days.
- Jan. 21, 3 and 4: the full names of McNeil (Harvard), the Algerian ministers named in Chinese only, Upadhyaya, and the head of African affairs at State (韦耳博恩): the entries carry Checks.
- Jan. 21, 1: the Figaro series, Dec. 22-25, 1959: the original is the primary witness of every part of the Jaquet-Francillon entries; not held.
- Jan. 22, 1: whether the Jan. 19 reply of Subandrio went "next week" (Jan. 25-29): the Indonesian Foreign Ministry's release.

## Method and doubts

- Ids were chosen by a local script from the tree, the pending patches and the ledger, and claimed in the ledger (`inbox/new-entries.tsv`) under the patch's name. The cites are in the form of the Jan. 15-20 patches (`[[w.cankao-xiaoxi]]`, the issue's date and page).
- Names: persons with a row or a `name:` key in the tree are tagged; the Algerian ministers, the three dropped secretaries of state and the others the page gives only in Chinese are written as the page has them, with a Check.
- The day's order: `follows` links are set only where the page's words show the order (the second talk, the receiving of Chiang Ching-kuo, the press conference, the departure at noon; the signing's remarks; the session, the communiqué, the reshuffle).
- Places: Jamshedpur, Tripoli and Shillong are new place keys.
