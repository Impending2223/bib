# Small readings, part Y10: the audit

Auditor: Claude (Opus), Dec. 10, 2026. Patch `inbox/2026-12-10-small-readings-y10.yaml`, corrected in place. The reader's note is `notes/leftovers/small-readings-y10.md`. The source is the Hammarskjöld papers on Laos, box 559, files 1 to 3, fetched as the reader's note says. I read no page past file 3.

## What I checked

- Every op in the reader's patch, against its page in files 1 to 3. I read the typed pages from the text layer and checked each against the page image. I read as images the pages whose text layer was poor: file 1 pp. 18–19 (the Engers cable and its stamps), p. 23 (the Dec. 7 note's figures), p. 30 (the handwritten page), and the Thai and Lao notes on pp. 24–29.
- Words, dates, the R22 kind, the time fields, `follows`, names and tags, each against its page.
- Duplicates against the tree and against the open patches on these boxes: Y7, Y9, Y12, Y13 and Y14. Y15 and Y16 are not in the inbox, so I could not check them.
- `./bib patch-check` on the reader's patch: 0 errors, 42 warnings. On the corrected patch: 0 errors, 53 warnings. Every warning is a notice of the kind "one event?" or "a duplicate of", and I settled each one by reading the entries it names.
- `tools/daybook/leaveouts.py` on the reader's note. It printed three lines. My answers are under "The three lines leaveouts.py printed" below.

## The four things I was asked to test

- The Dec. 2 note on arms. Zellweger's Dec. 9 letter describes the same Lao note of Dec. 2 that the tree holds as `cal.1960-12-02.laos-9`. It is one note, not two. I took the reader's new entry `cal.1960-12-02.laos-12` out of the patch and released its claim in the ledger. In its place the patch puts the letter (file 1 pp. 9–11) on `laos-9` as a `primary`, with the words "not the date of the U.S. note", and an `add-words` with the one fact the tree's line lacks: troops in Vientiane, Phongsaly and Sam Neua provinces count as the Government's. The merger applies the two ops. No `combine` is needed.
- The Engers cable. The stamp on file 1 p. 18 is the outgoing stamp of the U.N. Telegraph Unit in New York, dated Dec. 3, 1960. The cable's header gives 2232Z on the 3rd. So the cable was sent from New York on Dec. 3; it was not received on Dec. 3. Its "yesterday" is Dec. 2, which is the date of Sisouk's words in the First Committee. The entry `cal.1960-12-02.united-nations-2` keeps Dec. 2. Its cite now reads "New York, Dec. 3, 1960 (the U.N. Telegraph Unit's stamp)". I took out the reader's words "Engers relays": a cable that passes words on is a transmittal, not an act (R8a), so it goes in the cite. I also took out the reader's Check on Son Sann, since the cable answers it.
- The "By Dec. 2" entries (R15a). Each one now rests on the date of the letter that reports it, says "By Dec. 2" in `when`, and carries "Check: the day." The *Lao Presse* item on the talks (`cal.1960-12-02.laos-10`) had "By" in `c`; I moved it to `when`. The reader's Phoui entry held two acts on two dates. Phoui's going to Luang Prabang about six weeks before Dec. 2 is now its own entry, `cal.1960-10-21.laos-8` (R17). Its Check says the tree has Phoui in Tokyo on Oct. 24 and on his way home on Nov. 7, so the six weeks may be loose.
- The Dec. 7 note and file 1 p. 30. Read as an image, p. 23 is clear. Early in November the Thai Embassy announced the release of 20,000 sacks of glutinous rice (instead of the 50,000 asked for), and of motor gasoline, diesel oil and aviation gasoline by the month: 630,000, 190,000 and 100,000 liters. The goods had moved regularly since the second half of November. I put these figures into `cal.1960-12-07.laos-7` and took out the reader's line that they were too poor to read. File 1 p. 30 is not a Thai page. It is Khamphan Panya's handwritten message of Dec. 19 itself. The reader did not find it, so I did not read it for content: it waits for a Sonnet reader (the owner's rule of Nov. 28). On `cal.1960-12-19.laos-16` the page now stands under "To check:", and the line says only that Khamphan writes a message to Hammarskjöld.

## Every change, with its page

- `cal.1960-12-02.laos-2`: the Assembly's morning sitting, at which Somsanith's delegation gave its report (file 1 p. 3). Under ruling 114 as amended on Dec. 10, a sitting is one parent entry, and each speech or statement a part. So the sitting is now the parent, with `time_range` morning, Vientiane time.
- `cal.1960-12-02.laos-13` (new): Souvanna Phouma welcomes the delegation's results at that sitting, `part_of: cal.1960-12-02.laos-2` (p. 3). The reader had this as a lone entry.
- `cal.1960-12-02.laos-3`: Radio Vientiane says Phoui has gone over to Phoumi. The page is p. 4, not p. 3.
- `cal.1960-12-02.laos-4`: the bet of the two Ambassadors, Brown and Addis; the American stand against Souvanna and the NLHX; Art. 17 (pp. 3–4). I added the tags for everyone the line names.
- `cal.1960-12-02.laos-5`: Phoui's letter, By Dec. 2. I took out the place, which the page does not give, and put the letter's French words in `n`, not in `c`.
- `cal.1960-10-21.laos-8` (new): split from `laos-5`, as above.
- `cal.1960-12-02.laos-11`: Zellweger writes to Khamking Souvanlasy (pp. 4–5). Tagged with Khamking's key.
- `cal.1960-12-02.thailand-2`: the Thai communiqué is on p. 5, not p. 4.
- `cal.1960-12-02.united-nations`: Zellweger to Engers (p. 6). The reader's Check on "1½" and "10 days" is gone: the image reads both plainly.
- `cal.1960-12-06.laos-7`: Brown's call. The letter says "le jour après" a Dec. 5 event, which settles Dec. 6. I gave the line what the page says of the call.
- `cal.1960-12-07.laos-7`: the Dec. 7 Lao note, given its substance (R8a), with the figures above.
- `cal.1960-12-09.laos-17` (new): Zellweger's first letter of Dec. 9, on the Thai embargo, with the Shell Laos letter as its proof (pp. 7–8). The reader cited the letter on other entries but did not enter it.
- `cal.1960-09-07.thailand`: the Thai note of Sept. 7. The figure of 50,000 sacks is read from the image of p. 23.
- `cal.1960-09-22.thailand`: cut down to the Thai Interior Ministry's letter, which is all the page gives that day (pp. 7–8).
- `cal.1960-10-02.laos-4`: the Lao note no. 2455/AE.AG. The note itself (p. 28) is dated Oct. 2; the Dec. 7 note gives Oct. 20. The Check says so.
- `cal.1960-11-25.thailand`: given its substance, with the route Pomphiseua to Samutprakan (Paknam).
- `cal.1960-11-28.thailand-2`: corrected. The grease is 5,110 liters, not kilograms, and the companies are "Shell, Standard and State (Caltex)". A Check asks whether the total of 357,000 is right, since the page mixes liters and kilograms. The reader's Check that the page was too poor to read is gone.
- `cal.1960-12-22.united-nations-4`: corrected. The reader had "Since the fall of Souvanna". The page (pp. 12–15) says the United States and its allies wanted neither his policy nor his government. Two acts the reader had in this line are now their own entries (R17): `cal.1960-12-22.laos-5` (new), Khamphan's word, By Dec. 22; and `cal.1960-12-22.united-nations-5` (new), the Indian Ambassador's, By Dec. 22. Gaillard is tagged.
- `cal.1960-12-23.laos-2`: the letter on procedure (pp. 16–17). Ngon's talk with the Indian Ambassador is now its own entry, `cal.1960-12-23.laos-3` (new), By Dec. 23. The reader's Check on the ordinance is gone; the page answers it.
- `cal.1960-12-16.laos-9`: recast as WHO cable 149, By Dec. 16, placed at Geneva and New York (file 2). Dorolle, Leuenberger and Fitzmaurice are tagged. The line keeps "Check: who Brown of WHO is."
- `cal.1960-12-20.laos-6`: WHO cable 152, By Dec. 20 (file 2).
- `cal.1960-12-20.united-nations` (new): Coigney finds that UNICEF did not know (file 2). The reader had this inside the cable's line.
- `cal.1960-12-30.laos-6`: "Laos's Ambassador"; Barco tagged (file 3).
- `cal.1960-12-31.united-nations-2`: the spokesman's statement, SG/996 (file 3), with "See" Dec. 30.
- `cal.1960-12-03.cambodia-2` (tree): a `primary` for the Lao circular note no. 30/AE/PD (file 1 pp. 20–21), and an `add-words`: it asks the missions to urge their Governments to back Cambodia's draft resolution.
- `cal.1960-12-31.laos-4` (tree): a `primary` for the French text (file 3 pp. 3–4) and the translation (pp. 5–6), with the words "not Kong Le's name"; an `add-words` with the telegram's marks as typed, Phon Hong and Vang Vieng, and its asking the Soviet Union to stop.
- Three `follows` ops: Dec. 23 `laos-2` after `laos-3`; Dec. 22 `united-nations-4` after `laos-5` and `united-nations-5`; Dec. 20 `united-nations` after `laos-6`. In each, the letter reports what came before it.
- The new ids are claimed in the ledger. The claim on `cal.1960-12-02.laos-12` is dropped.

## Names

Under ruling 172 I added five rows to `sources/people.yaml`: Rodolphe L. Coigney, Dorolle, Leuenberger, Bierdrager, and Fitzmaurice (marked apart from Gerald Fitzmaurice). Khamking Souvanlasy and John P. Gaillard already had rows. I did not tag "Brown of WHO": a bare common surname would need a row marked apart from every other Brown, and the line's Check asks who he is. The Indian Ambassador and the Secretary-General's spokesman are not named in the pages, so they have no tag.

## What the merger must do

- Merge the patch as it stands. None of its entries needs `combine`.
- `./bib patch-check` warns that the merge may flag 25 of the new entries as possible duplicates of entries on the same day and thread. I read each one against every entry the warning names. All 25 are distinct events. Where the merge writes a duplicate flag on one of them, settle it with `./bib resolve ID --take keep`.
- W3's patch, not merged, has `cal.1960-12-30.laos-5`, from Keesing's: the Lao representative informs Hammarskjöld. It may be the same call as Y10's `cal.1960-12-30.laos-6`. The spokesman's statement of Dec. 31 says no information was given, so the two sources may disagree. A Check on `laos-6` says so. Whoever merges the second of the two should decide whether to `combine` them.
- Y9's `cal.1960-11-26.laos-2` (Khamking's note of Nov. 26) is not merged. Once it is, the merger may add "See [[cal.1960-11-26.laos-2]]" to `cal.1960-12-07.laos-7` and `cal.1960-12-02.laos-11`.
- The tree's `cal.1960-12-02.laos` (Souvanna Phouma on the steps of the Assembly) falls on the same day as the sitting. The pages do not say which came first, so I set no order. The same holds for the tree's `cal.1960-12-06.laos-4` (Brown's press guidance) and Brown's call of Dec. 6.
- I found no duplicate between this patch and Y7, Y9, Y12, Y13 or Y14. Y13 touches only `cal.1960-12-19.laos-4`.

## The three lines leaveouts.py printed

- "Checked against the tree, not added": the Dec. 2 note is already in the tree as `cal.1960-12-02.laos-9`; the letter is now cited on it, as above.
- "still to enter (the Nov. 22 note ...) left for the next reader": the Nov. 22 Lao note to the United States is already in the tree as `cal.1960-11-22.laos`. Its cite from the Dec. 9 letter, and the Dec. 6 communiqué, wait for a Sonnet reader (listed below).
- "I added no row to people.yaml": the rows are now added under ruling 172, as above.

## Waiting for a Sonnet reader

The audit makes no first reading. These items are on pages in files 1 to 3 that the reader did not enter. Each waits for a Sonnet reader and then an Opus audit (the owner's rule of Nov. 28).

- The delegation's trip to Savannakhet, Nov. 30 to Dec. 1, and its results (file 1 p. 3), as a cite on the tree's `cal.1960-12-01.laos-2` and `cal.1960-12-01.laos-4`; and the Revolutionary Committee's refusal of a meeting in Bangkok.
- The plan for talks at Luang Prabang (p. 3).
- The Nov. 22 Lao note to the United States, as a cite on `cal.1960-11-22.laos`, and the Lao communiqué of Dec. 6 (pp. 9–11).
- The U.S. Embassy's query, as a cite on `cal.1960-11-28.laos` (pp. 9–11).
- Souvanna Phouma's word on indirect proof that Phoumi got money from elsewhere, By Dec. 9 (pp. 9–11).
- Zellweger's weekly report and telegram of Dec. 9, and his reports of Nov. 18 and Dec. 7, named in the letters.
- Sihanouk's article in *Réalités Cambodgiennes* of Nov. 4; his proposal of Sept. 29; the Lao delegation head's support of it on Oct. 13 (the circular, pp. 20–21).
- Son Sann's speech in the First Committee (the cable, pp. 18–19).
- Thanat Khoman's talk to the American Association in Bangkok (file 1).
- Engers's letter of Nov. 22, and McCaw's letter of Feb. 2, 1960 (file 1).
- The Lao request of early September for rice, and the Thai release of early November with the figures above (p. 23), each as an act of its own day.
- The Lao Embassy's note 274/ECO of Sept. 20 (file 1).
- The garrison at Luang Prabang going over on Nov. 11; the USIS engineer of Nov. 12; Moore's leave for it; Radio Luang Prabang run from USIS (Dec. 22 letter, pp. 12–15).
- Granger's talk with Khamphan (pp. 12–15).
- The motion of the 38 deputies and the ordinance of Dec. 12, as cites on `cal.1960-12-12.laos` (pp. 16–17).
- The ordinance of Dec. 14 naming a provisional Council of Ministers, not in the tree (pp. 16–17).
- Khamphan Panya's message of Dec. 19 itself (file 1 p. 30, handwritten).
- The Secretary-General's cable 350 to WHO (file 2).
- Gaillard's transfer (pp. 12–15).
- Place keys for Nongkhai, Pakse and Phon Hong, and a card for box 559 files 1 to 3, as the reader proposed. I may not change `sources/` beyond people or `works/`, so these wait for the session.

## Defaults taken, for the owner to pass on

- A sitting with only one speech reported is still entered as a parent with one part (ruling 114 as amended). Applies to `cal.1960-12-02.laos-2` and `-13`.
- A WHO cable sent with a covering letter is dated "By" the letter's date, and Coigney's covering letters are treated as transmittals, not acts, except where Coigney does something himself (`cal.1960-12-20.united-nations`).

## R59, the list of errors

I went through the list. The errors I found and fixed are those above: two wrong pages, a misread line (Dec. 22), a wrong unit (grease), a figure called unreadable, four lines that held more than one act (Phoui; Dec. 22; Dec. 23; the WHO cable and Coigney), a transmittal entered as an act (Engers), a place the page does not give, a missing parent for a sitting, a duplicate of a tree entry (the Dec. 2 note), and a letter cited elsewhere in the patch but given no line of its own (Dec. 9, now `cal.1960-12-09.laos-17`).

## Disregarded under R0

Nothing in the audit brief or the caller's message narrowed what is an entry. The caller's word that items the reader did not enter wait for a Sonnet reader follows the owner's rule of Nov. 28, so I kept to it. The reader's note says the run was short; that is a fact about the run, not a rule.
