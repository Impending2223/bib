# Small readings, parts Y and Y2: the audit

Auditor: Claude (Opus), Dec. 10, 2026. Patches `inbox/2026-12-09-small-readings-y.yaml` and `inbox/2026-12-09-small-readings-y2.yaml`, corrected in place. Both pass `./bib patch-check` with 0 errors (y2's 26 warnings are the usual "one event?" and "a duplicate of" flags for new Laos entries on busy days; each new entry is a separate act). The readers' notes: `notes/leftovers/small-readings-y.md`, `small-readings-y2.md`.

## What I read again

- Sei Young Rhee's thesis (University of Missouri, 1973), the MOspace PDF. The printed page is the PDF page less 17. I read printed 345, 346, 348, 363 and 398 in the text layer and checked the roster lines against the page; I read 403, 404 and 405 (Appendix D) as page images, with the handwritten characters enlarged.
- Tuomioja's letter to Hammarskjöld of Jan. 8, 1960 and its covering letter (the Royal Library's PDF), file pp. 3, 4, 5 and 12, as page images.
- The web pages: the Japanese Wikipedia on the JCP's Eighth Congress and on 岡本博之; the English Wikipedia on the Dahanayake cabinet and on C. A. S. Marikar; the Kanshudo name dictionary on 西館 and 西舘.

## The Japanese readings (`cal.1962-12-12.china-leadership`)

No reading in the line was guessed. Each rests on a page the reader read and I read again:

- Fukatani Susumu: the thesis, 405 (深谷進, a Central Committee member elected in 1961). Holds.
- Nishiyakata Hitoshi: the thesis, 404 (Central Committee, 1961). The reading is the thesis's alone. The handwriting is 西館仁, not 西舘仁 as the reader had it; I corrected the parenthetical. The reader's note that "Nishidate is the usual reading elsewhere" rested on no source; I read the Kanshudo name dictionary, which gives Nishidate as the common reading of both 西館 and 西舘 and has no Nishiyakata. The Check now cites it.
- Hirai Nobuyuki: the thesis, 404 (平葦信行, Central Committee, 1961). The text has Hiraashi at 345 and also at 346, which the reader did not note. Check kept, with both pages.
- Okamoto Hiroyuki: not in the thesis. The thesis has Hironobu at 346 and 348, and Hiroshige at 363, 398 and 403. The reader's pages for Hironobu ("345, 363") were wrong: 345 does not name him and 363 has Hiroshige. Corrected. Hiroyuki is from the Japanese Wikipedia (おかもと ひろゆき, 1909–2002, economist, head of the JCP's central party school). The thesis's man is 61 in 1970 and an economist from Tohoku University (398); the Wikipedia man was born in 1909 and is listed among people from Tohoku University. That ties the two. The reading rested on Wikipedia, but the note did not cite it as a source; I added the link as a cite for the reading.
- Ii Yashirō: already in the tree; the thesis (345, 403) agrees.

The note's Check now names each disagreement and the page. Part Y's Check on this entry (the Eighth Congress page lists only two of the five, with no readings) is true; I checked the page. But Y2's edit takes in its facts and contradicts its last clause, so I dropped part Y's op on this entry. Base 4c0e5567 is current.

## The Tuomioja letter (Y2's Laos entries)

The reader's names and dates hold against the page. I found these faults and fixed them:

- `cal.1960-01-08.laos-9`: the note credited "this afternoon" to "Tuomioja's letter to Cordier". The covering letter is Carl J. Jakhelln's, the mission's principal secretary (file p. 3). Corrected; the afternoon range rests on Jakhelln's letter. I took Tuomioja's praise of Heurtematte out of the line and left it in the parenthetical, since it is a judgment, not the act. Tuomioja's tag went with it.
- `cal.1960-01-07.laos-10`: Ambassador Smith acts in the line but was not tagged or named. Added `name:smith-horace-h` and "Smith". "CDIN" is the letter's spelling; the line now has the series' "CDNI", and the note says what the letter has.
- `cal.1960-01-08.laos-7` and `-8`: the King acts in both and was not tagged. Added `name:savang-vatthana` and "Savang Vatthana". Jakhelln's office added to laos-7 from file p. 3. Gassouin: the letter says only "the French Ambassador"; the tree has Gassouin as French Ambassador on Jan. 3 and 4, which identifies him. The note now says so.
- `cal.1960-01-04.laos`: the reader's add-words put Sounthone's decision no. 1 into Phoumi's radio announcement. These are two acts (R17), and Phoumi's note de service on the same page is a third. I replaced the add-words and the names op with two new entries, `cal.1960-01-04.laos-7` (the decision) and `-8` (the note de service), with `follows` from the note to the decision, because the note notifies it.
- `cal.1960-01-07.laos-6`: `kind: correct` in place of `reword`. A record settles the name, so the edit names that record in the note. The characters after the name came out of the line, since he is now identified; the note keeps them ("prints 冯非特"). The Xinhua cite, the source of the line, stands first again; the *Lao Presse* is cited for the name alone. The identification rests on the same office, on the same days, and is sound. Base 991d115b is current.

The reader passed over dated events on pages it read (R59, 1). I entered them:

- `cal.1960-01-08.laos-10`: at lunch, Gassouin tells Tuomioja his view of the provisional government; Tuomioja finds he does not share Smith's view (file p. 4, paras. 3 and 4). Midday range, from the record; `follows` the Gassouin audience.
- `cal.1960-01-07.laos-11`: the American Embassy lends the mission a generator, Smith arranging it (Jakhelln's letter, file p. 3). A favour granted by an officeholder, so not private (R18).
- `cal.1960-01-06.laos-10`: the King's letter of Jan. 6 to Sounthone (file p. 4).
- `cal.1960-01-04.laos-9`: By Jan. 4, Phoumi convokes the heads of administration to a meeting on Jan. 4 (file p. 5).
- `cal.1960-01-08.laos-11`: By Jan. 8, Sounthone writes the Personal Representative that the Command has taken over current business (file p. 5).
- `cal.1960-01-08.laos-12`: the *Lao Presse* of Jan. 8 prints Hammarskjöld's New Year's message to Khamphan Panya (file p. 5).
- The tree's `cal.1960-01-07.laos` takes a cite of para. 2, for the communiqué alone, and "To check:" Tuomioja's cablegram no. 21.

All new ids are claimed in the ledger under patch y2. The time fields of laos-7 (morning) and laos-9 (afternoon) are correct for Asia/Vientiane, by `band_range`.

## Ceylon (`cal.1960-01-06.south-asia`)

Both Checks hold against the English Wikipedia pages, and neither puts a guessed name in the line. I added the links and corrected two points:

- Part Y: the list has Abeywickrema in office to Mar. 20, 1960, and R. G. Senanayake as an Independent, which goes against the line's five dismissed Freedom Party ministers. Now said in the Check.
- Part Y2: the Marikar article gives Jan. 4 in its text ("with five other ministers") but Jan. 6 in its box. The reader gave only Jan. 4. Corrected. "Whose names sound like" became "who hold two of the portfolios the line gives to", which is what the list shows.

## The items settled with no change

I checked each line. The Chinese names (`china-leadership-9`, `-6`, `-3`) already carry Pinyin read by an earlier audit. The other lines (`soviet-union-9`, `testing-4`, `jewish-diaspora`, `laos-6`'s old form, `china-propaganda`, `space`, `comecon-3`) give the quoted Mandarin reading with the characters and a Check, as the house form asks. Nothing in them was guessed.

## What the merger does

1. Merge `2026-12-09-small-readings-y2` first. It holds the two edits, whose bases are current. Then merge `2026-12-09-small-readings-y`, which now has a single additive Check, needs no base, and does not touch the edited entries.
2. Resolve each "duplicate of" flag on y2's new Laos entries with `--take keep`. Each is a distinct act.
3. Combines: none to do. One pair to look at: `cal.1960-01-04.laos` (Phoumi announces the secretariat over Vientiane radio, from the *Renmin ribao*) and the new `cal.1960-01-04.laos-8` (Phoumi's written note de service). The broadcast may be a reading of the note. I have not read the *Renmin ribao* page, so I made no link and no combine. A reader of that page should settle it.

## Left, and why

- For the session (`sources/people.yaml`, which this audit may not edit): the rows the readers proposed (`hirai-nobuyuki`, `fukatani-susumu`, `nishiyakata-hitoshi`, `okamoto-hiroyuki`, `phouangpheth-phanareth`), and these besides: `jakhelln-carl-j: {name: Carl J. Jakhelln}`, `heurtematte: {name: Mr. Heurtematte}`, `bouavan-norasing: {name: Bouavan Norasing, polity: la}`, `lien-pravongviengkham: {name: Lien Pravongviengkham, polity: la}`, `samlith-ratsaphong: {name: Samlith Ratsaphong, polity: la}`. Then the session adds their `name:` tags and "Names:" entries to `cal.1962-12-12.china-leadership`, `cal.1960-01-07.laos-6`, `cal.1960-01-04.laos-7`, `cal.1960-01-08.laos-7`, `-9` and `cal.1960-01-07.laos-10`.
- For a Sonnet reader, then an Opus audit (pages not read): the rest of the Tuomioja file, pp. 6–11 and 13–45. These are enclosures 1–4 and 6–8: the thirteen High Command communiqués, the two press conferences, the convocation, A-2 of the *Lao Presse* of Jan. 6, the letter to the governors, Sounthone's letter, and the New Year's message. The cover letter names the communiqués and press conferences without a date of their own. I did not enter them as "By Jan. 8" items, because the enclosures give each one's date and text, and the tree already holds some of them (for example `cal.1960-01-04.laos-4` and `cal.1960-01-06.laos-2`). Entering them from the cover letter would duplicate those entries.
- Tuomioja's cablegrams nos. 21 and 23 are behind "To check:" where they bear on an entry.
- Part Y found a Chinese archive record of Chen Yi meeting U Chan Tun Aung on Jan. 29, 1960 only as a search result, not read. It is a lead for the Burmese name in `cal.1960-01-06.soviet-union-9`, and an event for a reader to find in the tree or enter.
- The other names that no source read gives (`testing-4`, `jewish-diaspora`, `china-propaganda`, `space`, `comecon-3`, the three unnamed Ceylon ministers) wait on the papers the readers list.

Disregarded under R0: nothing.
