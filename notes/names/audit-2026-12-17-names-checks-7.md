# Audit of names-checks-7 (Dec. 17, 2026)

The patch `inbox/2026-12-17-names-checks-7.yaml` settles Check notes on names for data rows 1177-1372 of `notes/names/check-notes-names.tsv`. Its left-list is `inbox/2026-12-17-names-checks-7-left.tsv`. Audited by Claude (Opus).

## What was checked

- All 4 ops. For each one I read the entry as it stands, the tree entries the new note cites, `sources/people.yaml`, `sources/name-table.tsv`, and the cited page on the image of the Drive copy: *Zhonghua renmin gongheguo waijiao dashiji*, II (2001), 366, 374, 375 (printed page = PDF page − 9); *Zhou Enlai waijiao huodong dashiji*, 431 (printed = PDF − 13); *Chen Yi nianpu*, 1070, 1071, 1090 (printed = PDF − 13); *Deng Xiaoping nianpu*, III, 1835 (printed = PDF + 1328). The copies were deleted after reading.
- Coverage. The 4 ops and the 192 left rows cover all 196 data rows. Six ids have two rows in the list.
- A sample of the left rows: every fifth row (left rows 1, 6, 11 ... 191), 39 rows in all.
- `./bib patch-check` on the mended patch gives 0 errors and 6 warnings. Each warning only says that an edit sets just `n`, or `n` and `tags`. An edit is the right op here, because each one removes a Check.

## The ops

- `cal.1964-10-05.china`: borne out. Page 366 prints 中共中央政治局候补委员、国务院副总理乌兰夫, the offices the line gives. The register holds Ulanhu, and other entries give him these characters (`cal.1960-03-31.china-leadership-5`). One wording fault, now mended: the note said the register holds him "under that form", but the register's row has no characters. The sentence now says what the register and the other entries give.
- `cal.1964-12-27.china-leadership-2`: borne out. Page 431 prints 越南副外长阮基石. `cal.1962-06-29.china-leadership-11` gives 阮基石 for Nguyễn Cơ Thạch, Vice-Minister of Foreign Affairs, the same office. One wording fault, now mended: the note leaned on the names table, which is made from the tree. It now cites the entry that gives the characters and the office.
- `cal.1964-12-05.china`: the name is borne out. Page 375 prints 致函肯尼亚总统乔莫·肯雅塔. But 致函 means to send a letter, and the line says Liu and Zhou cable him. The note had repeated "the cable". It now reads "to whom it is addressed", and a new Check asks about the letter. The line itself is not changed.
- `cal.1965-03-18.china`: borne out. Page 1090 prints 复电柬埔寨外交大臣坤·维克. The register holds Koun Wick, and `cal.1964-12-31.china-leadership-10` has Chen Yi congratulating him on taking office as Foreign Minister. One fault, now mended: the note named him as the minister, but the entry had no `name:koun-wick` tag and "Names:" left him out (C12, C19). The edit now adds both.

## Faults by kind

- A reading guessed: 0.
- A Check dropped while unsettled: 0.
- A name tag on the wrong person: 0.
- A name tag missing for the person the note names: 1 (`cal.1965-03-18.china`). Mended.
- Text lost: 0. Every new note keeps the old note's words and characters.
- A note that misstates its evidence: 3 (Ulanhu, Nguyễn Cơ Thạch, Kenyatta). All mended.
- Ops struck: 0.

## The left rows (sample of 39)

- 2 rows could have been settled, and the patch now settles them:
  - `cal.1964-11-07.china-leadership-13`: III, 1835 prints 美国黑人领袖罗伯特·威廉和夫人. `cal.1963-09-28.black-nationalism` gives Robert F. Williams 罗伯特·威廉 and his wife, and `cal.1964-09-30.china-center` has him in Peking. He is in the register. The edit tags him, adds him to "Names:" and drops the Check.
  - `cal.1964-11-27.china`: the Army Commander is Ahmad Yani. The register holds him, and `cal.1963-04-28.china-leadership` gives him as Minister and Army Commander. The Check also misread the page: page 374 prints 陆军司令亚尼, not 雅尼, and *Chen Yi nianpu*, 1070-1071, does not name him. The edit says so, tags him, adds him to "Names:" and drops the Check.
- 2 rows could have been settled in part. They are left for the session:
  - `cal.1964-10-30.china-foreign`: FRUS's lists hold "Shahi, Agha", a Pakistani diplomat, which fits "Ajia Xiaxi" 阿加·夏希 of Pakistan's foreign ministry. "Chatali" 查塔里 stays open. I did not tag him because he has no row in the register.
  - `cal.1965-07-19.china`: the Chinese ambassador's name 姚念作 is Yao Nianzuo by the Pinyin rule (C13), and the line already writes it. The Mauritanian name stays open.
- 35 rows were rightly left. These include all the Japanese names (no cited authority, C13), the foreign names with no Latin-letter source at hand, and the Checks that are not about names (a day, a place, a printing, "Made public").
- The left-list gives a wrong ground for many rows: "the cited page is not read here" or "the cited work … is not at hand". The works are on the Drive (`notes/guide/reading-a-copy.md`, section 0), and I read four of them for this audit. For the name rows sampled, reading the page would not give a Latin form, so the outcome stands. The non-name rows are outside a names job, but they are open because nobody has read them, not because the work is not at hand.
- Two rows in the left-list are now settled by the patch: `cal.1964-11-07.china-leadership-13` and `cal.1964-11-27.china`. The left-list file has not been changed.

## Seen in passing, not changed

- `cal.1966-05-01.china-leadership-5`: the line writes "Louis Béavogui", but neither Chinese form, 贝昂费 or 贝昂赞, reads as Béavogui. The open Check covers the name, but it should also say that the Latin form in the line is in doubt.
- `cal.1964-12-24.china-leadership-2` and `cal.1965-08-29.china-leadership-3`: the lines already write Raúl Maldonado and Pierre Pasquini. Those forms come from Chinese sources only, so the Checks rightly stand.
- `sources/name-table.tsv` files 彼得·肯雅塔 (Peter Kenyatta, the son, `cal.1964-10-02.china-leadership-11`) under `kenyatta-jomo`. This is because the entry's only name tag is the father's.
- `cal.1964-12-27.china-leadership-2` names Kim Yŏng-nam (page 431: 朝鲜副外相金永南) but has no tag for him and leaves him out of "Names:".
