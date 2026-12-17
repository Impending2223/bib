# Audit: inbox/2026-12-17-names-checks-4.yaml (names Check notes, data rows 589-784)

Claude (Opus), Dec. 17, 2026. The patch and its left-list, `inbox/2026-12-17-names-checks-4-left.tsv`, for data rows 589-784 of `notes/names/check-notes-names.tsv` (file lines 590-785). Read first: `rules/content.md` whole, `notes/guide/names.md`, `notes/guide/entries.md` "Characters", `tools/bib/cjk.py` STYLE, and the audits of slices 1-3.

## Ops checked

The first pass wrote 10 ops: 8 edits and 2 tag ops. All 10 were checked against the entry as it stands (`./bib show`; every base was still current), `sources/people.yaml`, `sources/name-table.tsv`, FRUS's lists of persons (`sources/frus-names`), and every line in the calendar that gives the same characters or names the same person. No cited page was opened: each Check records what its page prints, and no op needed more.

What bears the fixes out:
- `cal.1963-05-11.china-leadership`: each of the eight characters strings is in the names table under the person the entry tags (黎笋 under Lê Duẩn in 27 entries, 黄文欢 under Hoàng Văn Hoan in 26, and so on). The Vietnamese forms are the tree's for these men. Borne out.
- `cal.1963-06-29.china-leadership-2`: Khamking Souvanlasy is written in Latin letters in the UN records of 1960 (`cal.1960-09-22.united-nations-4` and others) and named by the same office in `cal.1963-01-31.china` and `cal.1963-03-05.china-leadership-7`. Borne out.
- `cal.1963-09-08.china-foreign-4`: the *Peking Review* (no. 36, 5), a source in Latin letters, names Tôn Quang Phiệt as head of the same delegation (`cal.1963-09-02.china-foreign-2`). Borne out.
- `cal.1963-07-05.china-leadership-2`: the register holds Dumitru Gheorghiu, and four entries of 1961-62 name him Romania's ambassador. Borne out by office, the standard `entries.md` "Characters" sets.
- `cal.1963-07-10.china-leadership-2`: the register holds Thakin Ba Thein Tin, and `cal.1963-08-27.china-leadership` names him by the same office, vice-chairman of the Burmese party's Central Committee. Borne out by office.
- Yang Yunyu 杨蕴玉, Huang Zhensheng 黄振声, Zeng Yongquan 曾涌泉: Chinese names, their Pinyin read from the characters the Checks record (C13). Zeng Yongquan has a register row with these characters.

Faults by kind:
- A reading guessed: 0.
- A Check dropped while unsettled: 1, in part (`cal.1963-07-19.china`). The Check also recorded that the book names only one of the three correspondents. Mended: "Check: the other two correspondents; the book names only Huang Zhensheng."
- A name tag on the wrong person: 0.
- A person named without a name tag or register row (C12): 2 (Yang Yunyu, Huang Zhensheng). Mended: tag ops `name:yang-yunyu` and `name:huang-zhensheng`, and a register row for each in `sources/people.yaml` (C12: whoever tags the person adds the row).
- Characters written into "Names:" in the data: 5 ops (Yang Yunyu, Huang Zhensheng, Zeng Yongquan, Thakin Ba Thein Tin, Dumitru Gheorghiu). The build gives a "Names:" person's characters itself (cjk.py STYLE 3). Mended: "Names:" is bare. The three Chinese names' characters now follow the name in `c`, where readers record them; the build drops them from the shown line.
- A Chinese person written in characters alone in `c` (C13): 1 (`cal.1963-07-19.china`, "one of them 黄振声"). Mended: "one of them Huang Zhensheng 黄振声".
- Text lost: 2. The book's characters went with the Check in `cal.1963-07-10.china-leadership-2` (德钦巴登顶) and `cal.1963-07-05.china-leadership-2` (杜·乔治乌). Mended: each now stands in its cite's parenthetical. The Ba Thein Tin note also says what identifies him, with the entry that does.
- Ops struck: 0.

With the new register rows, `./bib check` named five more entries that write Huang Zhensheng 黄振声 or William Gopallawa in `c` without the tag [name-untagged]: `cal.1963-07-22.china-leadership-5`, `cal.1963-07-24.china-leadership-4` and `cal.1963-07-27.china-leadership-8` (the same Xinhua correspondent sent home from Prague, which bears out the patch's reading), and `cal.1964-03-01.china-leadership-8`; `cal.1964-02-28.china-leadership-5` writes "Governor-General Gopallawa". The audit added a `names` op for each: the name in "Names:" and the tag.

The patch now has 19 ops: the 8 edits, mended, 1 new edit (below), the 2 tag ops, 3 new tag ops and 5 `names` ops. `./bib patch-check` gives 0 errors and 5 warnings, each saying that an edit sets only `n`. An edit is the right op, because each one removes a Check. Its `by:` line adds "audited by Claude (Opus)".

## The left-list

The first pass's left-list was wrong as a whole. Its 222 ids are none of the 196 rows of this slice. None of them is in `notes/names/check-notes-names.tsv` at all (for example `cal.1967-11.robert-kennedy`, `cal.1961-01-18.soviet-union-8`). The 188 rows the patch does not settle were missing from it. Every row carried the same reason.

The audit rebuilt the left-list from the slice: 188 rows, one a data row (three ids have two rows each), each naming its data row. The 38 sampled rows give their own reason. The other 150 say that they were not reviewed row by row.

## The sample of left rows

38 rows were sampled, one in five: rows 1, 6, 11 and so on to 186 of the rebuilt list. Each was checked against the entry, the register, the names table, FRUS's lists of persons, and a search of the calendar for the characters and the Latin forms.

Could have been settled: 1 row.
- `cal.1963-09-30.china-foreign-14` (data row 772). 威廉·高伯拉瓦, Governor-General of Ceylon, is William Gopallawa by his office: `cal.1964-02-26.china-leadership-2` names the Governor-General so, with the same characters, and `cal.1964-03-01.china-leadership-8` writes the same form. This is the standard the first pass used for Gheorghiu and Ba Thein Tin. The audit added an edit (the name in `c`, a sentence saying what identifies him, "Names:", the Check dropped and the Check on the day kept), a tag op, and a register row `william-gopallawa`.

Rightly left: 37 rows.
- A Japanese or Korean reading with no cited authority (C13): 11 rows (铃木一雄, 郑凤珪 twice, 金国标, 野坂参三 and others, 韩秀东, 竹中恒三郎 twice, 宿谷荣一 twice, 带川润一郎 and 薄井正俊).
- A foreign name the source gives only in Chinese, with no source in Latin letters and no entry naming the same person by office: 17 rows. Among them: Hans Keller (the tree's other Hans Keller, of 1960, heads a department at Bern, not the embassy), "Sha'a" (the tree has no Manubhai Shah), Yemen's "Hasang Amuli" (FRUS lists Hassan al-Amri only as Prime Minister from 1964), the Brazilian general (another entry's Check on Gonzaga Leite is open), a Vietnamese consul, and the Vietnam delegation of Sept. 10 (nothing ties its 范鸿 to the Phạm Hồng of that name by office).
- A point that needs the page or another record: 6 rows (the book's unsure characters for a place and a name, who 柯生 was, Williams's given name, a paper's, a monthly's and a Korean place's names).
- The Check is not about a name (who and when, two editions, a pairing by the paper's order): 3 rows.

## For the session

- Three rows go into `sources/people.yaml` with this audit: `yang-yunyu`, `huang-zhensheng`, `william-gopallawa`. The patch's tags need them. They are in the tree now, uncommitted.
- The Latin forms that identify Gheorghiu, Ba Thein Tin and Gopallawa rest on other entries that read Chinese books. The guide accepts the same person named by the same office elsewhere in the tree. A source in Latin letters would make them firmer. The audit of slice 1 left rows of this kind (Suska, Wandel). The two audits apply the rule differently.
- `cal.1963-04-30.china-leadership-4` names Hans Keller, who has a register row (`hans-keller`), but has no tag and leaves him out of "Names:".
- `cal.1963-08-06.china-leadership-4` writes "Moris Masu" unquoted, although no source gives that Latin form (entries.md, "Characters").
- `cal.1963-09-10.china-leadership-2`: the line writes Phạm Hồng 范鸿, but the Check still asks for the Latin form of "Fan Hong" 范鸿.
- The first pass's report says the left file holds 222 rows after 8 repeats were taken out. Neither figure fits the slice.
- `./bib check` ends with 88 errors and 4695 warnings, none from this audit: five register keys others added to `sources/people.yaml` (david-langue, cronk-edwin-m, riese-otto, kraft-waldemar, oberlander-theodor) and the witness files `inbox/witnesses/2026-12-17-small-online-checks.yaml` and `inbox/witnesses/2026-12-17-ckxx-1960-01-18.yaml`, among others. The only warnings that touch this patch's persons are the [name-untagged] ones the patch answers.
