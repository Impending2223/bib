# Audit: inbox/2026-12-17-names-checks-2.yaml (names Check notes, data rows 197-392)

Claude (Opus), Dec. 17, 2026. The patch and its left-list, `inbox/2026-12-17-names-checks-2-left.tsv`, for data rows 197-392 of `notes/names/check-notes-names.tsv`. Read first: `rules/content.md` whole, `notes/guide/names.md`, `notes/guide/entries.md` "Characters", `notes/guide/reading-a-copy.md`.

## Ops checked

The first pass wrote no ops: 0 ops to check. So there are no faults of the kinds the brief names (a reading guessed, a Check dropped while unsettled, a name tag on the wrong person, text lost): 0 of each.

The left-list holds all 196 rows, and its ids match rows 197-392 of the list one for one.

## The sample of left rows

40 rows were sampled, one in five: rows 1, 6, 11 and so on to 196 of the slice (data rows 197, 202 ... 392). Each was checked against the entry (`./bib show`), `sources/people.yaml`, `sources/name-table.tsv`, a search of the calendar for the characters and the Latin forms, and, where a record could decide it, the page itself.

Could have been settled, at least in part: 1 row.
- `cal.1960-11-08.china-leadership-3` (row 131). The Check asked about the name, and noted that the Zhou Enlai book prints 贵意. *Renmin ribao*, Nov. 9, 1960, 1, is online at cn.govopendata.com. Its Xinhua item of Nov. 8 has Zhou receive the former Prime Minister 黄意 "this evening" (今晚), with Chen Yi, Zhang Xiruo, Ji Pengfei and the Cambodian ambassador present, and the dinner after. That is a third record, and it agrees with the Chen Yi nianpu's 黄意. The audit added one edit op: the paper cited first, the line expanded with those present, "Made public:" moved to the paper, and the Check narrowed to the one point still open, the name in Latin letters. It also added a tag op for Chen Yi, Zhang Xiruo and Ji Pengfei.

Rightly left: 39 rows.
- A Japanese reading with no cited authority (C13): 5 rows (高野实, 平野义太郎, 袴田里见 twice, 黑田寿男). The register keys give Japanese readings, but no line in the tree cites a source that prints them in Latin letters.
- A Latin form for a foreign name, place, paper or decoration that the source gives only in Chinese, with no other source in the tree: 13 rows. A Chinese page cannot give the Latin form. Several entries already write a Latin form in `c` that no cited page prints (Hanzelka and Zikmund, the *Hindustan Standard*, the *Free Press Journal*, Henri Kasongo, the Order of Brilliant Jade). The Checks rightly stand.
- A difference between two editions or two sources, with no third record at hand: 11 rows. Most are Li Zhisui's English and Chinese editions. Under C27 and C29 these stay as Checks.
- The page is silent, or the point is not a name at all: 10 rows. Two of these were read again by the audit:
  - Row 61, `cal.1960.china-famine-10`: Lin Yunhui, 610 n.184, was rendered at 400 dpi. The commune's second character (油崗) is no clearer in the scan itself, so a better copy is needed.
  - Row 196, `cal.1961-04-12.china-leadership`: the Liu Shaoqi nianpu, II, 511-518 (the stay at Tianhua, day by day), was read. It does not name the brigade's Party secretary. So there is no third record to decide between Lin Yunhui's 彭秀梅 and MacFarquhar's "Peng Meixiu".

## Faults in the left-list

The reasons were given by keyword, and 12 of the 40 sampled rows carried a wrong one.
- 11 rows whose Check is not about a Latin form at all were given the "Latin form not in the register ..." reason. These are rows 16, 61, 71, 81, 86, 101, 141, 156, 176, 186 and 196.
- 1 row, row 131, was called unsettleable when it could be settled in part.
- The audit rewrote the reasons of those 12 rows in place. The other 156 rows were not reviewed, and probably carry misfit reasons at about the same rate.

The first pass also says that "the cited page is not at hand". That is not so. The *Cankao xiaoxi* and *Renmin ribao* pages are online (`notes/guide/reading-a-copy.md`, section 7), and the books are on the Drive (section 0). For the Latin-form rows the conclusion stands anyway, because the pages are in Chinese.

## Left for the session

- `cal.1960-06-06.china-leadership`: `c` writes "Henri Kasongo", which a Check says was taken from the chronology's Chinese transliteration. Under `notes/guide/entries.md` "Characters", an unidentified foreign name stands as the source gives it, in quoted pinyin with its characters. The entry was not changed here.
- `cal.1961-04-12.china-leadership-3`: its claim map cites the Liu Shaoqi nianpu, II, 511, for the part where Peng Xiumei briefs Liu. That page does not name her. Only Lin Yunhui, 672, does.
- `cal.1961-02-04.china-twelve-articles` (row 186): the bulletin's author, as the Liu Shaoqi nianpu, II, 504 n.2, gives it, could go into the line by add-words once that note is read again.
- `cal.1960-11-08.china-leadership-3`: the Cambodian visitor 黄意 is still unnamed in `c`. He needs a Latin form from a source before he gets a register row and a tag.
- `./bib patch-check` first failed on another agent's file, `inbox/witnesses/2026-12-17-small-online-checks.yaml`, which was not valid YAML at line 137. A minute later the file had been mended and the check passed. The audit did not touch that file.

The mended patch: `./bib patch-check inbox/2026-12-17-names-checks-2.yaml` gives 0 errors and 0 warnings.
