# Small readings, part Y18: the audit

Audited by Claude (Opus), Dec. 10, 2026. The patch is `inbox/2026-12-10-small-readings-y18.yaml`. The reader's note is `notes/leftovers/small-readings-y18.md`. The source is the Hammarskjöld papers on Laos at the Royal Library, Stockholm, box 559, files 16–33 (Feb.–Sept. 1961), read online at weburn.kb.se.

Disregarded under R0: nothing in the reader's note narrowed the work. I entered every dated event on the reader's pages that the patch lacked, whatever its kind. Nothing was taken out under R18.

## What I checked

- Every op against its page: the text layer of all of files 16–33, and the page image wherever a date, a name or a figure rested on a poor text layer. Images read: file 17 pp. 2–5; 18 p. 3; 20 pp. 6–7; 21 p. 3; 22 pp. 3 and 6–11; 23 p. 10; 24 pp. 3–5 and 7; 30 pp. 2 and 7; 31 pp. 3–5.
- Every signature against the name in the line and the people rows.
- Every date taken from "this week", "last week", "yesterday", "next day" or "some two weeks ago", against the letter's own date and weekday.
- Every time field against the page and the band table (`tools/bib/dayorder.py`).
- One act per entry (R17; ruling 114 as amended: a report summed up is one entry).
- Places against the record (R25a).
- Duplicates against the tree and the ledger, by day, in the Laos, Cambodia, Thailand, United Nations, South Asia and Foreign Aid threads, and against the open patches on these boxes (Y7, Y9, Y10, Y12–Y17, Y19, W3, W4).
- The R25c order of the days with more than one entry.
- The patch passes `./bib patch-check` with 0 errors.

## Changes across the whole patch

- Cable, telegram and letter numbers moved from the line to the note (R8a): cables 65, 66, 98, 102, 103, 107, 110, 120, 163, 271 and 100; telegram 207; note 513; letters 47/MPL/ONU and 49/MPL/ONU.
- The tag `jacqueline-j-granger` made `jacqueline-granger`, the key the Y9 audit had already made for her; the reader's new row removed from `sources/people.yaml`.
- The row `a-c-o-hunt` renamed `l-a-c-o-hunt` ("L. A. C. O. Hunt"): the typed signature reads "L.A.C.O. HUNT" and the cover sheet "L. A. C. O. Hunt" (file 17 pp. 2 and 5, read as images).
- Names and tags kept in step with the line (R21) wherever a line was cut or split.
- Places that the record does not give taken out; places of letters written at New York to Vientiane set as the two places (ruling 88).
- The adds sorted by date.
- The reader's 64 adds are now 90: 63 of the reader's (one dropped as W3's, two re-dated), 27 new.

## The changes, file by file

### File 16 (Zellweger, Feb. 2)

- `cal.1961-02-02.laos-3`: Luang Prabang taken out of the places. The attachés spoke at Vientiane; the road is what they spoke of.
- New `cal.1961-02-01.laos-6`, by Feb. 1: *Bangkok World* reports that Hammarskjöld recommended a coalition with the NLHX (p. 4, "one of its latest issues"). The cocktail party of Feb. 1 (`laos-4`) now follows it: Sopsaisana asks about the report there.
- New `cal.1961-01-26.laos-2`: Hammarskjöld's telegram of Jan. 26 to Zellweger, which the letter names (p. 4). Its text is not in this file.
- `cal.1961-02-02.laos-5` points back to both.

### File 17 (Hunt's memo)

- `cal.1961-02-01.laos-5`: the name is L. A. C. O. Hunt, and "Canadian" is added from Engers's routing slip. The last clause read "if the Government is stable"; the page has "sincere". The memo is "Annex II", names no addressee and no place, so "to the Secretary-General" and `place: vientiane` are gone, with a Check on both.
- New `cal.1961-02-08.laos-2`: Engers's routing slip of Feb. 8 ("8.II.61") sending the memo to Hammarskjöld, as tying in "very much" with his position paper. Engers is no longer named in the memo's own entry.

### File 18 (the AFP items of Feb. 7)

- `cal.1961-02-07.laos`: the report does not name Zellweger; it says Tuomioja "will relieve the present U.N. chief in Laos". The line now says so, and Zellweger's name and tag are gone. The Check on the place of the four talks is dropped: the page has "U.N. headquarters ... where he conferred four times".
- `cal.1961-02-07.laos-2`: added that his job at the United Nations, he says, was not to request aid (p. 4).
- `cal.1961-02-07.thailand`: the Check on "Malaya" dropped; it is the report's word.
- `cal.1961-02-07.thailand-2`: the name Check dropped; "Felixberto Serrano" is clear in the page image.

### File 20 (Tuomioja, Feb. 16)

- `cal.1961-02-16.laos-2`: the reader had "Khamphan Panya's Grand Design". The page has "Your Grand Design which was handed over to Khampan in New York in January": the design is Hammarskjöld's. Corrected (`kind: correct` in substance; the entry is the reader's own add, so no base). Phnom Penh taken out of the places: it is where Tuomioja suggests Zellweger meet Souvanna, not where anything was done.
- New `cal.1961-01-24.laos-2`: Hammarskjöld's memorandum to Khamphan Panya of Jan. 24 (dated in Tuomioja's letter of Mar. 8, file 23 p. 8; "handed over ... in New York in January", file 20 p. 4; "ten" solutions in the AFP item, file 18 p. 3). The memorandum itself is not in these files.
- `cal.1961-02-16.laos`: the place taken out; the letter does not say where the King was met. The Check stays.
- `cal.1961-02-16.laos-3` (the aid report): it is unsigned (p. 6); the author comes from the covering letter, "Mlle J.J. Granger, the Resident Representative". The figures set right: a financial adviser and a budget expert have done notable work, and two advisers on public administration have begun. "She calls" made "The report calls". Tuomioja's name dropped from the line's Names, since the line no longer names him.
- `cal.1961-02-23.laos-3` (Engers's note): placed at New York, like Engers's other notes in the patch; the `ok:fields-place` tag dropped.

### Files 21 and 22 (the King's declaration and message of Feb. 19)

- They are two acts and two texts. The declaration was made "à la Résidence Royale, le Dimanche 19 Février 1961 devant le Corps Diplomatique, les membres du Gouvernement Royal, les membres du Conseil du Roi et de l'Assemblée Nationale" (Boun Oum's letter, file 21 p. 3), and its text is signed at Vientiane, Feb. 19. The message to the people was spoken on the Lao National Radio that day (the Mission's letter of Feb. 21, file 22 p. 7).
- The declaration is W3's pending `cal.1961-02-19.laos` (from *Keesing's*). Under R49 the reader's `cal.1961-02-19.laos-2` is dropped and its claim released; this patch adds to W3's entry instead: the declaration as its primary record, the setting at the Royal Residence at Vientiane and the request to the Secretary-General (add-words), Hammarskjöld's name, `also: united-nations, cambodia`, and `place: vientiane`.
- The Royal Residence is at Vientiane: the declaration is signed there, the same day. "Conseil du Roi" is the King's Council, not the Council of the Kingdom.
- `cal.1961-02-19.laos-3` (the message): rewritten from the page images (file 22 pp. 7–11). The reader had the King ask the Secretary-General's good offices and call for an impartial commission; the message does neither. He trusts the Government will appeal to the impartial judgment of the non-aligned neighbouring States, and says the United Nations is concerned not to let Laos sink into war. Added: no alliance, no foreign forces or bases; the world to keep Laos from foreign intervention; the call to the elites to end their "luttes fratricides". The Government is not named as Boun Oum's, so Boun Oum and Hammarskjöld are out of the Names. Placed at Vientiane, the seat of the national radio. Its Check dropped.
- `cal.1961-02-20.laos-2`: the second letter, of Feb. 21, was a separate act; it is now its own entry, `cal.1961-02-21.laos-2`. Both letters are signed by Samlith Ratsaphong, Chargé d'affaires a.i. (key `samlith-ratsaphong`), now named and tagged.
- `cal.1961-02-21.laos` (Boun Oum's letter): the date is clear on the page image ("Vientiane, le 21 Février 1961"), with the pouch stamp of Feb. 27. The Check is dropped.

### File 23 (Tuomioja, Feb. 23, Mar. 2 and Mar. 8; the memo of Feb. 28; Engers, Mar. 14)

- `cal.1961-02-13.laos` (Seno): "Friday" in the letter is Feb. 17, and "last week" Feb. 13–19. The page says "there was trouble again"; "again" added. "Near Savannakhet" taken out: the page does not say it. The place is now `seno`, a new gazetteer key (place-key op: Seno, Asia/Vientiane, Laos). Tuomioja is no longer in the Names: the line does not name him.
- New `cal.1961-02-23.laos-6`: the letter of Feb. 23 itself, Tuomioja's own views (the American program to be supported; failing it, a conference; a personal appeal to Sihanouk, "the first fence"; no broadening without an Observation Commission; the King's tone; the three-day rain). The reader had entered only the events it reports.
- `cal.1961-03-02.laos-2`: the Soviet position completed: the Commission reconvened on India's invitation "but it would await new terms of reference" from the Geneva or a fourteen-power conference. Sihanouk taken out of the Names and tags: this letter's paragraphs on the positions do not name him.
- `cal.1961-02-28.laos` (the memo): it is signed, in a hand I could not read; "unsigned" was wrong. The struck sentence reworded closer to the page: it calls it inept to combine the nonalignment declaration with the three-power proposal, and the insufficient preparation at Phnom Penh and Rangoon a grave tactical mistake. The King is not named, so his tag is gone.
- `cal.1961-03-08.laos` points back to the Jan. 24 memorandum.

### File 24 (Zellweger and Hammarskjöld, Feb.–Mar.)

- `cal.1961-02-28.laos-2`: "GENEVA 100 28 1703Z" is the time the cable left Geneva, not when New York received it; New York stamped it Feb. 28, 12:18 p.m. The note says so. No time is set: the relay's hour is not Zellweger's act.
- `cal.1961-03-22.laos-2`: the letter is dated "le 22 mars 1961" on p. 7. The note now gives that date, and the Check is dropped.
- `cal.1961-03-28.laos-3`: placed at Zurich only. Vientiane is where he means to go, not where he wrote.

### File 25 (Messinesi, Apr. 1)

- "Last Wednesday" is Mar. 29; "next day", Mar. 30.
- `cal.1961-03-30.laos` (Brown's thanks): the second sentence, on cable 100, split out as `cal.1961-04-01.laos-4` (by Apr. 1). Brown had been told in Bangkok, so the place is taken out, with a Check.
- New `cal.1961-03-30.laos-2`: Messinesi's own report of Mar. 30 ("As noted on 30 March"). Its form is not in the file.
- `cal.1961-03-31.laos-2` (the audiences): the letter dates the audiences only as before its own date, so the entry is re-dated by report, as `cal.1961-04-01.laos-5` (by Apr. 1), and the old claim released. The place is taken out; a Check asks where the King was.
- `cal.1961-04-01.laos-3`: it had several acts. It is now the letter's own report: the views of the Americans, British, Indians, French and Japanese; Somsanith on the Constitution; the gap Messinesi expects; the USOM director's question.
- The King's refusal to Brown, "some two weeks ago", is its own entry: `cal.1961-03.laos-12`, mid-March (`at: before 1961-03-11`).
- The radio's announcement of the Soviet reply is its own entry, `cal.1961-04-01.laos-6`. It follows the tree's `cal.1961-04-01.laos-2` (R25c: the reply, then its announcement).

### File 26 (Zellweger, Apr. 20)

- Apr. 19 had untimed and timed acts together (R25b). It is now: the Voice of America at 7 a.m. (`cal.1961-04-19.laos-4`, 00:00Z, Asia/Vientiane); Brown at Boun Oum's for the formal request (`laos-5`); Brown at Zellweger's at 11 a.m. (`laos-3`, which follows `laos-5`: Brown comes "à l'instant" from Boun Oum); Sopsaisana's press conference at 4 p.m. (`laos-2`); the British Ambassador's proposal at Moscow (`laos-6`). The reader's line had Zellweger find the Voice of America's timing strange; the page calls strange the timing of the British proposal, made the same day. That clause is out.
- `cal.1961-04-20.laos-5` (by Apr. 20) had three acts. It is now the State Department's account to the French representative, placed at Washington. New: France's "surprise et désaccord" at Washington (`laos-6`); Falaize's talk with Zellweger at Vientiane (`laos-7`, which follows the two). The letter does not name the French Ambassador; Falaize is named as such in Messinesi's letter of Apr. 1. Boun Oum's and the British Ambassador's doubts go with Falaize's.
- `cal.1961-04-14.laos`: now only the AFP interview. The rest (Sopsaisana's confirmation, the Ambassadors on "debilateralization", Brown, the Plan Commissariat, Zellweger's account of the machinery, the Indian Ambassador's answer) is one report, `cal.1961-04-20.laos-8`, by Apr. 20.
- `cal.1961-04-16.laos-3`: holds.

### File 27 (Messinesi, June 1)

- `cal.1961-05-27.laos`: now only Hammarskjöld's cabled instructions of May 27, placed at New York. The remarks to Sen Gupta and Fortier and the British Ambassador's rebuke are dated only by the letter; they go to the report entry below.
- `cal.1961-05-29.laos`: now only Nguon's interview. The Indian and British Ambassadors spoke after it, on other days.
- `cal.1961-05-31.laos`: now only Phoumi's press conference. Messinesi's remark on the Pathet Lao's village work is not part of it.
- New `cal.1961-06-01.laos-3`, by June 1: the letter's report, holding what came out of those three entries and the U.S. Military Attaché's remark.

### File 28 (Engers, Hammarskjöld and Zellweger, June 8–14)

- The three entries hold. The Granger tag corrected.

### File 29 (Messinesi, Friday, June 23)

- `cal.1961-06-16.laos`: now only the Foreign Ministry's note and its four annexes (one is dated June 10, p. 7). Tchepone taken out of the places. The attachés' verdicts go to the report.
- `cal.1961-06-22.laos`: now only "yesterday's" talk with the British Ambassador on Chen Yi's stand. South Asia out of `also`; Chen Yi named and tagged.
- New `cal.1961-06-23.laos-2`, by June 23: the letter's report (the attachés on the annexes, with the 300 kip a month and salt; the embassies on the note's aims; the reactions to Menon; Ratnam's message; hunger and counterfeit money).
- New `cal.1961-06-12.laos-2`, June 12–18 ("last week"): General Dallier says France is not attached to Seno if it is evacuated by agreement. The letter spells him "Daillier"; the key is the existing `dallier`.
- New `cal.1961-06-20.laos`: the Zurich communiqué, Seno its second point of disagreement. The tree's `cal.1961-06-19.laos` has the princes' meeting from June 19 and an agreement "within four days". The letter dates "the Zurich meeting of 20 June"; a Check asks the communiqué's day.

### File 30 (Sisouk's book)

- The slips are on p. 7. Engers's slip of June 30 ("perhaps a little bit too firm") carries a note in hand: "too angular and undiplomatic! Try again, please." That is a new entry, `cal.1961-07-05.laos-4`, by July 5. The hand is taken as Hammarskjöld's because Engers answers it.
- Engers's slip of July 5 ("I too have mellowed now ... a second attempt") settles that the second draft is the later; that Check is dropped from `cal.1961-07-05.laos-3`, which now follows the new entry.
- The slip of July 5 carries a short note in another hand, initialled, sending it on. The archive's cover sheet (p. 2) is dated July 6 and lists "1 letter from D.H." drafted by Engers. New `cal.1961-07-06.laos`, by July 6: Hammarskjöld approves the second draft. Whether it went, and on what day, is a Check.

### File 31 (Messinesi's recall)

- `cal.1961-08-16.laos` and `laos-2`: written at New York to Vientiane; the places were Vientiane and Bangkok. Telegram 207 is in the note. Hammarskjöld's letter adds that the Lao Permanent Representative has been told; added.
- `cal.1961-08-21.laos`: the cable reads "VIENTIANE 65 20 0936Z": it left Vientiane Aug. 20 at 09:36Z, and New York received it Aug. 21. Re-dated as `cal.1961-08-20.laos`, with the time; the old claim released. The page image reads "AM ARRIVING PROBABLY THURSDAY MORNING"; the reader had "the next week". Corrected, and the Check dropped.

### File 32 (the refugees)

- `cal.1961-08-11.laos-2`: added the funds (100,000 Swiss francs, 40,000 from the ICRC), the places of the detainees visited (Vientiane, Paksé, Savannakhet), and the advance of 50,000 francs.
- New: Schnyder's letter of July 28 to the Lao Foreign Minister (`cal.1961-07-28.laos-2`), which answers the Lao chargé's démarche to Hammarskjöld (`cal.1961-07-28.laos-3`, by July 28); Schnyder's letter of Aug. 3 to Hammarskjöld (`cal.1961-08-03.laos`); the ICRC's press releases of December 1960 and March 1961 (`cal.1960-12.laos-8`, `cal.1961-03.laos-13`). None of these papers is in the file; each has a Check on what it said.
- The entries of July 12, Aug. 22, Aug. 23 and Sept. 7 hold.

### File 33 (Granger, Aug. 31)

- Holds. Signed "Jacqueline J. Granger"; the tag corrected.

## The order of the days (R25c)

- Feb. 1: the cocktail party follows the *Bangkok World* report.
- Apr. 1: the radio's announcement follows the tree's Soviet reply.
- Apr. 19: Brown at Zellweger's follows Brown at Boun Oum's; the Voice of America (7 a.m.), Brown (11 a.m.) and the press conference (4 p.m.) are ordered by their times.
- Apr. 20: Falaize's talk follows the two Washington entries he reports.
- July 5: Engers's second draft follows Hammarskjöld's note on the first.
- July 28: Schnyder's letter follows the démarche it answers.
- The other days with several entries (Feb. 2, 7, 16, 19, 21, 23 and 28; Mar. 2, 14 and 30; Aug. 16) have no order the pages show. On Feb. 19 the declaration and the radio message have no hour; nothing on the pages puts one first.

## What the merger must do

- Merge after W3, or let the ops on `cal.1961-02-19.laos` wait in `inbox/deferred.yaml` until W3's entry lands (addops STYLE 7). Once it has, W3's "Check: the place and the hour" can become "Check: the hour": the place is settled by Boun Oum's letter.
- `cal.1961-04-19.laos-6` (the British proposal at Moscow) may be the same meeting as the tree's `cal.1961-04-19.laos` (Gromyko's assurance to the British). They are a proposal and its answer, so they stay two entries; if a later source shows them one meeting, a `follows` link belongs between them.
- `cal.1961-06-20.laos` (the Zurich communiqué) sits beside the tree's `cal.1961-06-19.laos`, whose line also holds the agreement. If the communiqué's day is found to be June 22, re-date it; do not fold it into the June 19 entry, which is the meeting.
- The reader's note asks the merger for no combine or resolve.
- `patch-check` flags every second entry of a day in one thread as a possible duplicate ("a duplicate of ... at the merge"). I checked each against its neighbours: all are distinct acts. Settle each with `./bib resolve ID --take keep`.
- Three notes (`cal.1961-02-20.laos-2`, `cal.1961-02-21.laos`, `cal.1961-02-23.laos-6`) should point back to the declaration, `[[cal.1961-02-19.laos]]`, once W3's entry is in the tree. `patch-check` refuses a link to an entry not yet in the tree, so the links are not in the patch.

## What is left: waiting for a Sonnet reader

- The positions lost, with their days, in the four annexes of the Lao note of June 16 (file 29 pp. 7–12): for example Tchepone, Apr. 30, and Ban Padong, June 6. Each is an entry; the reader did not read the annexes for them, and an audit makes no first reading.
- The *Wall Street Journal* article of Friday, Feb. 10, 1961, by Philip Geyelin, "Calculated False Alarms Complicate Laotian Commotion" (p. 5), clipped in file 18. It is a dated press item and an entry; it was not read for one.
- Files 34 and 35, the cable files of Jan.–Oct. 1961, page images only. They hold the cables the letters cite by number (Tuomioja's 98, 102, 103, 107, 110 and 120; Hammarskjöld's 65, 66, 100 and 163; Messinesi's 271; telegram 207) and the telegram of Jan. 26. The cables are cited in the notes of the entries that name them; their own texts wait for a Sonnet reader.
- The texts behind the new entries the files only name: Hammarskjöld's memorandum to Khamphan of Jan. 24; Schnyder's letters of July 28 and Aug. 3; the ICRC press releases. Where they are in other files of the papers, they wait for a Sonnet reader.
