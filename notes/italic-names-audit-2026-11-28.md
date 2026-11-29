# Audit of the italic-names patch, Nov. 28, 2026

Patch audited: `inbox/2026-11-28-italic-names.yaml` (the reader's 160 `edit` ops), with the reader's note `notes/italic-names-2026-11-28.md`. The patch now holds 163 edits and 1 `check` op. `./bib patch-check` reports 0 errors, 0 warnings. Not merged, built or committed. Nothing in `lists/` or `sources/` was touched.

## What I checked

- Every one of the 160 edits against the entry as it stands in the tree. I compared each new line with the old one by script. In 149 edits the only change is the italic marks around a name turned to quotation marks (or, for a later bare mention, taken away); the words, the characters and the cut marks are the same. In the other 11 (the reader's part (b)) the only change is a Pinyin name put before characters already in the line, and in `cal.1962-12-12.china-leadership` the parenthesis of four names turned into a list. No number, date or tagged name changes, so `kind: reword` is right for all of them.
- Every changed phrase read in its line: each is a person (an ambassador, a chargé, a delegation's leader, an artist, a wife), none a title. The Pinyin of the part (b) names is the plain reading of the characters, with no character read two ways.
- The bases: all 160 matched the tree as it stands after the change of the nations' tags to their 1974 codes (ruling 67); none needed refreshing. The three new edits take the revs `./bib show` printed today.
- The 683 italic phrases the reader kept (those followed by characters with no name dot and no book-title brackets; my script finds exactly 683). I listed all 179 distinct phrases and read each in its lines; then I drew a random sample of 60 (Python `random.seed(7741)`) and read each in its line. The sample found one name the reader missed (Shijiejina); the full list found three more (Bashijiluo twice, and Shijiping). The rest of the sample, 59 phrases, are titles: papers, journals, internal bulletins, films, operas, books. The ships (*Jiangping*, *Kunlun*, *Guanghua*, *Yuejin*, *Youyi*) are names of ships, neither persons nor places, and stay in italics.

## What I changed

- `cal.1963-07-19.china-leadership-4`: Xie Deming 谢德明 to "Xie Deming" 谢德明. The page gives him only as the man Andropov sent to tell the delegation of the banquet, and the entry's note already calls him "the Soviet official" and asks for his name in Latin letters. A Soviet man with a Chinese-style name takes the quoted reading, as a Japanese name in characters does; plain roman would give the reading as his own name.
- `cal.1965-06-01.china-leadership-11`: Xiao Yucan 萧玉灿 to "Xiao Yucan" 萧玉灿, and a `check` op adding "Check: the vice-chairman's name in Latin letters (the nianpu: 萧玉灿, IV, 421)." The page names him only as vice-chairman of Indonesia's Supreme Advisory Council. A person outside the People's Republic is not written in Pinyin as his own name (R19a), and the page gives no Latin form; the Peng Zhen book-check already lists the name as unsettled. Default taken: the quoted reading, as ruling 77 gives for a reading that is not the person's own spelling.
- `cal.1960-11-15.china-leadership-11`: the reader's edit also takes the deputy head *Shijiping* 史吉平 to "Shijiping" 史吉平; the reader had changed his chief, "Hailuotong", in the same line and left him.

## What I added

- `cal.1960-08-23.china-leadership-6`: *Bashijiluo* 巴什基洛, the Romanian chargé d'affaires, to "Bashijiluo" 巴什基洛.
- `cal.1961-08-23.china-leadership-11`: the same man, to "Bashijiluo" 巴什基洛.
- `cal.1960-10-11.china-leadership-5`: *Shijiejina* 石杰基纳, counsellor of the Czechoslovak embassy, to "Shijiejina" 石杰基纳 (found in the sample).

## The reader's three open calls and the four Japanese names

- Xie Deming and Xiao Yucan: changed, as above.
- Pitianlai 披天来 (`cal.1967-08-05.china-leadership-8`): the page (Chen Yi nianpu, 1193) gives only "second vice-chairman of the Cambodia–China Friendship Association". The quoted reading holds whether the name is a Khmer name transliterated or a Chinese name of a Cambodian; kept.
- The four Japanese Central Committee members of `cal.1962-12-12.china-leadership`: Yang Shangkun's diary, II, 232 and its note 1, gives the four names in characters only (平苇信行, 深谷进, 西馆仁, 冈本博之; I checked 苇 on a crop of the page) and no readings; the Deng Xiaoping nianpu, III, 1736–37, and the Peng Zhen nianpu, IV, 231, name only Ii Yashirō. The tree has none of the four. So the Mandarin readings in quotation marks stand, as the guide gives for a Japanese name no source or the tree reads.
- Lai Chun 赖春 (`cal.1965-05-27.china-leadership-9`), which also looks like a Chinese name of a person outside the People's Republic: the page (Chen Yi nianpu, 1099) gives only that he led the North Kalimantan delegation. The reader's quoted reading stands.

## Pages read

- Yang Shangkun riji, vol. 下 (Drive copy of the 2017 edition): II, 61 (Aug. 21–23, 1961: 小二, and the ship 江平), II, 232 (Dec. 12, 1962, with note 1), II, 299 (July 19, 1963); and the OCR of II, 285–307 searched for any other mention of 谢德明 (none).
- Peng Zhen nianpu, IV, 231 (Dec. 12, 1962) and 421 (June 1, 1965).
- Deng Xiaoping nianpu, III, 1736–37 (Dec. 12, 1962).
- Chen Yi nianpu, 1099 (May 27, 1965) and 1193–94 (July 10 to Aug. 5, 1967, which also bear out Yu Minsheng 于民生 as Xinhua's Rangoon correspondent).

Each copy was fetched into a directory of my own, read as page images, and deleted.

## For the owner

One default taken, under ruling 77 and R19a: an Indonesian (or other non-PRC) person whom a Chinese source names only in characters of a Chinese name, with no Latin form on the page, takes the quoted Pinyin reading and a Check for his name in Latin letters, not plain roman. To overrule: plain roman for such names.
