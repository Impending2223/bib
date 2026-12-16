# Audit: *Cankao xiaoxi*, Jan. 15, 1960

Audited by Claude (Opus), Dec. 10, 2026, on the brief `notes/briefs/ckxx-audit-19600115.md`. The patch is `inbox/2026-12-10-ckxx-19600115.yaml`; the reader's note is `notes/nyt/read-ckxx-19600115.md`; the dating rows are `notes/nyt/dating-2026-12-10-ckxx-19600115.tsv`.

## What was read

All four pages of the issue, from the online copy (cn.govopendata.com, pages 1 to 4), every item, against the reader's note and patch. The page holds 43 items: 10 on page 1, 11 on page 2, 8 on page 3, 14 on page 4. The reader's count is the same.

For the Jan. 13 news conference, the Public Papers' text at the American Presidency Project ("The President's News Conference," Jan. 13, 1960). The full Public Papers volume for 1960 on govinfo is too large to fetch in one piece, and the single-document address failed; the APP text is the same record, and the tree's cite to the volume's page was kept.

For each new entry, the tree's entries of the same day and thread, by `./bib find` and `./bib show`, and the ledger for Jan. 1 to Apr. 30, 1960.

## Fit to merge

Yes. `./bib patch-check` gives 0 errors and 118 warnings. The warnings are the same-day flags ruled on below. The patch now holds 73 new entries and 15 other operations.

## Mends to the reader's entries

The news conference of Jan. 13. The parent is now `cal.1960-01-13.press-and-broadcasting`, after the tree's form for a news conference (`cal.1960-02-17.press-and-broadcasting`): the Executive Office Building, 10:33 to 11:02 a.m., 253 present, from the Public Papers' editors' note. The reader's `cal.1960-01-13.program` is gone and its claim released. Each part now cites the Public Papers first and states the answer in the record's words; the paper's back-translations had gone wrong in places (the B-70 answer, the Rockefeller release hour). The parts follow one another in the Public Papers' order: the Pacific test, Rockefeller, Nixon, Aswan, civil rights, Khrushchev, the B-70, gas and germ weapons.

The Nixon question is its own part now (`cal.1960-01-13.elections-1960-nixon`): it is a separate question and answer from the one on Rockefeller. The Rockefeller part lost the Nixon tag and its Check, which the record settles.

The tree's `cal.1960-01-13.voting-rights` is an answer at this conference, by the Public Papers. An `edit` (base 0ebb60c9) makes it a part of the new parent, and a `follows` puts it after the Aswan answer.

Subandrio at Bandung, Jan. 12. The commander's name is given in the paper's characters with the quoted reading, "Kesaxi," and a Check for the Latin form (perhaps Kosasih), as ruling 77 asks. Subandrio's answer is fuller now and keeps to the paper: his tour is not to oversee; the economy and education, not trade; the closing words on humanity and friendship. His stop at Cianjur is its own entry (`cal.1960-01-12.indonesia-12`), with a new place key for Cianjur; the reader had folded it into the afternoon interview. The place names are in their modern spelling: Cianjur, Sukabumi, Bogor.

The Bombay affair. The External Affairs spokesman's statement now names Dutt, Pan Zili, Nehru and Zhang Qianyu, with tags. Two acts it reports are their own entries: the Consul-General's account to the Bombay police on Jan. 4 (`cal.1960-01-04.china-foreign-8`) and Zhang Qianyu's first call on the police on Jan. 12 (`cal.1960-01-12.china-foreign-8`). The Indian papers' entries lost their `follows`, which the page does not ground.

Brucker at Seoul. Split in two: his arrival and the talk of his recall (keeps the id), and his remarks to reporters (`cal.1960-01-13.korea-2`).

Malaya. Split in three: Abdul Rahman's letter (keeps the id); officials' word that only the Philippines and Thailand have answered, both accepting (`cal.1960-01-11.malaya-2`); the Malayan and Philippine officials' draft treaty (`cal.1960-01-11.malaya-3`).

The Pope trial. The question in the House that drew Nasution's letter is its own entry (`cal.1960-01-12.indonesia-13`), and Nasution's denial follows it. Both are "By Jan. 12" with a Check on the day. The Air Force officers' entry lost its `follows`.

Yu Pin. "Nanjing," not "Nanking" (R19a). The fund's tally (the Holy See's $100,000, Cushing's promise, the budget) is its own entry (`cal.1960-01-09.china-foreign-13`), tagged for Cushing; the Check on his name is gone.

George Yeh. His Jan. 4 attendance at Tubman's inauguration was a second entry for an event the tree holds (`cal.1960-01-04.africa`). It is now an `add-words` on the tree's entry, with a `names` op and `also: china-foreign`; the reader's `cal.1960-01-04.china-foreign-7` is gone and its claim released. His planned return to Washington is its own entry (`cal.1960-01-18.china-foreign`), with Checks that he went and on the day. *The Scotsman*'s column gives no place, so that entry has none.

The thirteen-nation meeting at Paris. The twenty-nation meeting set for Apr. 19 is its own entry (`cal.1960-04-19.european-community`), with a Check that it met. The tree's entry on the twenty governments' approval of Jan. 14 now follows the thirteen's close at 2 a.m.

France. A new entry for the meeting of de Gaulle, Debré and Pinay on Jan. 12 (`cal.1960-01-12.europe-and-the-alliance-france-2`); *L'Humanité*'s comment follows it. Pinay's words to reporters (`-4`) are now his own words, not the paper's summary. The Élysée communiqué entry (`-5`) follows the tree's entry, not `-4`.

The tree's `cal.1960-01-13.europe-and-the-alliance-france`. The reader's `primary` stays. The `check` is trimmed to the one disagreement: the communiqué says de Gaulle "relieved" Pinay at the Prime Minister's request; the line says "resigns." An `add-words` gives the paper's "He announces it after seeing de Gaulle," and a `names` op tags Baumgartner. The time stays unset: the line's first act has none.

The tree's `cal.1960-01-05.south-asia`. An `add-words` gives what Dutt told Pan Zili of the Bombay incident and what he was told, from the spokesman, and a `names` op tags Dutt, who was named in the line without a tag.

The tree's `cal.1960-01-12.china-foreign-5`. An `add-words` gives the *Indian Express*'s report that the Consul-General took no question on the statement and that the Chinese filmed the conference.

Names in characters only. Ruling 77 applied where the reader had guessed a Latin form: "Wudabala," "Muhanmode Dibali," "Taheer Tayibu," "Supulaputuo," "Weierduoyue," "Jinye Zongci," "Zhanmusen," "Luobosun," "Munadi" each stand in quotes after the characters, with a Check for the Latin form. "Huang Shaogu" is Huang Shao-ku, the Republic of China's form (R19a), and is tagged.

Papers named in characters only. *Paris Today* 今日巴黎报, *News* 消息报, *Les Échos* 回声报, each with a Check; the reader's "*Paris-Jour*?" and "*Akhbar*" are gone.

Smaller mends. The World Bank mission to India is dated "Feb." with a Check on the month (the report says February or March). Two double periods after "p.m." and "a.m." are gone. The Lagos walk lost its color (the suit, the handkerchief, "worst slums") and its `follows`. The Navy League entry gives the body as the page calls it. Semarang and Cirebon entries point back to the tree's entries of Jan. 8. North Sumatra's official is "By Jan. 11," with a Check on the day. The Syria entry lost the Check on Bizri and Mahdawi, whose forms the tree already has; Daud Asena keeps its Check, since the characters differ from the tree's.

## People rows

Two rows appended to `sources/people.yaml`: Zhang Qianyu 张谦豫 and Zhang Jiping 张吉平 (ruling 172). Huang Shao-ku's key already exists from the FRUS lists.

A mistake to report. While removing a third row of mine that duplicated that key, a command deleted the file's last line instead of my row. Other agents were appending rows at the same moment, so the line deleted was probably another agent's. My row was then removed by an exact match. No tag in the tree, in the merged patches or in the held patches has lost its person. Tags in three open patches have no row now: `inbox/2026-12-10-cuhk-waiting-other-12.yaml` (28 keys), `inbox/2026-12-10-frus-1961-01-1.yaml` (alankus, bernard-salumu, bradley-gene-e, jason-sendwe, tunckanat) and `inbox/2026-12-10-small-readings-y18.yaml`. Most of these look like rows not yet written, but one of them may be the lost row. Each reader's `patch-check` will show it as an error before the merge.

## Rulings on the reader's choices

Items about acts before 1960 (ruling 121). The reader held out the *Newsweek* report of Dec. 14, the South Korean Democratic Party's manifesto of Dec. 30, the Iraqi communes of Sept. 27, Hu Shih's words of Dec. 8 and 11, Liu Xianyun's of Dec. 9, and the Adenauer and de Gaulle letters to Lo Chia-lun. Each act is of 1959. No entry of the span recounts any of them, so no line names them. Held.

The Adenauer letter "Dec. 12." Not a slip for Jan. 12. The dispatch says Lo went to the PEN congress in Germany "this July," which was July 1959; the dispatch is of Dec. 12, 1959. Held out under ruling 121. Lo Chia-lun is of the Republic of China and takes that form if named.

The item on Chinese dress. Held out under R18: a private person's remark on clothes, which left no trace on any political or policy history. Shown here so the owner can overrule it.

The two acts planned for February (the World Bank mission to India; Sukselainen's visit to India, `cal.1960-02.south-asia-3`). Held as entries, in the tree's form for planned acts.

The news conference as parent and parts (ruling 114). Held, with the mends above.

Subandrio's sitting at Bandung. Held as parent and parts, with the mends above.

The Check on the Pinay entry. Held, trimmed as above.

The same-day flags. All the flagged pairs are distinct events: different acts, different speakers or different hours. One true duplicate: the reader's Yeh-at-Monrovia entry, now folded into the tree's entry as above. `cal.1960-01-12.indonesia-4` is the parent of the Bandung sitting and duplicates no tree entry. At the merge, each flag is settled with `./bib resolve ID --take keep`. No other open patch overlaps: the Jan. 16 reader's entries for the same days are other events.

## Items that wait for a Sonnet reader

The Public Papers' text of the Jan. 13 conference holds ten more answers this patch does not cover: Truman and the Democrats at the summit; the December trip and Nehru; steel and Nixon; Gen. Taylor's book; defense and Polaris (Mrs. McClendon); the Cuba protest; the Republican contest (Drummond); Eden's memoirs; the surplus; the Nazi records at Berlin. Each waits for a Sonnet reader of the Public Papers.

Gen. White's remarks at the National Press Club on Jan. 11 on the B-70, which the conference question recounts, wait for a Sonnet reader of a record of that day.

Representative Kastenmeier's suggestion on gas and germ weapons, and the Army men's view, which the question recounts, wait for a Sonnet reader of a record of their own days.

The "regrettable incident" at Damascus University the week before Jan. 7, which the Syrian paper recounts, waits for a Sonnet reader of a record that dates it.

## Defaults taken (for the owner to pass on)

People named only in characters who are not of the People's Republic are left without a tag until their Latin names are found; a tag would make a person entry from a guess.

A paper named only in characters takes an English rendering of its name in italics, with a Check, as earlier audits did (*Paris Today*, *News*).

## Checks not run

The day-order tool (`tools/times/day_order.py`) works on the tree, not on a patch, so it was not run; the `follows` chains here are set from the record.
