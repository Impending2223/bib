# Audit: inbox/2026-12-17-names-checks-3.yaml (names Check notes, data rows 393-588)

Claude (Opus), Dec. 17, 2026. The patch and its left-list, `inbox/2026-12-17-names-checks-3-left.tsv`, for data rows 393-588 of `notes/names/check-notes-names.tsv`. Read first: `rules/content.md` whole, `notes/guide/names.md`, `notes/guide/entries.md` "Characters", and `tools/bib/cjk.py` STYLE 3 (how the build gives a "Names:" person's characters).

## Ops checked

The first pass wrote 8 ops: 6 edits and 2 tag ops. All 8 were checked against the entry as it stands (`./bib show`; every base was still current), `sources/people.yaml`, `sources/name-table.tsv`, and every line in the calendar that gives the same characters.

What bears the fixes out:
- Liu Chun 刘春, Liu Ningyi 刘宁一, Xu Guangda 许光达, Liu Fang 刘放, He Ying 何英: each has one register row, and every line in the tree that gives the name gives these characters and no others. The characters come from the Checks, which record what the cited book prints.
- He Ying: the register row `he-ying` has 何英, the characters the Check records. By the register's rule (one name and one string of characters, one man), the tag `name:he-ying` is right. The tie to the Kampala entry of Oct. 1963 rests on the same rule, not on a page.
- Nakajima: the register row `nakajima-kenzo` is written "Zhongdao Jiancang" in quotation marks, with 中岛健藏, the characters in the line. The tag is right. The Check for his Latin form is kept, as C13 requires.

Faults by kind:
- A reading guessed: 0.
- A Check dropped while unsettled: 0. The two Checks that were only partly settled keep their open part (He Ying's entry: the book's "First President Nyerere"; Liu Fang's: whether the two delegations traveled together).
- A name tag on the wrong person: 0.
- Text lost: 0.
- Characters written into "Names:" in the data: 5 ops (Liu Chun, Liu Ningyi, Xu Guangda, He Ying, Liu Fang). The build gives a "Names:" person's characters itself, at his first appearance on a page only (cjk.py STYLE 3). Characters written into the data would show in every entry. Mended: each Check's characters now follow the name in `c`, where readers record them (entries.md, "Characters"), and "Names:" is bare. The shown line drops them, so the page does not change. The edits are still `kind: reword`.
- A tagged person left out of "Names:" (C19): 1 (Nakajima, cal.1962-09-30.china-leadership-10). Mended: "Names: Chen Yi, "Zhongdao Jiancang"." This is the quoted Pinyin form, because no cited source gives a Latin reading (C13).
- A Check placed before "Names:" (C19's order): 1 (Liu Fang, cal.1962-07-06.china-2). Mended: the Check now comes after "Names:".

The patch now has 9 ops: the 6 edits, mended, 1 new edit (below), and the 2 tag ops. `./bib patch-check` gives 0 errors and 2 warnings ("sets only n"). Its `by:` line adds "audited by Claude (Opus)".

## The sample of left rows

38 rows were sampled, one in five: rows 1, 6, 11 and so on to 186 of the left-list. Each was checked against the entry, the register, the names table, FRUS's lists of persons (`sources/frus-names`), and a search of the calendar for the characters and the Latin forms. No cited page was opened.

Could have been settled: 1 row.
- `cal.1962-07-01.china-2`. The Check said the Latin form "Grégoire Kayibanda" was worked back from the Chinese. The entry is tagged `name:kayibanda-gregoire`, and FRUS 1961-63, XXI, list of persons, has "Kayibanda, Gregoire, President and Prime Minister of Rwanda from October 1961". That office identifies the man the line names (Prime Minister of Rwanda, July 1962). The audit added an edit: the Check becomes a note that gives the book's form and the FRUS list's entry. The left-list still lists this row; this patch settles it.

Rightly left: 37 rows.
- A Japanese or Korean reading with no cited authority (C13): 10 rows (安斋库治, 野坂, 铃木茂三郎, 铃木一雄, 野坂参三, 小宫市太郎 and 松田光男, 郑凤珪 three times, 袴田里见 and others). Some lines in the tree write Latin readings (for example, "Chŏng Pong-gyu", and "Nakajima Kenzō" in three entries of Oct. 1963), but none of those lines cites a source.
- A foreign name that the source gives only in Chinese, with no cited Latin form in the tree: 11 rows (帕里夫蒂, 贝·特塞玛, 卡马拉·穆萨·桑吉亚纳 twice, 兹尼贝尔, 雷纳托·高纳, 希拉维, 缪勒尔, the South African guests, a correspondent). The tree writes several of these in more than one Latin form, none of them cited. One more row is Petri (cal.1963-02-28.china-leadership-3). FRUS lists Lennart Petri as Swedish Ambassador to the People's Republic of China, but only in a document of 1968. The Check asks about the first name the book prints in characters, so it needs the page.
- A Chinese name, or a name cut in print, that needs the page or a third record: 4 rows (费丘民, 刘着春, 钱让能 against 錢能讓, 希克·沙阿).
- The Check is not about a name, and it needs the page or another record (a day, a place, Made public, the differences between Li Zhisui's English and Chinese editions, MacFarquhar's names): 12 rows.

The left-list's reasons: 2 sampled rows carry the stock reason about a Latin form with a cited authority, though their question is a Chinese name (费丘民; 钱让能 against 錢能讓). The first pass warned of this.

## For the session

- The left-list does not say which of an entry's two rows it means for the 5 entries with two Checks in the slice. It also does not list the open parts of the two partly settled rows (He Ying's, Liu Fang's).
- Untagged register persons: in 14 entries of the slice, `c` or `n` names a register person by the exact characters of the register row, but the entry lacks the tag (19 tags in all). The rows are `chong-pong-gyu` (5 entries), `suzuki-kazuo` (4), `nosaka` (3), `shukuya-eiichi` (3), `anzai-kuji`, `miyazaki-seimin`, `burhan-shahidi`, `nan-hanchen` (1 each). These Checks ask for a Latin form, so the audit did not add tags. A tagging pass can add them under C12.
- Three entries of Oct. 1963 write "Names: Nakajima Kenzō", a Japanese reading that no cited source gives (C13). They are outside this slice.
