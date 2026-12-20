# Audit of names-checks-6 (Dec. 17, 2026)

The patch `inbox/2026-12-17-names-checks-6.yaml` settles Check notes on names for data rows 981-1176 of `notes/names/check-notes-names.tsv`. Its left-list is `inbox/2026-12-17-names-checks-6-left.tsv`. Audited by Claude (Opus). Read first: `rules/content.md` whole, `notes/guide/names.md`, `notes/guide/entries.md` "Characters", `tools/bib/cjk.py` STYLE, and the audits of slices 4 and 5.

## What was checked

- Coverage. The 8 entries the patch settles and the 188 rows of the left-list together match the slice's 196 rows one for one. Three ids have two rows each in the slice.
- Every op: 14 ops, 8 edits and 6 tag ops. Each was checked against the entry as it stands (`./bib show`; every base was still current), `sources/people.yaml`, `sources/name-table.tsv`, FRUS's lists of persons (`sources/frus-names`), and every calendar line that gives the same characters or names the same person. No cited page was opened: each Check records what its page prints, and no op needed more.
- A sample of the left rows: one in five (left rows 1, 6, 11 ... 186), 38 rows, checked the same way.
- A scan of all 188 left rows for characters the names table ties to a person the tree writes in Latin letters.
- `./bib patch-check` on the mended patch gives 0 errors and 1 warning. The warning says that the Suryadarma edit sets only `n`. An edit is the right op, because it removes a Check.

## What bears the fixes out

- Liao Chengzhi 廖承志, Nan Hanchen 南汉宸, Lu Xuzhang 卢绪章: the register holds each with these characters, and the names table finds each in many entries. Lu is Vice-Minister of Foreign Trade in `cal.1963-10-06.china-foreign-21`, as here.
- Meng Ying 孟英: the register's row and every line with these characters is one career in Africa: deputy head of the Foreign Ministry's West Asian and African department in 1963, ambassador to Zanzibar in 1964, ambassador to the Central African Republic in 1965.
- Wang Yutian 王雨田: the register's row is the director of the same department in 1963-64, and `cal.1965-01-28.china-2` names him ambassador to Kenya, as here.
- Malcolm MacDonald: the line already named him. The tag `name:macdonald-malcolm-john` is the key the tree's other MacDonald entries use. The calendar names him Kenya's governor and Governor-General in 1963 (`cal.1963-10-02.china-foreign-50`, `cal.1963-12-12.china-leadership-14`).
- Suryadarma: FRUS 1958-60, XVII, list of persons, has "Suryadarma, Indonesian Air Marshal", in Latin letters. The entry calls him Air Marshal. The entry was already tagged.
- Mohamed Yala: the office identifies him. `cal.1964-08-19.china-leadership-13` gives the same characters for Algeria's first Ambassador to China. No source in Latin letters gives his name (see below).

## Faults by kind

- Characters written into "Names:" in the data: 8 edits, all of them. The build gives a "Names:" person's characters itself (`cjk.py` STYLE 3), and a transcribed foreign name takes none there (`entries.md`, "Characters"). Mended: every "Names:" sentence is bare. The six Chinese persons' characters now follow the name in `c`, where readers record them; the build drops them from the shown line. The book's characters for MacDonald, Yala and Suryadarma now stand in the note, in the cite's parenthetical or in a sentence of their own, so no text is lost.
- A Check dropped while unsettled: 1 (`cal.1964-08-06.china-leadership-5`). The identity is settled by office, but the spelling is not. No source in Latin letters gives the name, and the calendar writes both "Mohamed Yala" and "Mohammed Yala", all from Chinese books. Mended: the tag stays, and a narrower Check stays: "Check: the name in Latin letters; the calendar writes both Mohamed Yala and Mohammed Yala, from Chinese sources only."
- A line that writes a form other than the person's series' form, in an entry the patch tags: 1 (the same entry, "Mohammed Yala" in `c`). The names table's fix rule would fail `./bib check` once the table is written again. Mended: `c` writes the register's form, "Mohamed Yala" (a reword).
- The evidence that identifies a foreign person not stated in the note: 2 (Yala, Suryadarma). Mended: a sentence gives the book's form and the entry or FRUS list that identifies him, in the form the audit of slice 5 used for Azikiwe.
- A reading guessed: 0.
- A name tag on the wrong person: 0.
- Text lost: 0.
- Ops struck: 0.

The patch now has 16 ops: the 8 edits, mended; the 6 tag ops; and 1 edit and 1 tag op the audit added (below). Its `by:` line adds "audited by Claude (Opus)".

## The op the audit added

- `cal.1963-12-28.china-leadership-7` (left row 26, data row 1007). Deng Xiaoping meets 坎苏·高拉, Laos's Minister of Health. `cal.1963-12-19.china-foreign` has Khamsouk Keola 坎苏·高拉, Minister of Health, arriving on the same visit. *Keesing's Contemporary Archives*, 17976, prints "Khamsouk Keola, Health Minister" in Latin letters (`cal.1961-01-03.laos-5`). The edit writes "Khamsouk Keola" in `c` (the line had "Khamsouk" alone), puts the nianpu's characters and the evidence in the note, adds him to "Names:" and drops the Check. A tag op adds `name:khamsouk-keola`, a row the register already holds. The left-list still lists this row; this patch settles it.

## The sample of left rows (38)

Could have been settled: 1 row (26, above).

Could have been settled in part: 2 rows.
- Row 41, `cal.1964-01-27.china-leadership` (data row 1022), three Japanese names. Chen Jian, *Zhou Enlai* (`w.jian-zhou-enlai`), 460 n.78a and 504 n.47a, prints "Kazuo Suzuki, Senior Director of Japan-China Trade Promotion Council" for Zhou's talk of Aug. 27, 1960 (`cal.1960-08-27.china-leadership`). That is a cited source in Latin letters for 铃木一雄, and the office is the same. The other two names, 西园寺公一 and 高野好久, have no such source. Left for a reader.
- Row 51, `cal.1964-02-16.china-leadership-4` (data row 1033), 乃比里, former prime minister of Thailand. The office points to the register's Pridi Banomyong (`pridi-banomyong`). But his Latin form in the tree also comes from Chinese books only. Left for a reader.

Rightly left: 35 rows.
- A Japanese reading with no cited authority (C13): 3 rows (6, 81, 151).
- A foreign name the source gives only in Chinese, with no source in Latin letters in the tree: 21 rows (1, 31, 36, 56, 61, 66, 76, 91, 101, 106, 111, 126, 131, 136, 156, 161, 166, 171, 176, 181, 186). For example, the Polish ambassador 克诺泰 (row 66) is written "Knothe", "Knote" and "Jerzy Knothe" in the calendar, all from Chinese books.
- A point that needs the page or another record, or that is not a person's name (a day, an hour, a site, an office's name, which leader on which day): 11 rows (11, 16, 21, 46, 71, 86, 96, 116, 121, 141, 146).

A wrong reason in the left-list: 2 rows. Row 26 says no printing in Latin letters is at hand, but Keesing's is. Row 41 gives the reason for a non-Japanese name, but the three names are Japanese, and one has a cited authority.

## The scan of all 188 left rows

The scan found one more row outside the sample that could be settled in part. Data row 1127, `cal.1964-06-29.china-leadership-2`: the book's 阿吉托罗普 heads the Indonesian party's delegation as deputy general secretary. `cal.1964-06-27.china-leadership-7` names Jusuf Adjitorop, deputy general secretary, arriving with that delegation, and the register holds him. No source in Latin letters for the name was found. Left for a reader.

## For the session

- The first pass's report says nothing in the slice had a cited Latin authority. That is not true for Khamsouk Keola (Keesing's) or for Suzuki Kazuo (Chen Jian).
- Suzuki Kazuo 铃木一雄: the register row `suzuki-kazuo` still writes "Lingmu Yixiong" in quotation marks, and many entries keep a Check for his name. Chen Jian's notes (above) could settle them in one pass.
- The calendar spells the Algerian ambassador two ways. `cal.1964-08-02.china`, `cal.1964-10-31.china-leadership-7` and `cal.1964-11-01.china-leadership-7` write "Mohammed Yala" and do not tag him.
- `cal.1964-02-13.china` names Saitō in `c`. He has no register row and no tag (C12).
- `cal.1964-07-19.china-leadership-3` writes "Kuroda Hisao" in "Names:", while `c` and the register give the quoted Pinyin and a Check stays open (C13). Other entries do the same for Suzuki Kazuo, Hakamada Satomi and Saionji Kinkazu.
- `cal.1964-03-11.china-army` writes the Cambodian chargé as Jin Song 金宋 without quotation marks; `cal.1964-03-13.china-army-2` quotes it ("Characters").
- `cal.1964-06-19.china-leadership-11` writes "Pedro Vásquez" in `c` without quotation marks, though its Check says no source gives the name in Latin letters.
