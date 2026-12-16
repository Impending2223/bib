# Audit of small readings, part Y21: the Hammarskjöld papers on Laos, files 7000044–47 and 7000050–52

Audited by Claude (Opus), Dec. 10, 2026. The patch is `inbox/2026-12-10-small-readings-y21.yaml`; its held ops are in `inbox/held/2026-12-10-small-readings-y21-held.yaml`; the reader's note is `notes/leftovers/small-readings-y21.md`; the dating rows are `notes/nyt/dating-2026-12-10-small-readings-y21.tsv`. After the audit `./bib patch-check` gives 0 errors on the patch and 0 errors on the held file. `./bib check` gives 0 errors.

Disregarded under R0: nothing. The brief I was given narrows nothing.

## What I checked, and how

- I fetched the seven files from the Royal Library's site with curl and read each cited page as an image: 7000044 p. 5; 7000045 p. 5 (and pp. 1–4 for Clarac); 7000046 p. 4; 7000047 p. 3 (the handwriting at 300 dpi); 7000050 pp. 3–9 and 14; 7000051 pp. 3–5; 7000052 pp. 4–5 (at 200 dpi). I read the other pages of these files through their text layers, to look for items the reader missed.
- I checked every new entry against its page: the words, the one act it records (R17), the date, the time, the place, the names and tags.
- I checked the patch against the ledger and the tree for each day it touches, and against the open patches Y7, Y9, Y10 and Y12–Y20. Y22 has no patch and no ledger claims yet, so I could not check against it.
- I worked out each time again with `zoneinfo` and `band_range`. They were right: Sept. 12, 6:30 p.m. New York is 22:30Z; Sept. 13, 12:15 p.m. is 16:15Z; night at Bangkok on Oct. 27 is 15:00–17:00Z; early morning at Singapore (UTC+7:30) on Oct. 26 is 21:30Z–00:30Z.

## Changes, and why

### The clipping's page

- The "This Week in Bangkok" page (file p. 4 of 7000052) is printed page 6 of the *Bangkok World* of Oct. 30, 1960: its head prints "6" beside the Thai date. The reader cited it "at 4", the file page. I corrected every cite to "at 6": the three entries split out of Y9's entry, the new entries, and the `primary` op on `cal.1960-10-27.laos-2`. Y9's own entry `cal.1960-10-30.thailand` cites "file pp. 4–5" and gives no printed page; the merger may add "at 6".
- File p. 5 is printed page 5, so the other clipping cites ("at 5") stand.

### The handwritten notes of Sept. 12 and 13 (7000047 p. 3)

- The notes say "Z notified of above 12-IX-60 6.30 pm" and "Notified Thacher 13 IX 60 12.15 pm (tried to reach him night before without success)", each signed Σ. The reader quoted the first without its date; I gave it whole.
- The clock taken as New York's holds. The memorandum is from the Secretary-General's office, and Thacher was of the U.S. Mission to the UN. I set `place: [new-york-city, vientiane]` on `cal.1960-09-12.laos-9` (Zellweger wrote from Vientiane in September and October) and `place: new-york-city` on `cal.1960-09-13.laos-4`. The Check on the clock and the place stays.
- I took the description of the note out of each line, where it was no part of the act. The 6:30 p.m. is now in the line of Sept. 12. The note's lack of an object ("It does not say of what") went into the Check of Sept. 13. Wachtmeister is no longer named in the Sept. 13 line, so I dropped his tag there.
- The red-pencil note at the head can be read in part: it is addressed "W." and seems to speak of "my instructions" to "Z". I could not read it with certainty, so I took nothing from it; the Check on Sept. 12 says so.
- The held `follows` (Sept. 12, the notice after Thacher's points, Y9's `cal.1960-09-12.laos-4`) is right; it stays held.

### One act an entry (R17)

- `cal.1960-09-09.laos-5` held the two Ambassadors' talk and Brown's role as go-between. Brown's role is now its own entry, `cal.1960-09-09.laos-7`. I also moved "which would very probably drive him into open rebellion" to Zellweger's own entry, `-6`: the page gives it as Zellweger's view, not the British Ambassador's.
- `cal.1960-10-07.laos-10` held Zellweger's own view (the Committee weakening) and the observers' unanimous view. Zellweger's view went into his letter's Laos entry, `-11`; `-10` is now the observers' view alone. The words of `-11` run from file p. 3 to p. 5, so its cite is now "file pp. 3–5".
- `cal.1960-10-21.laos-9` held Souvanna Phouma's word that Kong Le had seen the harm of his extravagances. That word is now its own entry, `cal.1960-10-21.laos-10`. I added the letter's last clause to `-9`: the fourth force adds to the danger of the Lao state breaking up.
- `cal.1960-10-27.thailand` held the Interior Ministry's order and Luang Chart's statement to reporters. Per R17, the announcement is apart from the act. The statement is now `cal.1960-10-27.thailand-2`, which follows the order. The ban laid after Sept. 18 stays named in the line of Oct. 27, as the act it ends. The ban itself is Y17's `cal.1960-09-19.thailand` (Luang Chart told the press of the strict orders on Sept. 19). I gave that entry a `primary` op citing the Nov. 4 letter, para. 4; it waits in the deferred ops until Y17 merges.
- `cal.1960-10-30.laos` held Souvanna's assurance and the Thai officials' concern at the U.S. pay. The concern is now `cal.1960-10-30.thailand-5`.
- The Coeymans shooting: the first attack and the later ambush are now two entries (`cal.1960-10-25.crime-and-hijacking`, `-2`, the second following the first). The plea of Morciasce and the charging of the other five are now two entries (`cal.1960-10-27.crime-and-hijacking`, `-2`).
- The held `add-words` on Y9's `cal.1960-10-19.thailand-5` carried an earlier act: Sarit's prediction, "a few days" before Oct. 19, that the U.S. would back the Revolutionary Committee. That is now its own entry, `cal.1960-10.thailand` ("Oct., before the 19th", `at: before 1960-10-19`). The rest of the add-words stays held, with a `names` op for Thanat Khoman, whom it names.
- Kept as separate entries: Zellweger's congratulation of Oct. 7 (`cal.1960-10-07.united-nations-5`) and his letter's view of U.S. policy (`-11`). Both come from one letter. They are kept apart on the default the Y9 audit took (an opinion that stands alone in a letter is an entry as what he wrote), since they treat different matters. The other reading is one entry for the letter, or a parent and parts as under ruling 114 as amended. That question is the owner's.

### The three acts split out of Y9's `cal.1960-10-30.thailand`

- Y9's entry packs Sarit's remarks, Thanom's denial of a blockade, Thanom's remark on paying both sides, and Thanat's view of Thailand's place in the Free World. Each person's word is its own act.
- In this patch: `cal.1960-10-30.thailand-2` is now all of Thanom's statement (the denial, the rice contract, the fuel). `cal.1960-10-30.thailand-4` is new: Thanom's remark on Souvanna's assurance. `cal.1960-10-30.thailand-3` is new: Thanat's statement, from the reader's held add-words, which I took out of the held file. `cal.1960-10-30.laos` (Souvanna's assurance) and `cal.1960-10-30.laos-2` (Abramov at Bangkok) stand.
- What the merger does with Y9's packed entry, once Y7 and then Y9 are merged and this patch is merged: an `edit` on `cal.1960-10-30.thailand` (`kind: reword`, base from `./bib show`). It keeps only Sarit's remarks (from "Bangkok World's" to "retaliate at once.") and drops the sentences on Thanom and on Thanat, which now stand in `-2`, `-3` and `-4`. It drops the tags and names of Thanom and Thanat, and adds "at 6" to the cite. The Check about the column breaks stays.

### Words the page does not bear, and other corrections

- `cal.1960-09-09.laos-5`: Souvanna Phouma and Zellweger were tagged though the line, once split, names neither. Tags and names now follow the line.
- `cal.1960-10-27.thailand`: "Names: Luang Chart" went with the statement to `-2`. The register's row for him (Y17's) is "Luang Chart Ratanakosol"; the paper prints "Luang Chartrakarn Kosol". It is the same man and the same office, so the tag stands, with a Check on the name.
- `cal.1960-10-26.singapore`: that six armed men overpowered the constable is the constable's report to the harbor police. The line now says so.
- `cal.1960-10-28.europe-and-the-alliance-britain`: "(about $4,200)" is now "($4,200)", as the paper gives it. I added the book's title, *The Rise and Fall of Sir Anthony Eden*. Sir Winston is named in the line, so he is now tagged (`churchill-winston-s`) and named, "Winston Churchill".
- The clipping entries' notes said how the day was fixed ("Friday" in an AP report of Oct. 29, and so on). R26a keeps that out of the note, and the dating rows hold it. I took those Checks out where the paper's own word gives the day (Churchill, Louw, the fair, Singapore, Oct. 27 at Bangkok). The entries dated "By" keep a plain "Check: the day."
- The wire credit went out of the parenthetical and after the title, as the calendar's other wire items have it: "(AP)", "(UPI)".
- `cal.1960-08-31.thailand`: the memorandum names "le représentant français à l'OTASE" for the view on a firm UN stance. The note of Aug. 26 gives Clarac as both Ambassador and SEATO representative, so the reader's reading holds; a Check now says this.
- The `primary` op on `cal.1960-10-27.laos-2`: the paper bears out "Soviet aid accepted", not the press conference or "in principle". The parenthetical says so, as before. Only the page changed.

### Persons, tags and the register (ruling 172)

- The reader's two rows hold. `randolph-churchill` and `gerald-nabarro` clash with no existing key or FRUS person; the only FRUS Churchill of the time is Sir Winston, `churchill-winston-s`.
- Two rows added at the end of `sources/people.yaml`, for persons the lines name: `emil-perrault` (Emil Perrault) and `joseph-j-morciasce` (Joseph J. Morciasce). Both are tagged and named.

### The day's order (R25c)

- New `follows`: `cal.1960-09-09.laos-6` after `-5` and `-7`; `cal.1960-10-07.laos-11` after `-9` and `-10`; `cal.1960-10-21.laos-9` after `-10`. In each, Zellweger's letter recounts the other act, so it comes after it. Also `cal.1960-10-27.thailand-2` after `cal.1960-10-27.thailand`, and `cal.1960-10-25.crime-and-hijacking-2` after `cal.1960-10-25.crime-and-hijacking` ("later").
- Pairs left with no link: the entries of Oct. 30, which the paper does not order; the Coeymans plea and the five boys' charge; the Bangkok order of Oct. 27 and the tree's Vientiane entries of that day. Y17's `cal.1960-09-13.laos-8` (Zellweger suggests separate audiences with the King) may answer the notice of Sept. 12. But it is a day later in Vientiane's clock, so no link across days.

### Ledger

- Claimed for this patch: `cal.1960-09-09.laos-7`, `cal.1960-10-21.laos-10`, `cal.1960-10.thailand`, `cal.1960-10-27.thailand-2`, `cal.1960-10-25.crime-and-hijacking-2`, `cal.1960-10-27.crime-and-hijacking-2`, `cal.1960-10-30.thailand-3`, `-4`, `-5`. None of the reader's claims was dropped.

## What the merger must do

- Merge Y7, then Y9, then this patch, then the held file, `inbox/held/2026-12-10-small-readings-y21-held.yaml`. Run `./bib patch-check` on the held file after Y9 lands.
- Then the `edit` on Y9's `cal.1960-10-30.thailand` described above.
- Y9's `cal.1960-10-24.laos-4` (Mme Kaemmerer): the reader's flag is right; I read pp. 3–5. The letter does not say she is leaving Laos: she hopes to take up her work there again, hard as it is to start over at 62 (p. 5). Nor was her house cleaned out while she was away. When the photograph came she was at Pakse, closing up her house, and she brought her things to Phou Khao Khouai, where they were looted at once (pp. 3–4). After Y9 merges this needs an `edit`, `kind: correct`, with the letter named as the settling record. Y9's Check gives the place as "Phon Khas Khouai"; the letter's heading reads "Phou Khao Khouai".
- The back-pointers the reader listed (to Y9's pending entries) can be written once Y9 is in.
- The duplicate warnings at the merge are for distinct acts of the same day; each takes `--take keep`.

## What is left, waiting for a Sonnet reader (then an Opus audit)

These are items on pages of these files that neither the reader nor Y9 entered or cited, as far as I found. An audit makes no first reading, so they wait.

- 7000050 p. 5 (letter of Oct. 7, para. 3): General Palmer's statement of Oct. 1 that U.S. military aid to Laos was suspended (Zellweger calls him chief of the military assistance mission at Saigon). The tree holds it (`cal.1960-10-01.laos-4`), so it needs a cite. Also the State Department's denial, made at Brown's request; and Zellweger's information that the Lao Government means to reject the terms of Brown's letter of Sept. 29 (By Oct. 7). All three wait for a Sonnet reader.
- 7000050 pp. 5–6 (para. 4): the Government's and the NLHX's naming of their delegations, Quinim Pholsena and Phoumi Vongvichit at their heads. The tree's `cal.1960-10-03.laos` has the NLHX delegation and needs a cite.
- 7000050 p. 10 (Oct. 21): Souvanna Phouma's request, at his last talk with Zellweger, for UN military observers on the frontier, and Zellweger's reply. Check whether Y9's `cal.1960-10-21.laos-4` holds it whole.
- 7000052 p. 5: Randolph Churchill's remark to reporters after the verdict.
- The rest of these seven files, page by page, against Y9's entries. The Y9 audit also lists this as waiting.

## R59, my own pass

1. Nothing passed over on a ground outside R18. The page's photograph advertisement, the cut headline "German ... in France" (no text shows) and the cut "Supplement" notice are not items. R18a does not apply: the cut is the archive's clipping, not the owner's.
2. Items I found and did not enter are listed above as waiting, with their pages.
3. Each day was searched in the tree and the ledger.
4. Several acts in one entry: split as above.
5. Words the page does not bear: corrected as above.
6. Names searched in the register and the FRUS names before the rows were added.
7. Names and tags follow each line.
8. No duplicates with the tree or the open patches. The ban of Sept. 18 is Y17's, and it gets a cite, not a new entry.
9. Pinpoints: the clipping's printed page corrected to 6; the file pages hold.
10. Places: Bangkok and New York set only where the record gives the body's seat or the office; none guessed.
11. No "Made public:" written.
12. Every date falls inside R1's span.
