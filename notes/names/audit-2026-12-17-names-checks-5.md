# Audit of names-checks-5 (Dec. 17, 2026)

The patch `inbox/2026-12-17-names-checks-5.yaml` settles Check notes on names for data rows 785-980 of `notes/names/check-notes-names.tsv`. Its left-list is `inbox/2026-12-17-names-checks-5-left.tsv`. Audited by Claude (Opus). Read first: `rules/content.md` whole, `notes/guide/names.md`, and `notes/guide/entries.md`, "Characters".

## What was checked

- The ops. The first pass wrote none: the patch had an empty ops list, and the left-list held all 196 rows.
- Coverage. The left-list's 196 rows match the list's rows 785-980 one for one, in the same order. They cover 188 entries, because 8 entries have two rows each.
- A sample of the left rows: every fifth row (left rows 1, 6, 11 ... 196), 40 rows in all. For each one I read the entry as it stands, `sources/people.yaml`, `sources/name-table.tsv`, FRUS's lists of persons (`sources/frus-names`), and every other calendar line that gives the same characters or a Latin form of the name. No cited newspaper page was opened.
- A scan of all 196 rows for two kinds of row that the sample showed could be settled: a Check that only records the book's characters for a person the tree already holds, and a Chinese name whose characters a register row holds.
- `./bib patch-check` on the mended patch gives 0 errors and 2 warnings. Each warning only says that an edit sets just `n`. An edit is the right op here, because each one removes a Check.

## Faults by kind

- A reading guessed: 0.
- A Check dropped while unsettled: 0.
- A name tag on the wrong person: 0.
- Text lost: 0.
- A row left that the tree could settle: 3 (2 in the sample, 1 found by the scan). The audit added an edit for each, so the patch now has 3 ops.
- A wrong reason in the left-list: 2. Row 31 (Azikiwe) says the Latin form is not in the names table, but the table holds "Nnamdi Azikiwe" as the series' form, and FRUS holds him. Row 196 (Chen Shuliang) asks for a cited Latin authority under C13, but he is Chinese, so his series' form is Pinyin, and the register holds him.
- The first pass's report says the tree gives no cited Latin authority for any row. That is not true for the 3 rows below.

## The ops the audit added

- `cal.1963-10-02.china-leadership-4` (left row 31). The book prints 纳姆迪·阿齐克韦, President of Nigeria, on Oct. 2, 1963. FRUS 1964-68, XXIV, list of persons, has "Azikiwe, Nnamdi", "President of Nigeria from 1963". The office and the date identify him. The entry is already tagged `name:azikiwe-nnamdi`. The Check becomes a sentence that gives the book's form and the FRUS entry, in the form the names-checks-3 audit used for Kayibanda.
- `cal.1963-11-27.china` (left row 196). The register now holds Chen Shuliang 陈叔亮 (PRC), so the Check's "no name entry" no longer holds. Every line in the tree that gives 陈叔亮 is about China's ambassador to Cambodia in 1962-63, or about the same man later. The entry is already tagged `name:chen-shuliang`. The characters from the Check now follow his name in `c`, where readers record them; the build drops them from the shown line. The Check is removed. This also ends a fault of order: the Check stood before "The order:" and "Names:" (C19).
- `cal.1963-11-27.china-leadership-2` (left row 195, found by the scan, not in the sample). The book prints 亨利克·比尔, Secretary-General of the League of Red Cross Societies. `cal.1961-01.china-leadership-12` names Henrik Beer, secretary general of the League of Red Cross Societies, from Dikötter, *Mao's Great Famine*, 115 n.39, which prints the name in Latin letters. The office identifies him. The Check becomes a sentence that points to that entry and cites the page.

All three are `kind: reword`, and each lists its Check in `settles:`. The left-list still lists these three rows, and this patch settles them.

## The sample of left rows (40)

Could have been settled: 2 rows (31, 196; above).

Could have been settled in part: 1 row. Row 11, `cal.1963-10-01.china-foreign-19`, asks for three Romanian names. Two Romanian Foreign Ministry telegrams of May 10, 1966, printed in English by the Wilson Center (`cal.1966-05-10.vietnam-diplomacy`, `-2`), name "Mezincescu, Deputy Foreign Minister". The paper's 爱德华·米辛契斯库 is a deputy foreign minister in 1963, so this is very likely the same man. But those telegrams give the surname only, so they do not bear out "Eduard". The other two names have no source in Latin letters. I left the row for a reader.

Rightly left: 37 rows.
- A Japanese or Korean reading with no cited authority (C13): 11 rows (36, 51, 66, 71, 86, 91, 96, 101, 121, 146, 156). The register writes these persons in quoted Pinyin. No line in the tree cites a source that prints them in Latin letters.
- A foreign name that the source gives only in Chinese, with no source in Latin letters in the tree: 25 rows (1, 6, 16, 21, 26, 41, 46, 56, 61, 76, 81, 106, 111, 116, 126, 131, 136, 141, 151, 161, 166, 171, 176, 186, 191). Where the tree writes a Latin form elsewhere, it comes from a Chinese source with no cite: "Soesanto Tirtoprodjo" for 苏山多·蒂托普罗佐 (one 1960 entry marks it back-converted), "Martin Ferenc" for 马尔丁·费伦茨, "Mäkelä" for 麦基拉, "Abdul Qayyum" for 阿布杜·卡尤姆. FRUS's "Montero, Raul" is a Chilean admiral, not the former Interior Minister of row 189. Row 16 is a Vietnamese name in Chinese characters, and no source gives its diacritics.
- Not a name of a person: 1 row (181, the gate at Rawalpindi). It also asks for the day. Both need the page or another record.

## For the session

- Row 188, `cal.1963-10-27.china` (outside the sample), could be settled in part. The register holds Liu Ningyi 刘宁一, Fang Yi 方毅 and Li Zhimin 李志民, so their characters could follow their names in `c`. Li Zhimin is named in `c` but is not tagged and is not in "Names:". The other part of the Check, the heads of the women's and youth delegations, needs the book's page.
- Henrik Beer has no name key, so `cal.1963-11-27.china-leadership-2` names him without a tag. The 1961 entry has none either. A tagging pass can add a register row and tag both entries (C12).
- The left-list gives one reason to every row. It does not say which Check it means for the 8 entries that have two rows in the slice.
