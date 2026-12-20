# Audit of small readings, part Y26: the Hammarskjöld papers on Laos, files 7000044–47 and 7000050–52

Audited by Claude (Opus), Dec. 10, 2026. The patch is `inbox/2026-12-10-small-readings-y26.yaml`; its held ops are in `inbox/held/2026-12-10-small-readings-y26-held.yaml`; the reader's note is `notes/leftovers/small-readings-y26.md`; the dating row is `notes/nyt/dating-2026-12-10-small-readings-y26.tsv`. After the audit `./bib patch-check` gives 0 errors on the patch (18 warnings, all the same-day "one event?" and duplicate flags on distinct acts) and 0 errors on the held file.

Disregarded under R0: nothing. The brief I was given narrows nothing.

## What I checked, and how

- I fetched the seven files from the Royal Library's site with curl and read every page the patch cites as an image: 7000044 p. 4; 7000045 p. 3; 7000047 pp. 3–4; 7000050 pp. 3–6 and 10; 7000051 pp. 3–5 and 12; 7000052 p. 5 (at 200 dpi). I read 7000046 through its text layer, to spot-check the reader's word that Y9 holds its acts (the swearing-in, Boun Pone's broadcast, Ou Voravong's mission, Keo Viphakone's word to Van der Plas, the Souphanouvong case closed: all in Y9).
- Every op against its page: the words, one act an entry (R17), the date, the time, the place, the names and tags.
- Palmer's post against FRUS (the repo's text of FRUS 1958–60, XVI, doc. 413, and 1958–60, I, doc. 201).
- Every day the patch touches against the tree and the ledger, and against Y9's and Y21's patches as they stand now.
- The four lines `leaveouts.py` prints on the reader's note.

## The items, and what I changed

### Palmer (7000050 p. 5, para. 3)

- The page reads "le général Palmers, Chef de la mission d'assistance militaire américaine à Saigon". That is wrong. FRUS 1958–60, XVI, doc. 413 (the editorial note the tree's line already cites first) gives him as Director of Military Assistance in the Office of the Assistant Secretary of Defense for International Security Affairs. FRUS 1958–60, I, doc. 201 n.3 gives him as Director of the U.S. Military Assistance Program, due to visit Vietnam in October. So the line's office stands, settled by FRUS.
- I took out the reader's `check` op. Zellweger's reading now stands in the `primary` parenthetical as a reading that differs, with the FRUS note linked beside it.

### The denial (`cal.1960-10-07.laos-12`)

- The page bears it: "A la demande de l'ambassadeur USA à Vientiane le Département d'Etat a par la suite démenti la nouvelle." One act; "By Oct. 7"; Washington, the Department's seat. Kept.
- The Ambassador's request is his act, so the entry now carries Brown's tag. The page does not name him; the Check says so.

### The Lao Government means to reject Brown's condition (new, `cal.1960-10-07.laos-14`)

- The reader left this with no op, as held whole by Y9's `cal.1960-09-29.laos-3`. Y9's entry is Brown's letter of Sept. 29. The Government's intent is another act, by another body, known only "by Oct. 7" (p. 5, "D'après mes informations le gouvernement lao se propose de rejeter cette condition"). R5 and R17 make it an entry; "a plan" is no ground under R18. I added it, claimed in the ledger.

### The delegations (7000050 pp. 5–6, para. 4)

- The Government's naming of its delegation (`cal.1960-10-07.laos-13`) holds against the page: Quinim Pholsena, Minister of Information, of the Santiphab, which had 7 deputies in the last Assembly; the task, in Souvanna Phouma's words, the Vientiane agreements of 1957. I placed it at Vientiane, the Government's seat, in place of `ok:fields-place` and the Check on the place.
- The `primary` op on the tree's `cal.1960-10-03.laos` (the NLHX's delegation): the page names only Phoumi Vongvichit and gives no day. I cut the parenthetical to what the letter bears and what it lacks.
- Y9's `cal.1960-10-03.laos-4` also names both delegations, inside its entry on the NLHX's five points. The reader did not say so. See "After the Y9 and Y21 merges".

### Oct. 6 (7000050 pp. 3–4)

- The visits to the King are para. 2, not para. 3 as the reader had it; para. 3 opens on p. 4 with Brown's aim. I corrected the `add-words` cite on `cal.1960-10-06.laos-4` to "file pp. 3–4 (para. 2)" and the `primary` on `-5` to "file pp. 3–4 (paras. 2–3)".
- The words: the page has Souvanna Phouma's request as what he "demandera" (will ask). The add-words now say "means also to ask". The rest holds.

### The Department's release of Sept. 10 (7000047 p. 4)

- The add-words on the tree's `cal.1960-09-10.laos-5` now say plainly that these are the release's words: the line is the release, and the evacuation of dependents "several weeks ago" is an earlier act, not the release's own.
- The release is "issued afternoon September 10". The tree's entry had no time field. Under R25a I set it by an `edit` (base `370b9510`): `time_range` [16:00Z, 22:00Z], `time_band: afternoon`, `time_zone: America/New_York`. The words are now in the add-words' parenthetical. The entry's `follows` on Herter's 12:50 p.m. call still passes.
- The evacuation is the tree's `cal.1960-08-19.laos-3`. I added a `primary` there: the release's word that dependents went to Thailand "several weeks ago" (R43).

### The Assembly's closed session of Aug. 25 (`cal.1960-08-25.laos-14`)

- Holds against p. 4 of 7000044: "34 participated in the Assembly's closed session on 25 August at Vientiane. There are 69 altogether." It is Gaillard's parenthesis, not Zellweger's office's count, as Y9's line has it. One sitting, no speech reported: one entry (ruling 114 as amended). I took out the Check sentence that only restated the source.

### The cadets (`cal.1960-08-24.thailand-2`)

- Holds against p. 3 of 7000045, item 2(i)(b): "refusé au Gouvernement du Maréchal Sarit d'assurer le transport à Savannakhet de 200 élèves-officiers lao". Clarac gives it as told in informed Bangkok circles; the Check now says so. I took out the Check on whether the Thai request was in writing, which nothing on the page raises.

### Randolph Churchill (`cal.1960-10-28.europe-and-the-alliance-britain-2`)

- Holds against the clipping (file p. 5, printed page 5). I took out "smilingly": color, under the prose rule. The dating row holds.

### Mme Kaemmerer (7000051 pp. 3–5)

- The place keys exist: `phou-khao-khouay` and `pakse` are in the gazetteer (the reader said they were not). Both entries now carry `place: phou-khao-khouay`, and the `ok:fields-place` tags are gone.
- The series spells the place "Phou Khao Khouay" (the gazetteer; the tree's four uses). Under R19a the lines now use that form. The Check on the letter's spelling is gone.
- `cal.1960-10-24.laos-5`, the looting: the page bears it ("ramener mes belles choses à Phou Khao Khouai pour être pillé immédiatement"; "Addio mes économies de trente ans d'Indochine"). I took out "She is left with one kip in her pocket and an empty suitcase": that is the leaving, `-6`. I added, from p. 5, that her collection, begun with the Stockholm Olympics of 1912, was carried off by "pirates": the looters, as she names them, are part of the act (R33a). The cite is now file pp. 3–5. The letter calls it "cette nuit tragique" (p. 3); the day is not known, so no time field; a Check asks whether that night is the looting.
- `cal.1960-10-24.laos-6`, the leaving: holds ("je suis partie vers Vientiane 1.-Kip dans la poche et dans une valise vide"). Its `follows` on `-5` holds: the page gives the order ("Ils ont tellement bien nettoyé la maison, que je suis partie").
- Against the Y9 audit's correction of `cal.1960-10-24.laos-4`: Y9's patch as it stands has the corrected line. It now reads rightly (Pakse, then the looting at Phou Khao Khouai, the leaving, the hope to take up her work again at 62). But it still holds the looting and the leaving, which are now `-5` and `-6`. See "After the Y9 and Y21 merges".
- The held `follows` on Y9's `-4` now names `-6`, not `-5`: the letter comes after her leaving, the act just before it.
- The held `add-words` on Y9's `cal.1960-11-09.laos-12` holds against p. 12.

### Souvanna Phouma's request for observers, and the NLHX's broadcasts (7000050 p. 10; new `cal.1960-10-21.laos-11` and `-12`)

- The reader left the request with no op, as held whole by Y9's `cal.1960-10-21.laos-4`. Y9's entry holds two acts: Souvanna's written instructions to Quinim Pholsena, and his request at his last talk with Zellweger, with Zellweger's answer. The talk is its own act (R17). I added it, "By Oct. 21".
- The same page says the NLHX Central Committee has asked several times by radio that the Control Commission be reactivated, and spoken against any UN intervention. Y9 put this inside its entry on the Santiphab weekly's article (`cal.1960-10-08.laos-4`). It is another body's act. I added it, "By Oct. 21" (the letter's date).

### The red-pencil note on 7000047 p. 3

- I read it at 400 dpi, and again with the red ink separated from the typing. It is addressed "W." and seems to end "... of my instructions ... to Z." The first word of each line cannot be read with any certainty. It is still unreadable as a whole; nothing is taken from it.

### Cards for these letters

- The reader used `primary`, and `add-words` with `text:`, because `cite` takes only a card. I think that is right, and that the letters should not have cards. They are archival records, not works: letters, memoranda and a clipping in the Royal Library's files, each linked to its scan (R28, a library's file). `addops.py` makes `text:` for just this case ("a linked record ... as `primary` takes it"). Y9 and Y21 cite the same letters as text in a great many entries; a card for each letter would split the practice. The one exception is `w.tuomioja-letter-to-dag-hammarskjold`, a card for a single letter. I made no card.

## The four lines `leaveouts.py` prints on the reader's note

- Line 11 (the Lao Government's plan to reject Brown's condition): R5. Entered, `cal.1960-10-07.laos-14`.
- Line 24 (she left for Vientiane): R5. Entered by the reader, `cal.1960-10-24.laos-6`.
- Line 29 ("Left for the merger"): a heading. Nothing is passed over.
- Line 44 (the items Y9 "holds whole"): R5 and R17. The Sept. 29 condition is Brown's letter, Y9's entry; the Government's intent to reject it and Souvanna's request for observers are now entries of their own (`cal.1960-10-07.laos-14`, `cal.1960-10-21.laos-11`).
- No item in these files is passed over under R18a: the clippings are the archive's, not the owner's.

## The day's order (R25c)

- Held: Y21's `cal.1960-10-07.laos-11` (Zellweger's view of U.S. diplomacy) now follows `-12` and `-14`. The letter builds the view on them: "Vu les faits exposés ci-dessus" (p. 5).
- No link between the new Oct. 21 entries and Y9's `cal.1960-10-21.laos-4`: the page gives no order between the instructions and the talk. No link between `cal.1960-10-07.laos-13` and the other acts of that letter: none is given.

## After the Y9 and Y21 merges

Done Dec. 18 (job, by direct edit): the three back-pointers and the seven rewords below. The held ops and the duplicate flags are not part of that step.

- The order: Y9, then Y21, then this patch (it can go at any time; it links to no pending entry), then Y21's held file, then this held file. Run `./bib patch-check` on each held file once Y9 and Y21 are in.
- The held ops: the `follows` on Churchill's remark (after Y21's verdict); the `follows` on Y9's `cal.1960-10-24.laos-4` (after `-6`); the `follows` on Y21's `cal.1960-10-07.laos-11` (after `-12` and `-14`); the `add-words` on Y9's `cal.1960-11-09.laos-12`. Merge them as they stand.
- At the merge, each new entry's duplicate flag takes `--take keep`: they are distinct acts.
- The back-pointers, each a one-sentence `edit` of the note (base from `./bib show`), "See" before "Names:":
  - `cal.1960-08-25.laos-14`: "See [[cal.1960-08-23.laos-9]]."
  - `cal.1960-08-24.thailand-2`: "See [[cal.1960-08-24.thailand]]."
  - `cal.1960-10-07.laos-14`: "See [[cal.1960-09-29.laos-3]]."
  - Not `cal.1960-10-24.laos-5` to `-4`, as the reader proposed: the letter comes after the looting, so the pointer would run forward. The held `follows` ties them.
- The edits on Y9's lines, each `kind: reword` with its base from `./bib show`, each dropping words that now stand in an entry of their own. Skip any the Y9 audit has already made in its patch.
  - `cal.1960-08-23.laos-9`: drop "Zellweger's office counts 69 deputies in all, and 34 sat at the Assembly's closed session at Vientiane on Aug. 25." (now `cal.1960-08-25.laos-14`), with `settles:` for the Check's clause on the "closed session on 25 August".
  - `cal.1960-08-24.thailand`: drop ", and refused Sarit's Government transport to Savannakhet of 200 Lao officer cadets now at Bangkok" (now `cal.1960-08-24.thailand-2`).
  - `cal.1960-09-29.laos-3`: drop "; by his information the Lao Government means to reject the condition" (now `cal.1960-10-07.laos-14`), with `settles:` for "the Lao Government's answer is Zellweger's information".
  - `cal.1960-10-03.laos-4`: drop the sentence on the two delegations (now the tree's `cal.1960-10-03.laos` and `cal.1960-10-07.laos-13`), and the tags and names it alone carries (Quinim Pholsena, Phoumi Vongvichit, Souvanna Phouma).
  - `cal.1960-10-08.laos-4`: drop "The NLHX Central Committee has repeatedly asked by radio for the Commission's reactivation and opposed any UN intervention in Laos." (now `cal.1960-10-21.laos-12`).
  - `cal.1960-10-21.laos-4`: drop the last two sentences, Souvanna's request and Zellweger's answer (now `cal.1960-10-21.laos-11`), and the tags and names of Zellweger and Hammarskjöld, which only they carry.
  - `cal.1960-10-24.laos-4`: drop the looting and the leaving, from "When his photograph of her cat came" to "carried off by "pirates"." (now `-5` and `-6`), with `settles:` for the Check on the date of the trip and the looting. Write "Phou Khao Khouay" for "Phou Khao Khouai" in the line and the note.

## What is left, waiting for a Sonnet reader (then an Opus audit)

- 7000051 p. 4: Mme Kaemmerer writes that she will regret nothing if she has been able to save a "Monsieur Chabert". Something happened to him that the letter does not tell. The reader did not enter it.
- Passed over under R18 (private): the same letter's word that her cat and two dogs went missing a few days before "cette nuit tragique".

## Defaults for the owner (for the session to record in `notes/minor-rulings.md`)

- Letters and memoranda in an archive's files, linked to their scans, are cited as primary records by `primary` and `add-words` with `text:`, not given cards. `w.tuomioja-letter-to-dag-hammarskjold` is the exception in the tree.
- An event a letter reports in passing, inside an entry on another act (the Government's intent to reject a condition; a request at a talk; a party's broadcasts), is split out as its own entry, and the packed line loses those words at the merge.

## Ledger and register

- Claimed for this patch: `cal.1960-10-07.laos-14`, `cal.1960-10-21.laos-11`, `cal.1960-10-21.laos-12`. None of the reader's claims was dropped.
- No rows added to `sources/people.yaml`: every person named has a row.

## R59, my own pass

1. Nothing passed over on a ground outside R18: the pets above under R18; the cover pages and photographs are not items.
2. Pages not read in order by me: the rest of 7000046, which the reader and Y9 read; I spot-checked it.
3. Each day searched in the tree and the ledger.
4. Several acts in one entry: split as above, in this patch and, for the merger, in Y9's lines.
5. Words the page does not bear: "smilingly" (color) out; the one kip out of the looting; "para. 3" corrected.
6. Names searched before tags; Brown tagged where his act is recorded.
7. Names and tags follow each line.
8. No duplicate with the tree or the open patches.
9. Pinpoints are the file pages, as in Y9 and Y21; the clipping's printed page is 5.
10. Places: Washington, Vientiane and London by the record or the body's seat; Phou Khao Khouay from the gazetteer.
11. No "Made public:" written.
12. Every date falls inside R1's span.
